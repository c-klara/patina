"""Browser test: every page loads without errors, the map draws, and a deep link restores its view.

    python -m http.server 8611 --directory web &
    python tests/e2e_smoke.py http://localhost:8611/
"""

import sys

from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8611/"
PAGES = ["overview", "map", "countries", "analysis", "events", "data", "method", "about"]

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1440, "height": 900})
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    page.goto(BASE + "index.html#overview")
    page.wait_for_function("window.__ready === true", timeout=30000)
    for name in PAGES:
        page.goto(BASE + f"index.html#{name}")
        page.wait_for_timeout(600)
        assert page.locator(".page.on").count() == 1, name
    page.goto(BASE + "index.html#map?m=2025-06&w=3&u=koz&f=CHN&v=plan")
    page.reload()
    page.wait_for_function("window.__ready === true", timeout=30000)
    page.wait_for_timeout(1200)
    assert "Jun 2025" in page.inner_text("#month")
    assert "troy oz" in page.inner_text("#unitBtn")
    assert page.inner_text("#monTitle") == "China"
    lit = page.evaluate("(() => { const c = document.getElementById('globe'), x = c.getContext('2d').getImageData(0, 0, c.width, c.height).data; let n = 0; for (let i = 3; i < x.length; i += 4) if (x[i]) n++; return n; })()")
    assert lit > 10000, "map did not draw"
    assert page.locator("#metricSel option").count() == 5, "colour measures missing"
    page.click("#zIn")
    page.wait_for_timeout(700)
    assert "2.0×" in page.inner_text("#pos"), "zoom control did not zoom"
    browser.close()
    if errors:
        sys.exit("Browser errors:\n" + "\n".join(errors))
    print("e2e smoke test passed")
