"""Optional end-to-end QA after building. Uses Python Playwright, not an app dependency.

  python tests/browser-smoke.py dist/index.html
  python tests/browser-smoke.py dist/index.self-extract.html
  python tests/browser-smoke.py dist/index.html --screenshots assets

CHROMIUM_PATH may point at an installed Chromium instead of Playwright's browser.
"""
import argparse
import json
import os
from pathlib import Path

from playwright.sync_api import expect, sync_playwright


def run(browser, url, locale, width, height, screenshot_dir):
    mobile = width < 600
    context = browser.new_context(locale=locale, offline=True,
                                  viewport={"width": width, "height": height},
                                  is_mobile=mobile, has_touch=mobile, reduced_motion="reduce")
    page = context.new_page()
    errors, network = [], []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.on("console", lambda msg: errors.append(msg.text) if msg.type == "error" else None)
    page.on("request", lambda req: network.append(req.url) if req.url.startswith(("http:", "https:", "ws:", "wss:")) else None)
    page.set_default_timeout(4000)
    page.goto(url)
    q = page.locator
    language = locale.split("-")[0]
    expect(q("html")).to_have_attribute("lang", language)
    expect(q("#buyList [data-item-id]")).to_have_count(3)

    def fit():
        dimensions = page.evaluate("({ canvas: document.documentElement.scrollWidth, viewport: innerWidth })")
        assert dimensions["canvas"] <= width and dimensions["viewport"] == width, dimensions

    def switch_tab(tab):
        if mobile:
            q(f'[data-mobile-key="{tab}"]').click()
            expect(q(f'[data-mobile-key="{tab}"]')).to_have_attribute("aria-current", "page")
            expect(q(f"#{tab}Page")).to_be_visible()
        fit()

    def saved():
        return page.evaluate("JSON.parse(localStorage.getItem('restock-list:data'))")

    def contains_item(row, section="#buyList"):
        return q(section + " [data-item-id]").filter(has=q(".row-name").filter(has_text=row))

    def backup_input(text):
        q("#importFile").set_input_files({"name": "list.json", "mimeType": "application/json",
                                          "buffer": text.encode("utf-8")})

    fit()
    if screenshot_dir and width in (390, 1440):
        name = "screenshot" + ("-mobile" if mobile else "") + ("-en" if language == "en" else "")
        page.screenshot(path=screenshot_dir / (name + ".png"), animations="disabled")

    # The heading must fit even inside the header's own constrained track.
    def title_font_and_bounds():
        return q("#brandName").evaluate("""el => {
          const r = document.createRange(); r.selectNodeContents(el);
          const text = r.getBoundingClientRect(), tools = document.querySelector('.header-actions').getBoundingClientRect();
          return {font: getComputedStyle(el).font, start: text.left, end: text.right, tools: tools.left};
        }""")
    first = title_font_and_bounds()
    assert first["start"] >= 0 and first["end"] <= first["tools"], first
    q("#languageButton").click()
    second = title_font_and_bounds()
    assert second["font"] == first["font"] and second["end"] <= second["tools"], second
    q("#languageButton").click()
    if mobile:
        expect(q("footer")).to_be_hidden()
    else:
        expect(q("footer")).to_be_visible()

    # Check each native-dialog dismissal, not just its close button.
    for method in ("escape", "backdrop", "button"):
        q("#helpButton").focus()
        page.keyboard.press("Enter")
        dlg = q("#helpDialog"); expect(dlg).to_be_visible()
        info = dlg.locator("details.build-details")
        if not info.evaluate("el => el.open"):
            info.locator(":scope > summary").press("Enter")
        expect(q("#buildVersion")).to_be_visible()
        license_info = info.locator("details.license-details")
        license_summary = license_info.locator(":scope > summary")
        license_summary.press("Space")
        assert license_info.evaluate("el => el.open")
        expect(dlg).to_be_visible()
        license_summary.press("Enter")
        assert not license_info.evaluate("el => el.open")
        expect(info).to_contain_text("MIT")
        manifest = json.loads(q("#build-manifest").text_content())
        expect(q("#buildVersion")).to_have_text(manifest["app"]["version"])
        expect(q("#builtAt")).to_contain_text(manifest["generatedAtUtc"][:19].replace("T", " ") + " UTC")
        info.locator(":scope > summary").press("Space")
        assert not info.evaluate("el => el.open")
        expect(dlg).to_be_visible()
        fit()
        assert dlg.evaluate("el => el.scrollWidth <= el.clientWidth + 1")
        if method == "escape":
            page.keyboard.press("Escape")
        elif method == "button":
            q("#closeHelpButton").click()
        else:
            r = dlg.bounding_box()
            if r["y"] > 1:
                page.mouse.click(1, 0)
            elif r["x"] > 1:
                page.mouse.click(0, 1)
            else:
                raise AssertionError(f"No available backdrop on {width}px: {r}")
        expect(dlg).to_be_hidden()
        expect(q("#helpButton")).to_be_focused()

    # Empty and repeated entry; sample clearing must preserve shopper-created rows.
    switch_tab("buy")
    initial_state = saved()
    quick = q("#quickAddName")
    quick.fill("  "); quick.press("Enter")
    assert saved() == initial_state
    for name in ("Paper bags", "Lemons"):
        quick.fill(name); quick.press("Enter")
        expect(contains_item(name)).to_have_count(1)
    q("#clearSampleTopButton").click(); q("#appConfirmCancel").click()
    expect(q("#buyList [data-item-id]")).to_have_count(5)
    q("#clearSampleTopButton").click(); q("#appConfirmOk").click()
    expect(q("#buyList [data-item-id]")).to_have_count(2)

    switch_tab("regular")
    q("#addRegularButton").click()
    expect(q("#itemName")).to_be_focused()
    q("#itemName").fill("Cancel me"); q("#cancelItemButton").click()
    assert not any(i["name"] == "Cancel me" for i in saved()["items"])
    q("#addRegularButton").click()
    expect(q("#itemName")).to_be_focused()
    q("#itemName").fill("Oat milk"); q("#itemStore").fill("Corner shop")
    q("#itemCategory").fill("Breakfast"); q("#itemState").select_option("out")
    q("#itemForm button[type=submit]").click()
    regular = contains_item("Oat milk", "#regularList")
    expect(regular).to_have_count(1)
    regular.locator('[data-state="stocked"]').press('Enter')
    regular.locator('[data-state="low"]').press('Enter')
    assert any(item['name'] == 'Oat milk' and item['store'] == 'Corner shop' and item['status'] == 'low' for item in saved()['items']), saved()
    switch_tab("buy")
    q("#buyStoreFilter").select_option(json.dumps("Corner shop"))
    expect(q("#buyList [data-item-id]")).to_have_count(1)
    milk = contains_item("Oat milk")
    milk.get_by_role("checkbox").press("Space")
    expect(q("#buyList [data-item-id]")).to_have_count(0)
    expect(q("#copyVisibleButton")).to_be_disabled()
    q("#appToastAction").click(); expect(milk).to_have_count(1)
    expect(q("#copyVisibleButton")).to_be_enabled()
    milk.locator('[data-action="edit"]').click(); q("#deleteItemButton").click()
    q("#appConfirmCancel").click(); expect(milk).to_have_count(1)
    milk.locator('[data-action="edit"]').click(); q("#deleteItemButton").click()
    q("#appConfirmOk").click(); expect(milk).to_have_count(0)
    q("#appToastAction").click(); expect(milk).to_have_count(1)
    milk.get_by_role("checkbox").click()
    switch_tab("history")
    expect(q("#historyList")).to_contain_text("Oat milk")
    q("#clearHistoryButton").click(); page.keyboard.press("Escape")
    expect(q("#historyList")).to_contain_text("Oat milk")
    preserved = saved()
    page.reload()
    expect(q("html")).to_have_attribute("lang", language)
    expect(q("#buyStoreFilter")).to_have_value("all")
    assert saved() == preserved

    # Use the browser's actual download and file picker input. Malformed JSON
    # must not change the active data, including on a second selection.
    q("#manageButton").click()
    q("#outputFilename").fill("family-restock")
    with page.expect_download() as download_info:
        q("#exportButton").click()
    download = download_info.value
    assert download.suggested_filename == "family-restock.json", download.suggested_filename
    exported = json.loads(Path(download.path()).read_text(encoding="utf-8-sig"))
    assert exported["schema"] == "restock-list-backup" and exported["version"] == 1
    assert exported["data"] == preserved
    for _ in range(2):
        backup_input('{"items":')
        expect(q("#manageDialog")).to_be_visible()
        expect(q("#appToastMessage")).to_have_text("This JSON could not be imported" if language == "en" else "このJSONは読み込めませんでした")
        assert saved() == preserved
    q("#importFile").set_input_files([])
    assert saved() == preserved
    old = {"items":[{"id":"legacy-1","name":"旧データ", "status":"low","regular":True,
                     "category":"飲料","store":"Market","createdAt":1000}], "history":[]}
    backup_input(json.dumps(old))
    expect(q("#manageDialog")).to_be_hidden()
    expect(contains_item("旧データ")).to_have_count(1)
    for _ in range(2):
        q("#manageButton").click()
        backup_input(json.dumps(exported))
        expect(q("#manageDialog")).to_be_hidden()
        assert saved() == preserved
    page.reload()
    assert saved() == preserved
    assert not errors, errors
    assert not network, network
    context.close()


