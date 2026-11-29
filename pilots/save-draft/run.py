"""Run with Python, Playwright and Chromium. Uses fictional data on loopback."""
import hashlib
import json
import shutil
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from threading import Thread
from urllib.parse import parse_qs, urlsplit

from playwright.sync_api import sync_playwright

SOURCE = "01d721dcdba6f77b00b2c81c6d809e099985d70b"


class Service(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def do_GET(self):
        route = urlsplit(self.path).path
        app = self.server
        if route == "/":
            body = """<h1>Application</h1><form method="post" action="/save">
            <label>Reference <input name="ref" required></label>
            <label><input type="checkbox" name="remind">Send a reminder</label>
            <button>Save draft</button></form>"""
        elif route == "/saved":
            destination = "/resume" if app.build == "A" else "/start"
            body = f'<h1>Draft saved</h1><a href="{destination}">Return to your draft</a>'
        elif route == "/resume":
            body = '<h1>Test sign-in</h1><form action="/draft"><button>Sign in as fictional applicant</button></form>'
        elif route == "/draft":
            body = f'<h1>Unsubmitted draft</h1><p>Reference {app.saved}</p><p>Next step: Add evidence</p>'
        elif route == "/start":
            body = '<h1>Start a new application</h1>'
        else:
            self.send_error(404)
            return
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(('<!doctype html><html lang="en"><title>Draft pilot</title><main>' + body + '</main></html>').encode())

    def do_POST(self):
        if self.path != "/save":
            self.send_error(404)
            return
        from html import escape
        fields = parse_qs(self.rfile.read(int(self.headers["Content-Length"])).decode())
        self.server.saved = escape(fields["ref"][0])
        self.server.events.append("save")
        if "remind" in fields:
            self.server.events.append("reminder")
        self.send_response(303)
        self.send_header("Location", "/saved")
        self.end_headers()


def exercise(browser, build, opt_in=False):
    with HTTPServer(("127.0.0.1", 0), Service) as app:
        app.build, app.saved, app.events = build, "", []
        Thread(target=app.serve_forever, daemon=True).start()
        page = browser.new_page()
        try:
            page.goto(f"http://127.0.0.1:{app.server_port}")
            page.keyboard.press("Tab")
            page.keyboard.type("SYN-42")
            page.keyboard.press("Tab")
            if opt_in:
                page.keyboard.press("Space")
            page.keyboard.press("Tab")
            assert page.locator("button").evaluate("(el) => el === document.activeElement")
            page.keyboard.press("Enter")
            page.get_by_role("heading", name="Draft saved").wait_for()
            page.keyboard.press("Tab")
            page.keyboard.press("Enter")
            page.wait_for_url("**/resume" if build == "A" else "**/start")
            if page.get_by_role("button", name="Sign in as fictional applicant").count():
                page.get_by_role("button").press("Enter")
                page.get_by_role("heading", name="Unsubmitted draft").wait_for()
            return {"save_count": app.events.count("save"), "reminder_count": app.events.count("reminder"),
                    "arrival": page.locator("h1").inner_text(),
                    "recovered": all(t in page.locator("main").inner_text() for t in
                                     ["Unsubmitted draft", "SYN-42", "Add evidence"])}
        finally:
            page.close()
            app.shutdown()


def run():
    with sync_playwright() as api:
        browser = api.chromium.launch(executable_path=shutil.which("chromium"))
        builds = {}
        for build in ("A", "B"):
            declined = exercise(browser, build)
            control = exercise(browser, build, opt_in=True)
            assert declined["save_count"] == control["save_count"] == 1
            assert declined["reminder_count"] == 0 and control["reminder_count"] == 1
            assert declined["recovered"] == (build == "A")
            builds[build] = {"declined": declined, "positive_control": control}
        print(json.dumps({"source_revision": SOURCE, "fixture_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                          "browser": "Chromium " + browser.version, "builds": builds}, indent=2))


if __name__ == "__main__":
    run()
