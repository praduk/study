from __future__ import annotations

import asyncio
import json
import socket
import threading
import time

import pytest
import uvicorn

from study_app.app import create_app


async def _vim_command(page, command: str) -> None:
    editor = page.locator(".editor-dialog .cm-content")
    await editor.press("Escape")
    await editor.press(":")
    await page.keyboard.type(command)
    await page.keyboard.press("Enter")


def test_packaged_editor_waits_for_all_saves_and_keeps_failed_drafts(settings_factory):
    """A failed variant must not unlock a retry while another write is pending."""
    playwright_api = pytest.importorskip("playwright.async_api")
    settings = settings_factory()
    app = create_app(settings, local_mode=True)
    store = app.state.store
    folder = store.create_folder("Editor saves", "editor-saves", None)
    entry = store.create_entry(
        folder["id"], "df", "Save regression", "save-regression", "", "Original main"
    )
    entry = store.add_formulation(
        entry["id"],
        {"label": "Other", "subtag": "other", "content": "Original alternative"},
    )
    entry_id = entry["id"]
    main_id, other_id = (variant["id"] for variant in entry["formulations"])
    sock = socket.socket()
    sock.bind(("127.0.0.1", 0))
    port = sock.getsockname()[1]
    server = uvicorn.Server(uvicorn.Config(app, log_level="error", ws="none"))
    thread = threading.Thread(target=server.run, kwargs={"sockets": [sock]}, daemon=True)

    async def exercise() -> None:
        for _ in range(500):
            if server.started:
                break
            await asyncio.sleep(0.01)
        assert server.started, "temporary Study server did not start"
        async with playwright_api.async_playwright() as playwright:
            try:
                browser = await playwright.chromium.launch()
            except playwright_api.Error as exc:
                if "Executable doesn't exist" in str(exc):
                    pytest.skip("Playwright Chromium is not installed")
                raise
            page = await browser.new_page(viewport={"width": 1440, "height": 1000})
            errors: list[str] = []
            page.on("pageerror", lambda error: errors.append(str(error)))
            held = asyncio.Event()
            release = asyncio.Event()
            failed = asyncio.Event()

            async def intercept(route) -> None:
                if route.request.url.endswith(f"/{main_id}"):
                    await route.fulfill(
                        status=503,
                        content_type="application/json",
                        body=json.dumps({"detail": "Simulated save failure"}),
                    )
                    failed.set()
                elif route.request.url.endswith(f"/{other_id}"):
                    held.set()
                    await release.wait()
                    await route.continue_()
                else:
                    await route.continue_()

            try:
                await page.goto(
                    f"http://127.0.0.1:{port}/library/editor-saves/df/save-regression"
                )
                await page.get_by_role("button", name="Edit", exact=True).click()
                editor = page.locator(".editor-dialog .cm-content")
                dialog = page.locator(".editor-dialog")
                expect = playwright_api.expect
                await expect(dialog).to_be_visible()
                await dialog.get_by_role("button", name="Other", exact=True).click()
                await editor.fill("Changed alternative that is held in flight")
                await dialog.get_by_role("button", name="Main · main", exact=True).click()
                await editor.fill("Draft that must survive failure")
                await page.get_by_label("Title", exact=True).fill("Partially saved title")
                await page.get_by_label("Tag", exact=True).fill("partially-saved-tag")
                await page.route("**/api/entries/*/content/*", intercept)
                await _vim_command(page, "wq")
                await asyncio.wait_for(held.wait(), timeout=10)
                await asyncio.wait_for(failed.wait(), timeout=10)
                # Let the failed request reach the save handler while the other
                # request is deliberately unresolved. A fail-fast Promise.all
                # unlocks the editor here and permits overlapping retries.
                await page.wait_for_timeout(200)
                await expect(dialog).to_have_attribute("aria-busy", "true")
                await expect(editor).to_have_attribute("contenteditable", "false")
                controls = dialog.locator(
                    ".editor-metadata input, .editor-metadata select, "
                    ".editor-metadata textarea, .variant-tabs button, .variant-actions button"
                )
                for control in await controls.all():
                    await expect(control).to_be_disabled()
                cancel = page.get_by_role("button", name="Cancel", exact=True)
                await expect(cancel).to_be_disabled()
                await expect(dialog.get_by_role("button", name="Close", exact=True)).to_have_count(0)
                await cancel.click(force=True)
                await _vim_command(page, "q")
                await page.keyboard.press("Escape")
                await page.mouse.click(1, 1)
                await expect(dialog).to_be_visible()
                await editor.press("i")
                await page.keyboard.type("This must not change the saved snapshot")
                assert await editor.inner_text() == "Draft that must survive failure"

                release.set()
                await expect(page.get_by_role("alert")).to_have_text("Simulated save failure")
                await expect(dialog).to_be_visible()
                await expect(editor).to_have_attribute("contenteditable", "true")
                await expect(page.get_by_label("Title", exact=True)).to_be_enabled()
                await expect(cancel).to_be_enabled()
                assert await editor.inner_text() == "Draft that must survive failure"
                assert store.get_entry(entry_id)["formulations"][0]["content"] == "Original main\n"
                assert store.get_entry(entry_id)["title"] == "Partially saved title"
                assert store.get_entry(entry_id)["tag"] == "partially-saved-tag"
                await page.unroute("**/api/entries/*/content/*", intercept)
                # Reverting metadata after a partial save must still write that
                # intended value, although it equals the editor's old baseline.
                await page.get_by_label("Title", exact=True).fill("Save regression")
                await page.get_by_label("Tag", exact=True).fill("save-regression")
                await editor.fill("Retry saves the retained draft")
                await _vim_command(page, "wq")
                await expect(dialog).to_have_count(0)
                assert store.get_entry(entry_id)["formulations"][0]["content"] == (
                    "Retry saves the retained draft\n"
                )
                assert store.get_entry(entry_id)["title"] == "Save regression"
                assert store.get_entry(entry_id)["tag"] == "save-regression"
                assert errors == []
            finally:
                release.set()
                await browser.close()

    thread.start()
    try:
        asyncio.run(exercise())
    finally:
        server.should_exit = True
        thread.join(timeout=5)
        sock.close()


