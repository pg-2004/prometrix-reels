"""Capture real KreoSight screens from the downloaded public build (serve.py on 127.0.0.1:5186) with DEMO data only.
Every /kreosight/api/v1/* call is answered from fixtures.py; every request to kreohealth.com or any other
outside host is blocked, so nothing live is ever read or written.
  python cap.py shot <app-path> <name> [--w 1600] [--h 900] [--wait 1500] [--steps steps.json]   -> cap/<name>.png (2x)
  python cap.py log  <app-path>                                                                   -> prints every API call
Steps (json list): {"click": css} {"fill": [css, text]} {"wait": ms} {"hover": css} {"shot": name} {"eval": js} {"scroll": [css, y]}"""
import importlib, json, re, sys
from pathlib import Path
from urllib.parse import urlparse, parse_qs
from playwright.sync_api import sync_playwright

HERE = Path(__file__).parent; CAP = HERE / "cap"; CAP.mkdir(exist_ok=True)
import os
APPS = {"sight": (5186, "kreosight"), "ent": (5187, "kreoent"), "derma": (5184, "kreoderma")}
PORT, SLUG = APPS[os.environ.get("APP", "sight")]
APP = f"http://127.0.0.1:{PORT}/{SLUG}/"
sys.path.insert(0, str(HERE)); import fixtures  # noqa: E402
from privacy_mask import snap  # noqa: E402  phone numbers / emails on screen are blurred in the saved PNG (YouTube PII removal, 17 Dec 2026)

# hide what only a developer sees: the dev role switcher and the React Query devtools badge
CLEAN = """(() => { const st = document.createElement('style');
  st.textContent = '.tsqd-parent-container, .tsqd-open-btn-container, [aria-label*="Tanstack"], [aria-label*="TanStack"] { display:none !important; }';
  document.head.appendChild(st);
  for (const el of document.querySelectorAll('div,section,label')) { if (/^\\s*Dev: viewing as/.test(el.textContent || '') && el.textContent.length < 200) { el.style.display = 'none'; } }
})()"""

def run(path, name=None, w=1600, h=900, wait=1500, steps=None, log_only=False):
    seen = []
    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome", args=["--force-color-profile=srgb", "--hide-scrollbars", "--use-fake-device-for-media-stream", "--use-fake-ui-for-media-stream"])
        ctx = b.new_context(viewport={"width": w, "height": h}, device_scale_factor=2, locale="en-IN", timezone_id="Asia/Kolkata", permissions=["microphone"])
        ctx.add_init_script("localStorage.setItem('kreo_access_token','dev-hardcoded-token');")

        EV = {"n": 0}
        def handle(route):
            req = route.request; u = urlparse(req.url)
            if u.hostname not in ("127.0.0.1", "localhost", "fonts.googleapis.com", "fonts.gstatic.com"):
                seen.append(("BLOCKED", req.method, req.url)); return route.abort()
            if f"/{SLUG}/api/v1/" not in u.path: return route.continue_()
            api = u.path.split(f"/{SLUG}/api/v1", 1)[1]; q = {k: v[0] for k, v in parse_qs(u.query).items()}
            if api.startswith("/voice-agent/events"):  # live stream: hold it open (shows "Live"); optionally push one incoming call first
                EV["n"] += 1
                if EV["n"] == 1 and fixtures.INCOMING:
                    return route.fulfill(status=200, content_type="text/event-stream", body="event: incoming_call\ndata: " + json.dumps(fixtures.INCOMING) + "\n\n")
                return None
            body = None
            try: body = req.post_data_json
            except Exception: body = req.post_data
            status, data = fixtures.answer(req.method, api, q, body)
            seen.append((status, req.method, api + ("?" + u.query if u.query else "")))
            route.fulfill(status=status, content_type="application/json", body=json.dumps(data))
        ctx.route("**/*", handle)
        pg = ctx.new_page(); pg.clock.set_system_time(fixtures.NOW)
        pg.on("pageerror", lambda e: seen.append(("PAGEERROR", "", str(e)[:200])))
        pg.goto(APP + path.lstrip("/"), wait_until="load"); pg.wait_for_timeout(wait); pg.evaluate(CLEAN)
        for st in steps or []:
            if "click" in st: pg.click(st["click"], timeout=8000)
            elif "fill" in st: pg.fill(st["fill"][0], st["fill"][1])
            elif "hover" in st: pg.hover(st["hover"])
            elif "wait" in st: pg.wait_for_timeout(st["wait"])
            elif "eval" in st:
                r = pg.evaluate(st["eval"])
                if r is not None: print("EVAL", json.dumps(r, ensure_ascii=False)[:1500], flush=True)
            elif "scroll" in st: pg.evaluate(f"document.querySelector({json.dumps(st['scroll'][0])}).scrollTop = {st['scroll'][1]}")
            elif "shot" in st: snap(pg, CAP / f"{st['shot']}.png")
            elif "select" in st:  # [selector-of-select-containing, regex for the option text]
                sel = pg.locator(st["select"][0]).first
                opts = sel.evaluate("s => [...s.options].map(o => [o.value, o.text])")
                v = next(v for v, txt in opts if re.search(st["select"][1], txt, re.I)); sel.select_option(v)
            elif "box" in st:
                bf = CAP / "boxes.json"; boxes = json.loads(bf.read_text()) if bf.exists() else {}
                try: bb = pg.locator(st["box"][1]).first.bounding_box(timeout=3000)
                except Exception: bb = None
                boxes[st["box"][0]] = [round(bb["x"], 1), round(bb["y"], 1), round(bb["width"], 1), round(bb["height"], 1)] if bb else None
                bf.write_text(json.dumps(boxes, indent=1))
        if name and not log_only: snap(pg, CAP / f"{name}.png")
        b.close()
    for s in seen: print(*s)
    return seen

if __name__ == "__main__":
    a = sys.argv[1:]; opt = {}
    for k in ("--w", "--h", "--wait"):
        if k in a: i = a.index(k); opt[k[2:]] = int(a[i + 1]); a = a[:i] + a[i + 2:]
    if "--steps" in a: i = a.index("--steps"); opt["steps"] = json.loads(Path(a[i + 1]).read_text(encoding="utf-8")); a = a[:i] + a[i + 2:]
    if a[0] == "log": run(a[1], log_only=True, **opt)
    else: run(a[1], a[2], **opt)
