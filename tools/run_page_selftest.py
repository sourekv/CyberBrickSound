#!/usr/bin/env python3
"""Runs the self-test of the sound sets page (web/index.html#selftest) in headless Edge with Playwright and prints it.

The page tests itself against its simulated module (no hardware): list, copy, edit, write, delete, CRC, layered sets.
Needs: pip install playwright (the browser is the installed Microsoft Edge, no download).

    python tools/run_page_selftest.py
Exit status 1 when a check fails or the page does not finish.
"""
import mimetypes, os, sys, time
from urllib.parse import unquote, urlsplit
from playwright.sync_api import sync_playwright

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "web"))
# An address of this computer, so that the browser allows what it allows a page of this computer. Nothing listens there:
# the browser's requests are answered from the folder web/ by serve() below. (A real server on 127.0.0.1 had its
# connections reset now and then on the owner's computer, 2026-11-29, and a script of the page was then missing.)
BASE = "http://127.0.0.1:8764/"


def serve(route):
    path = os.path.normpath(os.path.join(ROOT, unquote(urlsplit(route.request.url).path).lstrip("/")))
    if path.startswith(ROOT + os.sep) and os.path.isfile(path):
        route.fulfill(path=path, content_type=mimetypes.guess_type(path)[0] or "application/octet-stream")
    else:
        route.fulfill(status=404, body="not found")


def main():
    text, errs = "", []
    with sync_playwright() as p:
        b = p.chromium.launch(channel="msedge", headless=True)
        pg = b.new_page()
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.route(BASE + "**", serve)
        pg.goto(BASE + "index.html#selftest")
        t0 = time.time()
        while time.time() - t0 < 120:
            try:
                text = pg.inner_text("#selftest", timeout=3000)
            except Exception:
                text = ""
            if "DONE" in text:
                break
            pg.wait_for_timeout(1000)      # not time.sleep: the requests are answered while Playwright waits
        b.close()
    print(text)
    if errs:
        print("page errors:", errs[:5])
    ok = "DONE" in text and "FAIL" not in text and not errs
    print("all checks passed" if ok else "FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
