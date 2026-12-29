"""CAST timeline for Gallery Spin: the HTML-stage clip (muted) + Suno music track 1 from 2.789 s (the stage is timed to its beat).
python tl.py <clip name in out/> <seconds> [fade_out]     e.g. python tl.py sample20 20 0.8
Then: python ../../../../../tools/add_watermark.py <project_id>   (colour P)"""
import json, sys
from pathlib import Path
import httpx
HERE = Path(__file__).parent; ST = HERE / "state.json"; s = json.loads(ST.read_text())
name, dur = sys.argv[1], float(sys.argv[2]); fo = float(sys.argv[3]) if len(sys.argv) > 3 else 0.8
MUSIC_IN = 2.789
BASE = f"http://localhost:3001/api/reel-lab/projects/{s['project_id']}"; c = httpx.Client(timeout=600)
if name not in s["clips"]:
    p = HERE / "out" / f"{name}.mp4"
    s["clips"][name] = c.post(f"{BASE}/clips/upload", files={"file": (p.name, p.read_bytes(), "video/mp4")}).json()["data"]["id"]
if "music_1" not in s["assets"]:
    p = HERE / "out" / "music_1.mp3"
    s["assets"]["music_1"] = c.post(f"{BASE}/assets/audio", files={"file": (p.name, p.read_bytes(), "audio/mpeg")}).json()["data"]["id"]
ST.write_text(json.dumps(s, indent=2))
old = c.get(f"{BASE}/timeline").json().get("data", {}); old = old.get("timeline", old) if isinstance(old, dict) else {}
tl = {"version": 2,
      "video": [{"id": "v_stage", "clip_id": s["clips"][name], "trim_in": 0.0, "trim_out": dur, "volume": 0.0, "muted": True, "transition": {"type": "cut", "duration": 0.1}}],
      "text": [], "overlay": [o for o in (old.get("overlay") or []) if o.get("id") == "o_prometrix_wm"],
      "captions": {"enabled": False, "asset_id": None, "style": "clean", "font": "poppins"},
      "audio": [{"id": "a_music", "asset_id": s["assets"]["music_1"], "start": 0.0, "trim_in": MUSIC_IN, "trim_out": MUSIC_IN + dur, "volume": 1.0, "fade_in": 0.0, "fade_out": fo}]}
d = c.put(f"{BASE}/timeline", json={"timeline": tl}).json()["data"]; print("duration", d.get("duration_seconds"), "overlays kept", len(tl["overlay"]))
