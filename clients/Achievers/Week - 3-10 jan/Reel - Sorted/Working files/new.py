"""Create this reel's own Reel Lab project (once) and upload the logo and the colour P watermark. Writes state.json.
  python new.py"""
import json, sys
from pathlib import Path
import httpx
HERE = Path(__file__).parent; ST = HERE / "state.json"; API = "http://localhost:3001/api/reel-lab/projects"
if ST.exists() and json.loads(ST.read_text()).get("project_id"): sys.exit("state.json already has a project; not creating another")
with httpx.Client(timeout=180) as h:
    r = h.post(API, json={"title": "Achievers Studio - Sorted (9:16)", "mode": "studio", "video_provider": "veo", "video_model": "gemini-omni-1.2-flash", "aspect_ratio": "9:16"})
    r.raise_for_status(); d = r.json()["data"]; s = {"project_id": d["id"], "assets": {}, "audio": {}, "clips_up": {}, "dur": {}}
    ST.write_text(json.dumps(s, indent=2)); print("project", d["id"], d.get("title"))
    for key, p in [("watermark_color", HERE / "brand" / "prometrix_P_color.png")]:
        a = h.post(f"{API}/{d['id']}/assets", files={"file": (p.name, p.read_bytes(), "image/png")}).json()["data"]
        s["assets"][key] = a["id"]; ST.write_text(json.dumps(s, indent=2)); print(key, a["id"])
