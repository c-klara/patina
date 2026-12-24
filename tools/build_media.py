"""Regenerate the README screenshots (docs/) and the link-preview image (web/og.png) from the site itself.

Run after every data update so that images never show stale figures:

    python -m http.server 8611 --directory web &
    python tools/build_media.py http://localhost:8611/
"""

import base64
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8611/"
SHOTS = {"overview": "#overview", "map": "#map?m=LAST&w=12&u=t&v=plan", "analysis": "#analysis", "events": "#events"}

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1440, "height": 900}, device_scale_factor=2)
    page.goto(BASE + "index.html")
    page.wait_for_function("window.__ready === true", timeout=30000)
    last = page.evaluate("window.CORRIDORS_DATA.months.at(-1)")
    for name, h in SHOTS.items():
        page.goto(BASE + "index.html" + h.replace("LAST", last))
        page.reload()
        page.wait_for_function("window.__ready === true", timeout=30000)
        page.wait_for_timeout(2500)
        page.screenshot(path=str(ROOT / "docs" / f"{name}.png"))
        print("docs/" + name + ".png")
    data = page.evaluate("window.__patina.ogCard()")
    (ROOT / "web" / "og.png").write_bytes(base64.b64decode(data.split(",", 1)[1]))
    print("web/og.png")
    browser.close()
