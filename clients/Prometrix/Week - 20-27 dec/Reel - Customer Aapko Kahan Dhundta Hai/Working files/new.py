"""Creates this reel's own Reel Lab project (9:16). Run once.
  python new.py"""
import json
from pathlib import Path
import httpx
HERE = Path(__file__).parent; ST = HERE / "state.json"; API = "http://localhost:3001/api/reel-lab/projects"
if ST.exists(): raise SystemExit("state.json exists: the project is already made")
with httpx.Client(timeout=120) as h:
    r = h.post(API, json={"title": "Prometrix DM ad: Customer aapko kahan dhundta hai? (9:16)", "mode": "studio",
                          "video_provider": "veo", "video_model": "gemini-omni-1.2-flash", "aspect_ratio": "9:16"}).json()["data"]
print("project", r["id"], r.get("title"))
ST.write_text(json.dumps({"project_id": r["id"], "assets": {}, "audio": {}}, indent=2))
