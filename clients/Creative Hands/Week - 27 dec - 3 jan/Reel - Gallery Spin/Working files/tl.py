"""CAST timeline for Gallery Spin: the HTML-stage clip (muted), split into parts with their own speed, + Suno music track 1 from 2.789 s.
python tl.py <clip name in out/> [fade_out]     e.g. python tl.py full60_v3 1.6
Owner 29 Dec: the spin (stage 9.0-32.4 s, from the burst into the ring to the start of the rise) plays at 1.3x.
That part is 39 beats long; at 1.3x it takes 30 beats (18.0 s), so exactly 9 beats are removed and the music can run
straight through: everything after the spin stays on the beat. Reel = 54.6 s.
Then: python ../../../../../tools/add_watermark.py <project_id>   (colour P; kept by this script if already there)"""
import json, sys
from pathlib import Path
import httpx
HERE = Path(__file__).parent; ST = HERE / "state.json"; s = json.loads(ST.read_text())
name = sys.argv[1]; fo = float(sys.argv[2]) if len(sys.argv) > 2 else 1.6
MUSIC_IN = 2.789
PARTS = [(0.0, 9.0, 1.0, "v_logo"), (9.0, 32.4, 1.3, "v_spin"), (32.4, 60.0, 1.0, "v_show")]   # (stage in, stage out, speed, id)
BASE = f"http://localhost:3001/api/reel-lab/projects/{s['project_id']}"; c = httpx.Client(timeout=600)
if name not in s["clips"]:
    p = HERE / "out" / f"{name}.mp4"
    s["clips"][name] = c.post(f"{BASE}/clips/upload", files={"file": (p.name, p.read_bytes(), "video/mp4")}).json()["data"]["id"]
if "music_1" not in s["assets"]:
    p = HERE / "out" / "music_1.mp3"
    s["assets"]["music_1"] = c.post(f"{BASE}/assets/audio", files={"file": (p.name, p.read_bytes(), "audio/mpeg")}).json()["data"]["id"]
ST.write_text(json.dumps(s, indent=2))
video = []
for a, b, sp, vid in PARTS:
    it = {"id": vid, "clip_id": s["clips"][name], "trim_in": a, "trim_out": b, "volume": 0.0, "muted": True, "transition": {"type": "cut", "duration": 0.1}}
    if sp != 1.0: it["speed"] = sp
    video.append(it)
dur = round(sum((b - a) / sp for a, b, sp, _ in PARTS), 3)
old = c.get(f"{BASE}/timeline").json().get("data", {}); old = old.get("timeline", old) if isinstance(old, dict) else {}
tl = {"version": 2, "video": video,
      "text": [], "overlay": [o for o in (old.get("overlay") or []) if o.get("id") == "o_prometrix_wm"],
      "captions": {"enabled": False, "asset_id": None, "style": "clean", "font": "poppins"},
      "audio": [{"id": "a_music", "asset_id": s["assets"]["music_1"], "start": 0.0, "trim_in": MUSIC_IN, "trim_out": MUSIC_IN + dur, "volume": 1.0, "fade_in": 0.0, "fade_out": fo}]}
d = c.put(f"{BASE}/timeline", json={"timeline": tl}).json()["data"]
print("planned", dur, "CAST duration", d.get("duration_seconds"), "overlays kept", len(tl["overlay"]))
print("video items:", [(v["id"], v["trim_in"], v["trim_out"], v.get("speed", 1)) for v in d.get("timeline", tl)["video"]])
