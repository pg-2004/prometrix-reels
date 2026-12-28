"""Creates this reel's own Reel Lab project (9:16). Run once."""
import json
from pathlib import Path
import httpx
ST = Path(__file__).parent / "state.json"
if ST.exists(): raise SystemExit("state.json exists: the project is already made")
r = httpx.post("http://localhost:3001/api/reel-lab/projects", timeout=120, json={"title": "TCT — Pichhle saal ki mithai (New Year dental check-up)", "mode": "studio",
    "video_provider": "veo", "video_model": "gemini-omni-1.2-flash", "aspect_ratio": "9:16"}).json()["data"]
print("project", r["id"], r.get("title")); ST.write_text(json.dumps({"project_id": r["id"], "assets": {}, "clips": {}, "audio": {}}, indent=2))
