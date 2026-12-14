"""Builds the ToClean welcome reel's timeline in CAST and exports it. Run ONE at a time (state.json).
  python tl.py up-audio <file> <key> | up-img <png> <key> | up-pic <mp4> <key> | save sample <kanika|nivaan> | save full kanika | render <name>"""
import json, subprocess, sys, time
from pathlib import Path
import httpx
HERE = Path(__file__).parent; ST = HERE / "state.json"; OUT = HERE / "out"; s = json.loads(ST.read_text()); BASE = f"http://localhost:3001/api/reel-lab/projects/{s['project_id']}"
def save_state(): ST.write_text(json.dumps(s, indent=2))
YELLOW = "#FFD400"; SAMPLE_END = 10.0
# voice: (audio key, where it starts on the reel, trim in, trim out). Only the long gaps between "cook", "play" and "splash" are shortened, at silences.
VO = {"kanika": [("kanika_v1", 0.10, 0.0, 2.45), ("kanika_v1", 2.61, 3.95, 4.95), ("kanika_v1", 4.59, 5.45, 6.80), ("kanika_v2", 6.20, 0.0, 2.40)],
      "nivaan": [("nivaan_v1", 0.10, 0.0, 2.20), ("nivaan_v1", 2.62, 2.78, 3.62), ("nivaan_v1", 4.58, 4.02, 4.96), ("nivaan_v2", 6.54, 0.0, 2.08)]}
VOL = {"kanika": 1.0, "nivaan": 1.0}; BED = 0.5; NAT = 0.9


def text(i, txt, a, b, y, em, **kw):
    d = {"id": f"t_{i}", "text": txt, "start": a, "end": b, "x": 0.5, "y": y, "w": 0.9, "em": em, "font": "times", "align": "center", "text_align": "center", "color": "#FFFFFF", "italic": False,
         "shadow": True, "stroke": 0.003, "stroke_color": "#0A0F1A", "background": False, "bg_color": "#000000", "bg_opacity": 0.0, "track": 1}
    d.update(kw); return d


def img(i, key, a, b, y, w, x=0.5, tr=2): return {"id": f"o_{i}", "asset_id": s["assets"][key], "start": a, "end": b, "full": False, "x": x, "y": y, "w": round(w, 4), "opacity": 1.0, "track": tr}


# the rest of the reel: (audio key, start, trim in, trim out). Gaps between the four scents are shortened a little at silences, words untouched.
REST = [("kanika_v3", 9.24, 0.0, 2.32), ("kanika_v4", 12.04, 0.0, 2.88), ("kanika_v5", 15.06, 0.0, 1.05), ("kanika_v5", 16.74, 3.54, 4.40), ("kanika_v5", 17.72, 4.56, 5.24), ("kanika_v5", 18.47, 5.52, 6.20),
        ("kanika_v5", 19.22, 6.50, 7.12), ("kanika_v6", 20.04, 0.0, 2.25), ("kanika_v6", 22.27, 2.38, 4.00), ("kanika_v7", 24.27, 2.04, 5.92)]
FULL_END = 28.5; END = 24.0
WORDS = [("kitchen", 9.5, 12.0, 692), ("taps", 12.0, 15.0, 1009), ("floors", 15.0, 16.75, 589), ("lavender", 16.75, 17.75, 817), ("rose", 17.75, 18.5, 464), ("lemon", 18.5, 19.25, 625), ("teatree", 19.25, 20.0, 722), ("hands", 20.0, 22.25, 604), ("shower", 22.25, 24.0, 693)]


def build(kind, voice):
    full = kind == "full"; end = FULL_END if full else SAMPLE_END
    video = [{"id": "v_pic", "clip_id": s["clips_up"][f"pic_{kind}"], "trim_in": 0.0, "trim_out": end, "volume": NAT, "muted": False, "transition": {"type": "cut", "duration": 0}}]
    aud = [{"id": f"a_vo{n}", "asset_id": s["audio"][k], "start": t, "trim_in": a, "trim_out": b, "volume": VOL[voice], "fade_in": 0.02, "fade_out": 0.04} for n, (k, t, a, b) in enumerate(VO[voice] + (REST if full else []))]
    aud.append({"id": "a_bed", "asset_id": s["audio"][f"bed_{kind}"], "start": 0.0, "trim_in": 0.0, "trim_out": end, "volume": BED, "fade_in": 0.0, "fade_out": 0.0})
    txt = [text("made", "A home is made…", 0.20, 1.55, 0.90, 0.095, color=YELLOW), text("after", "And after all that…", 6.30, 7.90, 0.90, 0.095, color=YELLOW)]
    ov = [img("cook", "w_cook", 1.58, 2.5, 0.888, 800 / 1080), img("play", "w_play", 2.5, 4.5, 0.888, 782 / 1080), img("splash", "w_splash", 4.5, 6.0, 0.888, 979 / 1080)]
    if full:
        ov += [img(k, f"w_{k}", a, b, 0.888, w / 1080) for k, a, b, w in WORDS]
        ov += [img("logo", "logo_oval", 9.5, 22.25, 0.066, 0.35, x=0.215), img("welcome", "w_welcome", END, end, 0.105, 706 / 1080), img("tagline", "w_tagline", END + 0.5, end, 0.366, 1000 / 1080), img("button", "w_button", 25.9, end, 0.854, 800 / 1080)]
        sans = dict(font="poppins", color="#04247E", shadow=False, stroke=0.0)
        txt += [text("oils", "Natural essential oil scents", 16.75, 20.0, 0.952, 0.056), text("handle", "@its_to_clean", 25.9, end, 0.911, 0.036, **sans), text("ai", "Some scenes made with AI", END, end, 0.962, 0.026, **sans)]
    return {"version": 2, "video": video, "text": txt, "audio": aud, "overlay": ov, "captions": {"enabled": False}}


if __name__ == "__main__":
    c = sys.argv[1]
    with httpx.Client(timeout=900) as h:
        if c.startswith("up-"):
            p = Path(sys.argv[2]); key = sys.argv[3]; url, mime, box = {"up-audio": ("assets/audio", "audio/wav" if p.suffix == ".wav" else "audio/mpeg", "audio"), "up-img": ("assets", "image/png", "assets"), "up-pic": ("clips/upload", "video/mp4", "clips_up")}[c]
            d = h.post(f"{BASE}/{url}", files={"file": (p.name, p.read_bytes(), mime)}).json()["data"]; s.setdefault(box, {})[key] = d["id"]; save_state(); print(key, d["id"], d.get("duration_seconds"))
        elif c == "save":
            r = h.put(f"{BASE}/timeline", json={"timeline": build(sys.argv[2], sys.argv[3])}); print(r.status_code, r.json()["data"].get("duration_seconds") if r.status_code == 200 else r.text[:500])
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
