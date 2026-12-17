"""Builds ToClean reel 2's timeline (shower filter) in CAST and exports it. Run ONE at a time (state.json).
  python tl.py up-audio <file> <key> | up-img <png> <key> | up-pic <mp4> <key> | save sample | render <name> [--wait]"""
import json, sys, time
from pathlib import Path
import httpx
HERE = Path(__file__).parent; ST = HERE / "state.json"; OUT = HERE / "out"; s = json.loads(ST.read_text()); BASE = f"http://localhost:3001/api/reel-lab/projects/{s['project_id']}"
def save_state(): ST.write_text(json.dumps(s, indent=2))
YELLOW = "#FFD400"; SAMPLE_END = 10.3; FULL_END = 28.6
# voice: (audio key, where it starts on the reel, trim in, trim out). Whole takes, pauses untouched.
VO = [("kanika_v1_2", 0.00, 0.25, 1.84), ("kanika_v2_1", 2.30, 0.10, 4.32), ("kanika_v3_1", 6.75, 0.25, 3.28)]
# the rest of the reel (voice picks: v4 take 1, v5 take 2, v6 take 2, v7 take 1, all word-perfect in Sarvam)
REST = [("kanika_v4_1", 10.25, 0.20, 5.70), ("kanika_v5_2", 16.00, 0.0, 5.12), ("kanika_v6_2", 21.55, 0.10, 2.40), ("kanika_v7_1", 24.30, 0.0, 3.28)]   # trim out at the end of the last word (v4 has 1.6 s of silence after it)
BED = 0.45; NAT = 1.0


def text(i, txt, a, b, y, em, **kw):
    d = {"id": f"t_{i}", "text": txt, "start": a, "end": b, "x": 0.5, "y": y, "w": 0.9, "em": em, "font": "times", "align": "center", "text_align": "center", "color": "#FFFFFF", "italic": False,
         "shadow": True, "stroke": 0.003, "stroke_color": "#0A0F1A", "background": False, "bg_color": "#000000", "bg_opacity": 0.0, "track": 1}
    d.update(kw); return d


def img(i, key, a, b, y, w, x=0.5, tr=2): return {"id": f"o_{i}", "asset_id": s["assets"][key], "start": a, "end": b, "full": False, "x": x, "y": y, "w": round(w, 4), "opacity": 1.0, "track": tr}


def build(kind):
    full = kind == "full"; end = FULL_END if full else SAMPLE_END
    video = [{"id": "v_pic", "clip_id": s["clips_up"][f"pic_{kind}"], "trim_in": 0.0, "trim_out": end, "volume": NAT, "muted": False, "transition": {"type": "cut", "duration": 0}}]
    aud = [{"id": f"a_vo{n}", "asset_id": s["audio"][k], "start": t, "trim_in": a, "trim_out": b, "volume": 1.0, "fade_in": 0.02, "fade_out": 0.04} for n, (k, t, a, b) in enumerate(VO + (REST if full else []))]
    aud.append({"id": "a_bed", "asset_id": s["audio"][f"bed_{kind}"], "start": 0.0, "trim_in": 0.0, "trim_out": end, "volume": BED, "fade_in": 0.0, "fade_out": 0.0})
    txt = [text("crust", "That white crust on your shower?", 0.10, 2.25, 0.905, 0.064, color=YELLOW, w=0.96),
           text("hard", "That's hard water.", 2.40, 4.00, 0.905, 0.064, color=YELLOW, w=0.96),
           text("falls", "And it falls on you every day.", 4.05, 6.65, 0.905, 0.064, color=YELLOW, w=0.96),
           text("name", "11-Layer Shower Filter", 7.85, 10.2 if full else end, 0.905, 0.088)]
    ov = [img("logo", "logo", 6.70, 15.9 if full else end, 0.066, 0.38, x=0.225)] + ([img("logo2", "logo", 18.7, 24.1, 0.066, 0.38, x=0.225)] if full else [])   # no logo while the photo is close on the adapters (it would sit on the filter)
    if full:
        sans = dict(font="poppins", shadow=True, stroke=0.0)
        txt += [text(f"step{i}", f"Step {i}", a, b, 0.06, 0.042, x=0.86, w=0.3, **sans) for i, a, b in ((1, 10.2, 11.15), (2, 11.15, 12.6), (3, 12.6, 14.3))]
        txt += [text("beech", "Bas beech mein.", 14.35, 15.9, 0.862, 0.098), text("between", "Just in between.", 14.45, 15.9, 0.935, 0.06, color=YELLOW),
                text("litres", "Up to 50,000 litres", 19.20, 21.4, 0.905, 0.085), text("every", "Every shower, filtered.", 22.30, 24.1, 0.905, 0.085),
                text("handle", "@its_to_clean", 26.0, end, 0.946, 0.036, **sans), text("ai", "Some scenes made with AI", 24.1, end, 0.975, 0.026, font="poppins", shadow=False, stroke=0.0, color="#DDDDDD")]
        ov += [img("logo_big", "logo", 24.1, end, 0.105, 0.60), img("price", "price", 24.35, end, 0.79, 0.66), img("button", "button", 25.95, end, 0.893, 0.60)]
    return {"version": 2, "video": video, "text": txt, "audio": aud, "overlay": ov, "captions": {"enabled": False}}


if __name__ == "__main__":
    c = sys.argv[1]
    with httpx.Client(timeout=900) as h:
        if c.startswith("up-"):
            p = Path(sys.argv[2]); key = sys.argv[3]; url, mime, box = {"up-audio": ("assets/audio", "audio/wav" if p.suffix == ".wav" else "audio/mpeg", "audio"), "up-img": ("assets", "image/png", "assets"), "up-pic": ("clips/upload", "video/mp4", "clips_up")}[c]
            d = h.post(f"{BASE}/{url}", files={"file": (p.name, p.read_bytes(), mime)}).json()["data"]; s.setdefault(box, {})[key] = d["id"]
            if d.get("duration_seconds"): s.setdefault("dur", {})[key] = float(d["duration_seconds"])
            save_state(); print(key, d["id"], d.get("duration_seconds"))
        elif c == "save":
            r = h.put(f"{BASE}/timeline", json={"timeline": build(sys.argv[2])}); print(r.status_code, r.json()["data"].get("duration_seconds") if r.status_code == 200 else r.text[:500])
        elif c == "render":
            t0 = time.time()
            if "--wait" not in sys.argv: print(h.post(f"{BASE}/render", json={"quality": "1080p"}).status_code)
            while True:
                time.sleep(5)
                try: d = h.get(f"{BASE}/render", timeout=60).json()["data"]
                except (httpx.HTTPError, ValueError): continue                                  # slow network: keep waiting, the export goes on in CAST
                if d.get("status") in ("done", "failed"):
                    print(int(time.time() - t0), d["status"], d.get("duration_seconds"), d.get("error"))
                    if d.get("final_video_url"): (OUT / f"{sys.argv[2]}.mp4").write_bytes(h.get(d["final_video_url"]).content)
                    break