def run_shared_link(browser, html):
    """Use a local http origin so a real clipboard and share-link round trip are available."""
    from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
    from threading import Thread

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            if self.path != "/":
                self.send_error(404)
                return
            payload = html.read_bytes()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)

        def log_message(self, *args):
            pass

    with ThreadingHTTPServer(("127.0.0.1", 0), Handler) as server:
        Thread(target=server.serve_forever, daemon=True).start()
        url = f"http://127.0.0.1:{server.server_port}/"
        sender = browser.new_context(locale="en-US", permissions=["clipboard-read", "clipboard-write"])
        receiver = browser.new_context(locale="ja-JP")
        pages = [sender.new_page(), receiver.new_page()]
        errors, requests = [], []
        try:
            p, other = pages
            for tab in pages:
                tab.on("pageerror", lambda error: errors.append(str(error)))
                tab.on("request", lambda req: requests.append(req.url) if req.url.startswith(("http:", "https:")) else None)
            p.goto(url)
            p.locator("#quickAddName").fill("For picnic")
            p.locator("#quickAddName").press("Enter")
            p.locator("#buyStoreFilter").select_option('"ドラッグストア"')
            p.locator("#copyVisibleButton").click()
            expect(p.locator("#appToastMessage")).to_have_text("Visible list copied")
            copied = p.evaluate("navigator.clipboard.readText()")
            assert "Detergent" in copied and "Milk" not in copied and "For picnic" not in copied, copied

            p.locator("#shareButton").click()
            expect(p.locator("#appToastMessage")).to_have_text("Share link copied")
            link = p.evaluate("navigator.clipboard.readText()")
            assert link.startswith(url + "#list=")
            other.goto(link)
            expect(other.locator("#sharedListBanner")).to_be_visible()
            expect(other.locator("#buyList")).not_to_contain_text("For picnic")
            other.locator("#dismissSharedButton").click()
            expect(other.locator("#sharedListBanner")).to_be_hidden()
            other.reload(); expect(other.locator("#sharedListBanner")).to_be_visible()
            other.locator("#importSharedButton").click()
            expect(other.locator("#buyList")).to_contain_text("For picnic")
            assert other.url == url
            # Only document navigations; no requests for rows, fonts or scripts.
            assert [req.split("#", 1)[0] for req in requests] == [url, url, url], requests
            assert not errors, errors
        finally:
            sender.close()
            receiver.close()
            server.shutdown()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("html", type=Path)
    parser.add_argument("--screenshots", type=Path, help="write four desktop/mobile JA/EN screenshots")
    args = parser.parse_args()
    if args.screenshots:
        args.screenshots.mkdir(exist_ok=True, parents=True)
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=os.environ.get("CHROMIUM_PATH"))
        for lang in ("ja-JP", "en-US"):
            for w, h in ((1440, 1000), (390, 844), (320, 640)):
                print(f"{args.html.name}: {lang} {w}x{h} ...", flush=True)
                run(browser, args.html.resolve().as_uri(), lang, w, h, args.screenshots)
        run_shared_link(browser, args.html.resolve())
        browser.close()
        print("All six offline browser flows and the HTTP share round trip passed.", flush=True)
