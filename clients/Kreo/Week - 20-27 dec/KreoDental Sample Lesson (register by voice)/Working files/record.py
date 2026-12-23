"""Record the 10-step 'register a patient by voice' lesson on the live KreoDental demo (kreohealth.com/kreodental-ux/dashboard).
The browser's microphone is a fake device that plays rec/mic.wav (a synthetic voice saying the step-3 sentence) from the moment the mic is opened.
  python record.py dry     -> steps 0-6 only, screenshots, NO video, does NOT register anyone
  python record.py take N  -> full 10 steps, video in rec/take<N>/, event times in rec/take<N>.json (registers Anita Verma ONCE)"""
import json, sys, time
from pathlib import Path
from playwright.sync_api import sync_playwright
HERE = Path(__file__).parent; REC = HERE / "rec"
URL = "https://kreohealth.com/kreodental-ux/dashboard"
MODE = sys.argv[1]; TAKE = sys.argv[2] if len(sys.argv) > 2 else "1"
CURSOR_JS = """
(() => { const mk = () => { if (document.getElementById('kcur')) return; const d = document.createElement('div'); d.id = 'kcur';
  d.style.cssText = 'position:fixed;left:-50px;top:-50px;width:26px;height:26px;margin:-13px 0 0 -13px;border-radius:50%;background:rgba(255,160,0,.35);border:3px solid #ff9f00;z-index:2147483647;pointer-events:none;transition:transform .08s;box-shadow:0 0 0 2px rgba(255,255,255,.7)';
  document.documentElement.appendChild(d); };
  addEventListener('mousemove', e => { mk(); const d = document.getElementById('kcur'); const z = parseFloat(getComputedStyle(document.documentElement).zoom) || 1; d.style.left = (e.clientX / z) + 'px'; d.style.top = (e.clientY / z) + 'px'; }, true);
  addEventListener('mousedown', () => { const d = document.getElementById('kcur'); if (d) d.style.transform = 'scale(.6)'; }, true);
  addEventListener('mouseup', () => { const d = document.getElementById('kcur'); if (d) d.style.transform = 'scale(1)'; }, true); })();
"""
ev = []; T0 = [0.0]
def mark(name, **k): ev.append({"t": round(time.time() - T0[0], 2), "e": name, **k}); print(ev[-1], flush=True)
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", args=["--use-fake-ui-for-media-stream", "--use-fake-device-for-media-stream",
        f"--use-file-for-fake-audio-capture={(REC / 'mic.wav').as_posix()}%noloop", "--hide-scrollbars", "--window-size=1920,1080"])
    kw = dict(viewport={"width": 1920, "height": 1080}, permissions=["microphone"], device_scale_factor=1)
    if MODE == "take": kw["record_video_dir"] = str(REC / f"take{TAKE}"); kw["record_video_size"] = {"width": 1920, "height": 1080}
    c = b.new_context(**kw); c.add_init_script(CURSOR_JS); T0[0] = time.time(); pg = c.new_page()
    pos = [960, 540]
    def go(x, y, steps=45, dur=0.9):
        n = steps
        for i in range(1, n + 1):
            f = i / n; f = f * f * (3 - 2 * f)
            pg.mouse.move(pos[0] + (x - pos[0]) * f, pos[1] + (y - pos[1]) * f); time.sleep(dur / n)
        pg.mouse.move(x, y); pos[0], pos[1] = x, y
    def centre(loc): bb = loc.bounding_box(); return bb["x"] + bb["width"] / 2, bb["y"] + bb["height"] / 2
    def point(loc, rest=2.0):
        time.sleep(0.5); x, y = centre(loc); go(x, y); x2, y2 = centre(loc)
        if abs(x2 - x) + abs(y2 - y) > 3: go(x2, y2, steps=12, dur=.25); x, y = x2, y2
        time.sleep(rest); return x, y
    def press(loc, rest=2.0, after=0.0):
        point(loc, rest); x, y = centre(loc); pg.mouse.move(x, y); pg.mouse.click(x, y); time.sleep(after)
    pg.goto(URL, wait_until="domcontentloaded"); pg.wait_for_timeout(5000)
    pg.get_by_role("button", name="Don’t show again").click(); pg.wait_for_timeout(1500); pg.mouse.move(960, 600); pos[:] = [960, 600]
    mark("start_today"); time.sleep(3.2)                                                    # hold still 3 s on Today
    newp = pg.get_by_role("button", name="New patient"); press(newp); mark("1_click_new_patient")
    pg.wait_for_selector("button[aria-label='Start voice dictation']"); time.sleep(2.0)
    mic = pg.locator("button[aria-label='Start voice dictation']"); press(mic); mark("2_click_mic")
    pg.wait_for_selector("text=Listening", timeout=20000); mark("2_listening"); pg.screenshot(path=str(REC / "s2_listening.png"))
    time.sleep(13.2); mark("3_speech_done")
    stop = pg.locator("button[aria-label='Stop recording']"); press(stop, rest=1.5); mark("4_click_mic_again")
    time.sleep(0.4); pg.screenshot(path=str(REC / "s4_working.png"))
    t_w = time.time(); name = pg.locator("input[placeholder='Patient name']")
    for _ in range(300):
        if name.input_value(): break
        time.sleep(.2)
    mark("5_filled", working_seconds=round(time.time() - t_w, 1)); time.sleep(2.0); pg.screenshot(path=str(REC / "s5_filled.png"))
    vals = {"patient": name.input_value(), "phone": pg.locator("input[placeholder='10-digit mobile']").input_value(), "age": pg.locator("input[placeholder='Years']").input_value(),
            "sex": pg.locator(".modal select").first.input_value()}
    mark("5_values", **vals)
    phone = pg.locator("input[placeholder='10-digit mobile']"); age = pg.locator("input[placeholder='Years']"); sex = pg.locator(".modal select").first
    for l in (name, phone, age, sex): point(l, rest=1.2)
    mark("6_pointer_done"); x, y = centre(age); go(x, y, dur=.5); pg.mouse.down(); time.sleep(.1); pg.mouse.up(); time.sleep(.6)
    pg.keyboard.press("End")
    for _ in range(3): pg.keyboard.press("Backspace"); time.sleep(.35)
    pg.keyboard.type("45", delay=350); mark("6_age_typed", age=age.input_value()); time.sleep(1.5); pg.screenshot(path=str(REC / "s6_age45.png"))
    book = pg.get_by_label("Also book appointment"); point(pg.get_by_text("Also book appointment"), rest=2.5)
    mark("7_pointed", booked=book.is_checked())
    if MODE == "dry":
        pg.screenshot(path=str(REC / "dry_end.png")); print(json.dumps(ev, indent=1)); c.close(); b.close(); sys.exit(0)
    reg = pg.get_by_role("button", name="Register patient"); press(reg); mark("8_click_register")
    pg.wait_for_selector("text=/registered as/", timeout=30000); mark("8_toast"); time.sleep(4.0); pg.screenshot(path=str(REC / "s8_toast.png"))
    close = pg.locator("button[aria-label='Close modal']"); press(close); mark("9_closed"); time.sleep(2.0)
    box = pg.locator("input[placeholder^='Search patients']").first; press(box, rest=1.0)
    pg.keyboard.type("Anita Verma", delay=170); mark("10_typed"); time.sleep(5.5); pg.screenshot(path=str(REC / "s10_search.png")); mark("10_end")
    vid = pg.video; c.close(); path = vid.path(); b.close()
    (REC / f"take{TAKE}.json").write_text(json.dumps({"events": ev, "video": str(path)}, indent=1)); print("video", path)
