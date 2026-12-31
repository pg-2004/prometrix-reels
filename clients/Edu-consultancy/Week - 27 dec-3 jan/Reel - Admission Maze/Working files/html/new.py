"""Creates the HTML version's own Reel Lab project (9:16). Run once. (The teammate's Omni project 73eb05be stays untouched.)"""
import json
from pathlib import Path
import httpx
ST = Path(__file__).parent / "state.json"
if ST.exists(): raise SystemExit("state.json exists: the project is already made")
r = httpx.post("http://localhost:3001/api/reel-lab/projects", timeout=120, json={"title": "Edu Consultancy - The Admission Maze, 3D HTML (9:16)", "mode": "studio",
    "video_provider": "veo", "video_model": "gemini-omni-1.2-flash", "aspect_ratio": "9:16"}).json()["data"]
print("project", r["id"], r.get("title")); ST.write_text(json.dumps({"project_id": r["id"], "assets": {}, "clips": {}}, indent=2))
