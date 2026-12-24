"""Creates this reel's own Reel Lab project (9:16, Omni 1.2) and uploads the logo pill. Run once.
  python new.py"""
import json
from pathlib import Path
import httpx
HERE = Path(__file__).parent; ST = HERE / "state.json"; API = "http://localhost:3001/api/reel-lab/projects"
if ST.exists(): raise SystemExit("state.json exists: the project is already made")
with httpx.Client(timeout=300) as h:
    r = h.post(API, json={"title": "Konkan GreenCo: Rooftop solar, Solar Khabar news reel (9:16)", "mode": "studio", "video_provider": "veo",
                          "video_model": "gemini-omni-1.2-flash", "aspect_ratio": "9:16"}).json()["data"]
    st = {"project_id": r["id"], "assets": {}}; print("project", r["id"], r.get("title"))
    p = HERE / "brand" / "logo_pill.png"
    st["assets"]["logo_pill"] = h.post(f"{API}/{r['id']}/assets", files={"file": (p.name, p.read_bytes(), "image/png")}).json()["data"]["id"]
    print("logo_pill", st["assets"]["logo_pill"])
ST.write_text(json.dumps(st, indent=2))
