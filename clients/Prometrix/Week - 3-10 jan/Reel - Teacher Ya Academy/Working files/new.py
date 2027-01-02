"""Creates this reel's own Reel Lab project. Ananya's clips are made 16:9 (cropped into the lower half of the 9:16 reel). Run once.
  python new.py"""
import json
from pathlib import Path
import httpx
HERE = Path(__file__).parent; ST = HERE / "state.json"; API = "http://localhost:3001/api/reel-lab/projects"
if ST.exists(): raise SystemExit("state.json exists: the project is already made")
with httpx.Client(timeout=120) as h:
    r = h.post(API, json={"title": "Prometrix VIDYA: Owner ya clerk? (Ananya, split screen)", "mode": "studio",
                          "video_provider": "veo", "video_model": "gemini-omni-1.2-flash", "aspect_ratio": "16:9"})
    print(r.status_code); d = r.json()["data"]
print("project", d["id"], d.get("title"), d.get("aspect_ratio"), d.get("frame"))
ST.write_text(json.dumps({"project_id": d["id"], "assets": {}, "clips": {}, "audio": {}}, indent=2))
