"""Open each public reel in headless Chrome and save the media responses it loads.  grab.py <outdir> <id>..."""
import sys, re, json
from pathlib import Path
from playwright.sync_api import sync_playwright
out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    for rid in sys.argv[2:]:
        ctx = b.new_context(viewport={"width": 430, "height": 900}, user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36")
        pg = ctx.new_page(); urls = []
        pg.on("response", lambda r: urls.append((r.url, r.headers.get("content-type", ""))) if (".mp4" in r.url or "video" in r.headers.get("content-type", "")) else None)
        pg.goto(f"https://www.instagram.com/reel/{rid}/", wait_until="networkidle", timeout=60000)
        pg.wait_for_timeout(4000)
        try: pg.mouse.click(215, 400); pg.wait_for_timeout(5000)
        except Exception: pass
        desc = pg.evaluate("() => (document.querySelector('meta[property=\"og:description\"]')||{}).content || ''")
        title = pg.evaluate("() => document.title")
        vids = pg.evaluate("() => [...document.querySelectorAll('video')].map(v => v.src)")
        (out / f"{rid}.json").write_text(json.dumps({"title": title, "desc": desc, "videos": vids, "urls": urls}, indent=1), encoding="utf-8")
        print(rid, len(urls), "media responses;", title[:120].encode("ascii", "replace").decode())
        ctx.close()
    b.close()
