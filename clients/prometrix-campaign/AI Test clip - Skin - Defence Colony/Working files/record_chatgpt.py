"""Record a real, logged-out ChatGPT session answering Prompt A, frame by frame.

Run with the Playwright env:
  C:/Users/Admin/Desktop/CLIENT/_tools/pwenv/Scripts/python.exe record_chatgpt.py "<prompt>" <out_dir>

Writes to <out_dir>:
  frames/f_000000.jpg ...   every captured frame, 3x device pixels (~8-9 fps)
  frames.json               [{file, t}] wall-clock seconds from start
  events.json               when typing started/ended, send, answer done, scroll start/end, hold
  hold.png                  sharp screenshot of the hold frame (names on screen)
  boxes.json                boxes of the answer's bold names / links at the hold frame (CSS px, viewport)
  answer.txt / answer.html  the full assistant answer, untouched
  full_answer.png           the whole answer, for proof
Nothing typed except the prompt; a fresh temp profile, so logged out and no memory.
"""
import asyncio, base64, json, os, re, sys, tempfile, time
from playwright.async_api import async_playwright

PROMPT = sys.argv[1]
OUT = sys.argv[2]
W, H, DPR = 390, 844, 3
os.makedirs(os.path.join(OUT, "frames"), exist_ok=True)

frames, events = [], {}
T0 = None


def now():
    return time.time() - T0


