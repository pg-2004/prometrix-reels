"""Builds the Prometrix DM ad timeline in this reel's own Reel Lab project (state.json). Run ONE at a time.
  python tl.py up-audio <file> <key> | up-img <png> <key> | up-pic <mp4> <key> | save sample
Export: python cast_export.py <project_id> out/<name>.mp4  (CAST's Export fails on this machine's ffmpeg 9)."""
import json, sys
from pathlib import Path
import httpx
HERE = Path(__file__).parent; ST = HERE / "state.json"; s = json.loads(ST.read_text()); BASE = f"http://localhost:3001/api/reel-lab/projects/{s['project_id']}"
def save_state(): ST.write_text(json.dumps(s, indent=2))
YELLOW = "#FFD400"; SAMPLE_END = 19.5; FULL_END = 60.5; GRID = 48.6; END = 54.2
# voice (Kanika, owner-picked as warmer): (audio key, start on reel, trim in, trim out). Whole takes, pauses untouched.
VO = [("kanika_b1_1", 0.60, 0.0, 2.48), ("kanika_b2_2", 3.80, 0.0, 8.05), ("kanika_b3_1", 12.30, 0.0, 6.00)]
# the rest (picks: b4 t2, b5 t1, b6 t1, b7 t1, b8 t2, b9 t2, b10 t1, b11 t2; all word-perfect in Sarvam, b9 ends falling, b11 t2 says "Prometrix" as one word)
REST = [("kanika_b4_2", 19.00, 0.0, 5.80), ("kanika_b5_1", 25.40, 0.0, 5.20), ("kanika_b6_1", 31.20, 0.0, 3.44), ("kanika_b7_1", 35.30, 0.0, 4.00),
        ("kanika_b8_2", 39.90, 0.0, 4.56), ("kanika_b9_2", 45.15, 0.0, 3.20), ("kanika_b10_1", 49.40, 0.0, 4.32), ("kanika_b11_2", 55.00, 0.0, 2.48)]
PAD = 0.30; SFX = 0.45


def text(i, txt, a, b, y, em, **kw):
    d = {"id": f"t_{i}", "text": txt, "start": a, "end": b, "x": 0.5, "y": y, "w": 0.9, "em": em, "font": "times", "align": "center", "text_align": "center", "color": "#FFFFFF", "italic": False,
         "shadow": True, "stroke": 0.003, "stroke_color": "#0A0F1A", "background": False, "bg_color": "#000000", "bg_opacity": 0.0, "track": 1}
    d.update(kw); return d


def img(i, key, a, b, y, w, x=0.5, tr=2): return {"id": f"o_{i}", "asset_id": s["assets"][key], "start": a, "end": b, "full": False, "x": x, "y": y, "w": round(w, 4), "opacity": 1.0, "track": tr}


def build(kind):
    full = kind == "full"; end = FULL_END if full else SAMPLE_END
    video = [{"id": "v_stage", "clip_id": s["clips_up"][f"stage_{kind}"], "trim_in": 0.0, "trim_out": end, "volume": 0.0, "muted": True, "transition": {"type": "cut", "duration": 0}}]
    aud = [{"id": f"a_vo{n}", "asset_id": s["audio"][k], "start": t, "trim_in": a, "trim_out": b, "volume": 1.0, "fade_in": 0.02, "fade_out": 0.05} for n, (k, t, a, b) in enumerate(VO + (REST if full else []))]
    aud += [{"id": "a_pad", "asset_id": s["audio"][f"pad_{kind}"], "start": 0.0, "trim_in": 0.0, "trim_out": end, "volume": PAD, "fade_in": 0.0, "fade_out": 0.0},
            {"id": "a_sfx", "asset_id": s["audio"][f"sfx_{kind}"], "start": 0.0, "trim_in": 0.0, "trim_out": end, "volume": SFX, "fade_in": 0.0, "fade_out": 0.0}]
    txt = [text("hook", "Customer aapko kahan dhundta hai?", 0.60, 3.35, 0.872, 0.064, w=0.98),
           text("hook_en", "Where do your customers look for you?", 0.70, 3.35, 0.932, 0.056, color=YELLOW),
           text("gbp", "Google Business Profile", 4.50, 11.70, 0.90, 0.085),
           text("search", "Search", 12.60, 18.55 if full else end, 0.90, 0.09)]
    ov = [img("logo", "logo", 0.0, END if full else end, 0.062, 0.38, x=0.225)]
    if full:
        txt += [text(k, w, a, b, 0.90, 0.09) for k, w, a, b in (("web", "Website", 19.55, 24.95), ("ig", "Instagram", 25.85, 30.75), ("fb", "Facebook", 31.50, 34.85),
                ("pod", "Podcast", 35.50, 39.45), ("ads", "Ads", 40.05, 44.70), ("rep", "Monthly report", 45.35, 48.55))]
        txt += [text("team", "Har jagah. Ek team.", 50.25, END - 0.05, 0.90, 0.095),
                text("svc1", "Social media · Ads · Websites", 55.10, end, 0.478, 0.05, color="#E8EEF6"),
                text("svc2", "Google Business Profile", 55.25, end, 0.52, 0.05, color="#E8EEF6"),
                text("url", "prometrix.ai", 56.55, end, 0.895, 0.045)]
        ov += [img("logo_big", "logo", END + 0.35, end, 0.40, 0.76), img("button", "button", 56.35, end, 0.825, 0.56)]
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