def test_solution_creation_merges_other_saved_changes_with_local_drafts(settings_factory):
    playwright_api = pytest.importorskip("playwright.sync_api")
    app = create_app(settings_factory(), local_mode=True)
    store = app.state.store
    folder = store.create_folder("Drafts", "drafts", None)
    entry = store.create_entry(folder["id"], "pb", "Problem", "problem", "Old header", "Old prompt")
    main_formulation = entry["formulations"][0]["id"]
    entry = store.add_supplement(entry["id"], {"kind": "sl", "label": "First", "content": "Old solution"})
    main_solution = entry["supplements"][0]["id"]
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
                page = browser.new_page(viewport={"width": 1440, "height": 1000})
                page.goto(f"http://127.0.0.1:{port}/library/drafts/pb/problem")
                page.get_by_role("button", name="Edit", exact=True).click()
                dialog = page.locator(".editor-dialog")
                editor = dialog.locator(".cm-content")
                header = dialog.get_by_label("Custom Markdown header")
                header.fill("Local header draft")
                dialog.get_by_role("button", name="sl: First · main", exact=True).click()
                editor.fill("Local solution draft")

                # Another writer commits while this editor is still open.
                store.update_entry(entry["id"], {"title": "New saved title", "header": "New saved header"})
                store.write_variant_content(entry["id"], main_formulation, "New saved prompt")
                store.add_supplement(entry["id"], {
                    "kind": "sl", "label": "Other writer", "subtag": "other", "content": "Other saved solution",
                })
                labels = iter(["Another method", "another-method"])
                page.on("dialog", lambda prompt: prompt.accept(next(labels)))
                dialog.get_by_role("button", name="Solution", exact=True).click()
                expect = playwright_api.expect
                expect(dialog.locator(".variant-tabs .selected")).to_have_text("sl: Another method")
                expect(dialog.get_by_label("Title", exact=True)).to_have_value("New saved title")
                expect(header).to_have_value("Local header draft")
                dialog.get_by_role("button", name="sl: Other writer", exact=True).click()
                expect(editor).to_have_text("Other saved solution")
                dialog.get_by_role("button", name="Main · main", exact=True).click()
                expect(editor).to_have_text("New saved prompt")
                dialog.get_by_role("button", name="sl: First · main", exact=True).click()
                expect(editor).to_have_text("Local solution draft")

                writes = []
                page.on("request", lambda request: writes.append(request.url)
                        if request.method == "PUT" else None)
                dialog.get_by_role("button", name="Save", exact=True).click()
                expect(dialog).to_have_count(0)
                saved = store.get_entry(entry["id"])
                assert saved["title"] == "New saved title"
                assert saved["header"] == "Local header draft"
                assert saved["formulations"][0]["content"] == "New saved prompt\n"
                assert [item["content"] for item in saved["supplements"]] == [
                    "Local solution draft\n", "Other saved solution\n", "\n",
                ]
                assert len(writes) == 1 and writes[0].endswith(f"/content/{main_solution}")
            finally:
                browser.close()
    finally:
        server.should_exit = True
        thread.join(timeout=5)
        sock.close()