async def main():
    global T0
    prof = tempfile.mkdtemp(prefix="cgpt_prof_")
    async with async_playwright() as p:
        ctx = await p.chromium.launch_persistent_context(
            prof, channel="chrome", headless=False,
            viewport={"width": W, "height": H}, device_scale_factor=DPR,
            locale="en-IN", timezone_id="Asia/Kolkata",
            args=["--disable-blink-features=AutomationControlled", f"--window-size={W+20},{H+140}"],
            ignore_default_args=["--enable-automation"],
        )
        page = ctx.pages[0] if ctx.pages else await ctx.new_page()
        await page.goto("https://chatgpt.com/", wait_until="domcontentloaded", timeout=60000)
        await page.wait_for_timeout(6000)

        # Privacy: decline non-essential cookies; dismiss login nags by staying logged out.
        for label in ["Reject non-essential", "Reject all", "Stay logged out"]:
            try:
                b = page.get_by_role("button", name=label)
                if await b.count():
                    await b.first.click(timeout=2000)
                    await page.wait_for_timeout(800)
            except Exception:
                pass
        box = page.locator("textarea[name=prompt]:visible, #prompt-textarea:visible").first
        await box.wait_for(timeout=30000)
        await page.screenshot(path=os.path.join(OUT, "pre.png"))

        cdp = await ctx.new_cdp_session(page)
        T0 = time.time()
        capturing = {"on": True}

        # Sharp 3x frames via page.screenshot (CDP screencast caps at the monitor's scale; clip-scale capture breaks layout).
        # About 8-9 fps, so typing and scrolling are done slowly and sped up in the edit.
        async def grab_loop():
            while capturing["on"]:
                ts = now()
                try:
                    data = await page.screenshot(type="jpeg", quality=92)
                except Exception:
                    await asyncio.sleep(0.02)
                    continue
                te = now()
                i = len(frames)
                fn = f"f_{i:06d}.jpg"
                with open(os.path.join(OUT, "frames", fn), "wb") as f:
                    f.write(data)
                frames.append({"file": fn, "t": round((ts + te) / 2, 4)})

        grabber = asyncio.ensure_future(grab_loop())
        await page.wait_for_timeout(2500)          # empty chat

        await box.click()
        await page.wait_for_timeout(400)
        events["type_start"] = now()
        await page.keyboard.type(PROMPT, delay=210)
        events["type_end"] = now()
        await page.wait_for_timeout(900)
        await page.keyboard.press("Enter")
        events["send"] = now()

        # Wait for the answer (the block right after our question) to finish.
        FIND = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "find_msg.js")).read()
        for _ in range(120):
            await page.wait_for_timeout(500)
            if await page.evaluate(FIND, PROMPT):
                if len(await page.evaluate("window.__msg.innerText")) > 40:
                    break
        events["answer_first"] = now()
        last, stable = "", 0
        for _ in range(240):
            await page.wait_for_timeout(500)
            await page.evaluate(FIND, PROMPT)
            txt = await page.evaluate("window.__msg ? window.__msg.innerText : ''")
            stop = await page.locator('[data-testid="stop-button"], button[aria-label*="Stop" i]').count()
            stable = stable + 1 if (txt == last and not stop and len(txt) > 40) else 0
            last = txt
            if stable >= 8:
                break
        events["answer_done"] = now()

        # Every text element and image of the answer, in scroll-content coordinates (CSS px).
        info = await page.evaluate("""() => {
          const m = window.__msg;
          let sc = m; while (sc && !(sc.scrollHeight > sc.clientHeight + 4 && /(auto|scroll)/.test(getComputedStyle(sc).overflowY))) sc = sc.parentElement;
          if (!sc) sc = document.scrollingElement;
          window.__sc = sc;
          const st = sc.scrollTop, out = [];
          for (const e of m.querySelectorAll('*')) {
            const own = [...e.childNodes].filter(n => n.nodeType === 3).map(n => n.textContent).join('').trim();
            if (!own && e.tagName !== 'IMG') continue;
            const r = e.getBoundingClientRect(); if (!r.height) continue;
            out.push({tag: e.tagName, text: (e.innerText || e.alt || '').trim().slice(0, 160), own: own.slice(0,160),
                      x: r.left, y: r.top + st, w: r.width, h: r.height});
          }
          const mr = m.getBoundingClientRect();
          return {scrollTop: st, maxScroll: sc.scrollHeight - sc.clientHeight, msgTop: mr.top + st, msgBottom: mr.bottom + st, items: out};
        }""")
        json.dump(info, open(os.path.join(OUT, "layout.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)

        # One slow, real scroll from where we are to the end of the answer; log scrollTop with time.
        await page.wait_for_timeout(1000)
        scroll_log = []
        import re
        nums = [it for it in info["items"] if re.fullmatch(r"\d+\.", it["own"] or "")]
        stop_at = (max(it["y"] for it in nums) - 420) if nums else info["msgBottom"]
        cur, target = info["scrollTop"], max(0, min(info["maxScroll"], stop_at))
        events["scroll_target"] = target
        events["scroll_start"] = now()
        while cur < target:
            cur = min(target, cur + 2)
            await page.evaluate("(y) => { window.__sc.scrollTop = y }", cur)
            scroll_log.append([round(now(), 4), await page.evaluate("window.__sc.scrollTop")])
            await page.wait_for_timeout(40)
        events["scroll_end"] = now()
        await page.wait_for_timeout(2000)
        await page.screenshot(path=os.path.join(OUT, "end.png"))
        capturing["on"] = False
        await grabber
        json.dump(scroll_log, open(os.path.join(OUT, "scroll_log.json"), "w"))

        open(os.path.join(OUT, "answer.txt"), "w", encoding="utf-8").write(last)
        # ChatGPT's map embeds a Mapbox token; GitHub push protection rejects it, so blank it.
        html = await page.evaluate("window.__msg.outerHTML")
        html = re.sub(r"\b(pk|sk|tk)\.eyJ[A-Za-z0-9_\-\.]+", r"\1.[REDACTED]", html)
        open(os.path.join(OUT, "answer.html"), "w", encoding="utf-8").write(html)
        try:
            await page.locator("body").evaluate("() => window.__sc.scrollTop = 0")
            mh = await page.evaluate("window.__msg.getBoundingClientRect().height")
            await page.set_viewport_size({"width": W, "height": int(min(mh + 400, 12000))})
            await page.wait_for_timeout(1500)
            await page.screenshot(path=os.path.join(OUT, "full_answer.png"), full_page=True)
        except Exception as e:
            print("full_answer screenshot failed:", e)
        events.update({"prompt": PROMPT, "recorded_at": time.strftime("%Y-%m-%d %H:%M:%S %z"),
                       "viewport": [W, H, DPR], "url": page.url})
        json.dump(events, open(os.path.join(OUT, "events.json"), "w"), indent=1)
        json.dump(frames, open(os.path.join(OUT, "frames.json"), "w"))
        print(json.dumps(events, indent=1), "frames:", len(frames))
        await ctx.close()

asyncio.run(main())
