"""Captures RightStep's real public home page at phone size (390 px wide, 2x) for the browser part of the reel,
plus the boxes the stage needs (hero, the 8th-10th card and its Start Now button). Read-only: nothing is clicked or sent.
  pwenv python capture.py  -> stage/img/site.png, stage/img/site_boxes.json (+ .js for the stage)"""
import asyncio, json
from pathlib import Path
from playwright.async_api import async_playwright
HERE = Path(__file__).parent; IMG = HERE / "stage" / "img"


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(channel="chrome", args=["--hide-scrollbars"])
        pg = await (await b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2, is_mobile=True, has_touch=True)).new_page()
        await pg.goto("https://rightstep.edumilestones.com/", wait_until="networkidle", timeout=60000); await pg.wait_for_timeout(1500)
        boxes = await pg.evaluate("""() => {
          const box = e => { const r = e.getBoundingClientRect(); return {x: r.left + scrollX, y: r.top + scrollY, w: r.width, h: r.height}; };
          const find = (sel, re) => [...document.querySelectorAll(sel)].find(e => re.test(e.textContent.trim()) && e.offsetParent);
          const hero = find('h1,h2,h3,div', /^Comprehensive Career Counselling/);
          const t810 = find('h1,h2,h3,h4,h5,h6,p,div,span', /^Career Analysis for 8th, 9th (&|and) 10th Class$/);
          let card = t810; while (card && card.getBoundingClientRect().height < 250) card = card.parentElement;
          const btn = card && [...card.querySelectorAll('a,button')].find(e => /Start Now/.test(e.textContent));
          return {page_h: document.documentElement.scrollHeight, hero: hero && box(hero), card: card && box(card), title: t810 && box(t810), start: btn && box(btn)};
        }""")
        print(json.dumps(boxes, indent=1))
        await pg.screenshot(path=str(IMG / "site.png"), full_page=True, clip={"x": 0, "y": 0, "width": 390, "height": min(2400, boxes["page_h"])})
        (IMG / "site_boxes.json").write_text(json.dumps(boxes, indent=1)); (IMG / "site_boxes.js").write_text("window.SITE_BOXES = " + json.dumps(boxes) + ";\n"); await b.close()

asyncio.run(main())
