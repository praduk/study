from __future__ import annotations

import socket
import threading
import time

import pytest
import uvicorn

from study_app.app import create_app


def test_folder_focus_scopes_the_sidebar_across_navigation_and_reload(settings_factory, monkeypatch):
    playwright_api = pytest.importorskip("playwright.sync_api")
    monkeypatch.setattr("study_app.app._pdf_export_available", lambda: False)
    app = create_app(settings_factory(), local_mode=True)
    store = app.state.store
    course = store.create_folder("Course", "course", None)
    groups = store.create_folder("Groups", "groups", course["id"])
    actions = store.create_folder("Actions", "actions", groups["id"])
    store.create_folder("Subgroups", "subgroups", groups["id"])
    rings = store.create_folder("Rings", "rings", course["id"])
    store.create_entry(groups["id"], "df", "Group order", "order", "", "Group order.")
    store.create_entry(actions["id"], "df", "Orbit", "orbit", "", "An orbit.")
    store.create_entry(rings["id"], "df", "Prime ideal", "prime-ideal", "", "A prime ideal.")

    sock = socket.socket()
    sock.bind(("127.0.0.1", 0))
    port = sock.getsockname()[1]
    server = uvicorn.Server(uvicorn.Config(app, log_level="error", ws="none"))
    thread = threading.Thread(target=server.run, kwargs={"sockets": [sock]}, daemon=True)
    thread.start()
    try:
        for _ in range(500):
            if server.started:
                break
            time.sleep(0.01)
        assert server.started
        with playwright_api.sync_playwright() as playwright:
            try:
                browser = playwright.chromium.launch()
            except playwright_api.Error as exc:
                if "Executable doesn't exist" in str(exc):
                    pytest.skip("Playwright Chromium is not installed")
                raise
            try:
                page = browser.new_page(viewport={"width": 1440, "height": 900})
                expect = playwright_api.expect
                page.goto(f"http://127.0.0.1:{port}/library/course/rings/df/prime-ideal")
                tree = page.get_by_role("navigation", name="Content library")
                groups_row = tree.get_by_role("button", name="Groups", exact=True)
                rings_row = tree.get_by_role("button", name="Rings", exact=True)
                course_row = tree.get_by_role("button", name="Course", exact=True)
                outside_reader = page.get_by_role("heading", name="Prime ideal", exact=True)

                expect(rings_row).to_be_visible()
                groups_row.click()
                page.get_by_role("button", name="Focus", exact=True).click()
                expect(outside_reader).to_be_visible()
                expect(groups_row).to_be_visible()
                expect(course_row).to_have_count(0)
                expect(rings_row).to_have_count(0)
                expect(tree.get_by_text("Group order", exact=True)).to_be_visible()
                tree.get_by_role("button", name="Actions", exact=True).click()
                tree.get_by_text("Orbit", exact=True).click()
                expect(page.get_by_role("heading", name="Orbit", exact=True)).to_be_visible()
                expect(groups_row).to_be_visible()
                expect(tree.get_by_role("button", name="Subgroups", exact=True)).to_be_visible()
                expect(rings_row).to_have_count(0)

                sequence = page.get_by_role("navigation", name="Adjacent entries in authored order")
                sequence.get_by_role("button", name="Next Prime ideal").click()
                expect(outside_reader).to_be_visible()
                expect(sequence.get_by_role("button", name="Next End of library")).to_be_disabled()
                expect(rings_row).to_have_count(0)
                sequence.get_by_role("button", name="Previous Orbit").click()
                expect(page.get_by_role("heading", name="Orbit", exact=True)).to_be_visible()

                search = page.get_by_role("searchbox", name="Search your library")
                search.fill("Prime ideal")
                page.get_by_role("region", name="Search results").get_by_role("button").click()
                expect(outside_reader).to_be_visible()
                expect(rings_row).to_have_count(0)
                expect(page.get_by_role("button", name="Rename", exact=True)).to_be_disabled()
                page.reload()
                expect(outside_reader).to_be_visible()
                expect(tree.get_by_text("Group order", exact=True)).to_be_visible()
                expect(rings_row).to_have_count(0)

                page.get_by_role("button", name="All folders", exact=True).click()
                expect(course_row).to_be_visible()
                expect(groups_row).to_be_visible()
                expect(rings_row).to_be_visible()
                expect(tree.get_by_text("Prime ideal", exact=True)).to_be_visible()
            finally:
                browser.close()
    finally:
        server.should_exit = True
        thread.join(timeout=5)
        sock.close()
