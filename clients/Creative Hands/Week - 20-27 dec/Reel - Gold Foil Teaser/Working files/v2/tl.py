"""CAST timeline for the Gold Foil teaser v2: the locally rendered beat edit (one clip) + the owner's music. python tl.py"""
import json
from pathlib import Path
import httpx
HERE = Path(__file__).parent; ST = HERE / "state.json"; s = json.loads(ST.read_text())
BASE = f"http://localhost:3001/api/reel-lab/projects/{s['project_id']}"; c = httpx.Client(timeout=300)
if "beat_edit" not in s["clips"]:
    p = HERE / "out" / "beat_edit.mp4"
    s["clips"]["beat_edit"] = c.post(f"{BASE}/clips/upload", files={"file": (p.name, p.read_bytes(), "video/mp4")}).json()["data"]["id"]
if "owner_music" not in s["assets"]:
    p = HERE / "out" / "owner_music.mp3"
    s["assets"]["owner_music"] = c.post(f"{BASE}/assets/audio", files={"file": (p.name, p.read_bytes(), "audio/mpeg")}).json()["data"]["id"]
ST.write_text(json.dumps(s, indent=2))
tl = {"version": 2, "video": [{"id": "v_edit", "clip_id": s["clips"]["beat_edit"], "trim_in": 0.0, "trim_out": 9.4, "volume": 0.0, "muted": True, "transition": {"type": "cut", "duration": 0.1}}],
      "text": [], "overlay": [], "captions": {"enabled": False, "asset_id": None, "style": "clean", "font": "poppins"},
      "audio": [{"id": "a_music", "asset_id": s["assets"]["owner_music"], "start": 0.0, "trim_in": 0.0, "trim_out": 9.4, "volume": 1.0, "fade_in": 0.0, "fade_out": 0.0}]}
d = c.put(f"{BASE}/timeline", json={"timeline": tl}).json()["data"]; print("duration", d["duration_seconds"])
