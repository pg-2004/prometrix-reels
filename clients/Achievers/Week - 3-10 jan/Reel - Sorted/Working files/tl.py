"""Builds the "Sorted." timeline in this reel's own Reel Lab project (state.json). Run ONE at a time.
  python tl.py up-audio <file> <key> | up-pic <mp4> <key> | save sample|full
Export: venv python cast_export.py <project_id> <ABSOLUTE out.mp4>  (CAST's own Export fails on this machine's ffmpeg 9)."""
import json, sys
from pathlib import Path
import httpx
HERE = Path(__file__).parent; ST = HERE / "state.json"; s = json.loads(ST.read_text()); BASE = f"http://localhost:3001/api/reel-lab/projects/{s['project_id']}"
def save_state(): ST.write_text(json.dumps(s, indent=2))
ENDS = {"sample": 8.7}            # stage clip is a few frames longer (export frame rule)
MUSIC, SFX = 0.14, 0.5

def build(kind):
    P = json.loads((HERE / "out" / f"plan_{kind}.json").read_text()); end = ENDS.get(kind) or round(P["end"] - 0.05, 2)
    video = [{"id": "v_stage", "clip_id": s["clips_up"][f"stage_{kind}"], "trim_in": 0.0, "trim_out": end, "volume": 0.0, "muted": True, "transition": {"type": "cut", "duration": 0}}]
    aud = [{"id": f"a_vo{n}", "asset_id": s["audio"][k], "start": t, "trim_in": 0.0, "trim_out": s["dur"][k], "volume": 1.0, "fade_in": 0.01, "fade_out": 0.05}
           for n, (k, t) in enumerate(P["vo"])]
    aud += [{"id": "a_sfx", "asset_id": s["audio"][f"sfx_{kind}"], "start": 0.0, "trim_in": 0.0, "trim_out": end, "volume": SFX, "fade_in": 0.0, "fade_out": 0.0},
            {"id": "a_music", "asset_id": s["audio"]["music"], "start": 0.0, "trim_in": 0.0, "trim_out": end, "volume": MUSIC, "fade_in": 0.3, "fade_out": 0.6}]
    ov = [{"id": "o_prometrix_wm", "asset_id": s["assets"]["watermark_color"], "full": True, "start": 0.0, "end": 0.0, "track": 0,
           "x": 0.923, "y": 0.9635, "w": 0.06, "opacity": 0.8}]
    return {"version": 2, "video": video, "text": [], "audio": aud, "overlay": ov, "captions": {"enabled": False}}

if __name__ == "__main__":
    c = sys.argv[1]
    with httpx.Client(timeout=900) as h:
        if c.startswith("up-"):
            p = Path(sys.argv[2]); key = sys.argv[3]
            url, mime, box = {"up-audio": ("assets/audio", "audio/wav" if p.suffix == ".wav" else "audio/mpeg", "audio"), "up-pic": ("clips/upload", "video/mp4", "clips_up")}[c]
            d = h.post(f"{BASE}/{url}", files={"file": (p.name, p.read_bytes(), mime)}).json()["data"]; s.setdefault(box, {})[key] = d["id"]
            if d.get("duration_seconds"): s.setdefault("dur", {})[key] = float(d["duration_seconds"])
            save_state(); print(key, d["id"], d.get("duration_seconds"))
        elif c == "save":
            r = h.put(f"{BASE}/timeline", json={"timeline": build(sys.argv[2])}); print(r.status_code, r.json()["data"].get("duration_seconds") if r.status_code == 200 else r.text[:500])
