"""Builds the Kreo "Six clinics, one Kreo" timeline in this reel's own Reel Lab project (state.json). Run ONE at a time.
  python tl.py up-audio <file> <key> | up-img <png> <key> | up-pic <mp4> <key> | save sample
Export: python cast_export.py <project_id> out/<name>.mp4  (CAST's Export fails on this machine's ffmpeg 9).
Owner's Kreo rules: real screens only, music bed at 0.35, no tap/ring/pop sfx; statements in big white serif at the bottom."""
import json, sys
from pathlib import Path
import httpx
HERE = Path(__file__).parent; ST = HERE / "state.json"; s = json.loads(ST.read_text()); BASE = f"http://localhost:3001/api/reel-lab/projects/{s['project_id']}"
def save_state(): ST.write_text(json.dumps(s, indent=2))
SAMPLE_END = 10.9
PAD = 0.35
# voice: (audio key, start on reel, trim in, trim out). Whole takes, pauses untouched. Filled in once the takes are picked.
VO = [("nivaan_h1_2", 0.40, 0.0, 3.68), ("nivaan_h2_1", 4.35, 0.0, 2.08), ("nivaan_c1_1", 7.95, 0.0, 0.64)]


def text(i, txt, a, b, y, em, **kw):
    d = {"id": f"t_{i}", "text": txt, "start": a, "end": b, "x": 0.5, "y": y, "w": 0.9, "em": em, "font": "times", "align": "center", "text_align": "center", "color": "#FFFFFF", "italic": False,
         "shadow": True, "stroke": 0.003, "stroke_color": "#0A0F1A", "background": False, "bg_color": "#000000", "bg_opacity": 0.0, "track": 1}
    d.update(kw); return d


def build(kind):
    end = SAMPLE_END
    video = [{"id": "v_stage", "clip_id": s["clips_up"][f"stage_{kind}"], "trim_in": 0.0, "trim_out": end, "volume": 0.0, "muted": True, "transition": {"type": "cut", "duration": 0}}]
    aud = [{"id": f"a_vo{n}", "asset_id": s["audio"][k], "start": t, "trim_in": a, "trim_out": b, "volume": 1.0, "fade_in": 0.02, "fade_out": 0.05} for n, (k, t, a, b) in enumerate(VO)]
    aud += [{"id": "a_pad", "asset_id": s["audio"][f"pad_{kind}"], "start": 0.0, "trim_in": 0.0, "trim_out": end, "volume": PAD, "fade_in": 0.0, "fade_out": 0.3}]
    txt = [text("hook", "Same clinic software?", 0.45, 3.95, 0.90, 0.085),
           text("turn", "Six clinics. One Kreo.", 4.6, 7.35, 0.90, 0.085),
           text("teeth", "Teeth.", 7.95, end, 0.90, 0.095)]
    return {"version": 2, "video": video, "text": txt, "audio": aud, "overlay": [], "captions": {"enabled": False}}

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
