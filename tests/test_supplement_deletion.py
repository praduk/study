from __future__ import annotations

import json
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from study_app.app import create_app
from study_app.store import LibraryStore, StoreError

HEADERS = {"origin": "http://127.0.0.1", "x-study-csrf": "local"}


def app_with_solutions(settings, version, kind="pb"):
    if version == 1:
        settings.data_dir.mkdir()
        (settings.data_dir / "library.json").write_text('{"version":1,"folders":[],"entries":[]}')
    app = create_app(settings, local_mode=True)
    store = app.state.store
    folder = store.create_folder("Examples", "examples", None)
    entry = store.create_entry(folder["id"], kind, "Trial", "trial", "", "Statement")
    for label, subtag in [("First", None), ("Second", "second"), ("Third", "third")]:
        entry = store.add_supplement(entry["id"], {
            "kind": "sl" if kind == "pb" else "pf", "label": label,
            "subtag": subtag, "content": f"{label} body",
        })
    return app, entry


def record_attempts(review, card):
    answer = {"attempt": "Answer", "confidence": 2, "overt": True}
    attempt = review.reveal(card, answer)
    review.grade(card, attempt["attempt_id"], 2)
    return review.reveal(card, answer)["attempt_id"]


@pytest.mark.parametrize("version", [1, 2])
@pytest.mark.parametrize("kind,mode", [("th", "proof-plan"), ("pb", "solve")])
def test_remove_supplements_preserves_entry_and_prunes_only_lost_card(settings_factory, version, kind, mode):
    app, entry = app_with_solutions(settings_factory(), version, kind)
    store, review = app.state.store, app.state.review
    first, second, third = entry["supplements"]
    card = f"{entry['id']}::{mode}"
    survivor = store.create_entry(entry["folder_id"], "df", "Keeper", "keeper", "", "Definition")
    other_card = f"{survivor['id']}::statement"
    other_attempt = record_attempts(review, other_card)
    removed_attempt = record_attempts(review, card)
    before_log = review.log_path.read_bytes()
    base = f"/api/entries/{entry['id']}/supplements"
    with TestClient(app, base_url="http://127.0.0.1", client=("127.0.0.1", 50000)) as client:
        assert client.delete(f"{base}/{first['id']}").status_code == 403
        assert client.delete(f"{base}/{entry['formulations'][0]['id']}", headers=HEADERS).status_code == 422
        stale = client.delete(f"{base}/{first['id']}", params={"expected_main_id": ""}, headers=HEADERS)
        assert stale.status_code == 422
        assert len(store.get_entry(entry["id"])["supplements"]) == 3
        response = client.delete(f"{base}/{third['id']}", headers=HEADERS)
        assert response.status_code == 200
        assert [s["id"] for s in response.json()["supplements"]] == [first["id"], second["id"]]
        assert len(store.search("Third body")) == 0
        response = client.delete(f"{base}/{first['id']}", params={"expected_main_id": second["id"]}, headers=HEADERS)
        assert response.status_code == 200
        main, = response.json()["supplements"]
        assert main["id"] == second["id"] and main["main"] and main["subtag"] is None
        assert main["canonical_tag"] == first["canonical_tag"]
        assert store.resolve_reference(entry["folder_id"], main["canonical_tag"])["match"]["variant_id"] == second["id"]
        assert review.log_path.read_bytes() == before_log
        url = f"{base}/{second['id']}"
        for _ in range(2):
            response = client.delete(url, params={"expected_main_id": ""}, headers=HEADERS)
            assert response.status_code == 200
            saved = response.json()
            assert saved["supplements"] == [] and saved["formulations"] == entry["formulations"]
            assert saved["review_modes"] == (["statement"] if kind == "th" else [])

    state = json.loads(review.state_path.read_text())
    assert card not in state["cards"] and removed_attempt not in state["pending_attempts"]
    assert other_card in state["cards"] and other_attempt in state["pending_attempts"]
    assert [json.loads(line)["card_id"] for line in review.log_path.read_text().splitlines()] == [other_card]
    assert all(not (store.data_dir / item["file"]).exists() for item in [first, second, third])
    assert LibraryStore(store.data_dir).check_data()["entries"] == 2


@pytest.mark.parametrize("version", [1, 2])
def test_failed_file_removal_can_be_retried(settings_factory, version, monkeypatch):
    app, entry = app_with_solutions(settings_factory(), version)
    store = app.state.store
    target = entry["supplements"][0]
    source = store.data_dir / target["file"]
    original_unlink = Path.unlink

    def fail_unlink(path, *args, **kwargs):
        if path == source:
            raise OSError("cannot remove")
        return original_unlink(path, *args, **kwargs)

    with monkeypatch.context() as patch:
        patch.setattr(Path, "unlink", fail_unlink)
        with pytest.raises(OSError, match="cannot remove"):
            store.delete_supplement(entry["id"], target["id"])
    assert LibraryStore(store.data_dir).get_entry(entry["id"]) == entry
    assert len(store.delete_supplement(entry["id"], target["id"])["supplements"]) == 2


def test_interrupted_review_cleanup_is_finished_before_recreating_solution(settings_factory, monkeypatch):
    app, entry = app_with_solutions(settings_factory(), 2)
    store, review = app.state.store, app.state.review
    first, second, third = entry["supplements"]
    store.delete_supplement(entry["id"], second["id"])
    store.delete_supplement(entry["id"], third["id"])
    card = f"{entry['id']}::solve"
    attempt = record_attempts(review, card)
    base = f"/api/entries/{entry['id']}/supplements"

    def fail_cleanup(*args):
        raise StoreError("interrupted review cleanup")

    with TestClient(app, base_url="http://127.0.0.1", client=("127.0.0.1", 50000)) as client:
        with monkeypatch.context() as patch:
            patch.setattr(review, "prune_to_current_library", fail_cleanup)
            assert client.delete(f"{base}/{first['id']}", headers=HEADERS).status_code == 422
            assert store.get_entry(entry["id"])["supplements"] == []
            assert client.post(base, headers=HEADERS, json={"label": "New", "kind": "sl"}).status_code == 422
        assert client.post(base, headers=HEADERS, json={"label": "New", "kind": "sl"}).status_code == 200
    state = json.loads(review.state_path.read_text())
    assert card not in state["cards"] and attempt not in state["pending_attempts"]
    assert review.log_path.read_text() == ""
