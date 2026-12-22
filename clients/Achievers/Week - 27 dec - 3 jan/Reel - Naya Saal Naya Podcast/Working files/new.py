"""Create this reel's own Reel Lab project (once) and upload the logo, the watermark, the real room photo and the host reference. Writes state.json.
  python new.py"""
import json, sys
from pathlib import Path
import httpx
from PIL import Image

HERE = Path(__file__).parent; ST = HERE / "state.json"
API = "http://localhost:3001/api/reel-lab/projects"
if ST.exists() and json.loads(ST.read_text()).get("project_id"):
    sys.exit("state.json already has a project; not creating another")

# the client's photo is 4080x2296: a 2048-wide copy is plenty as a reference
small = HERE / "source" / "real_room_2048.jpg"
im = Image.open(HERE / "source" / "real_room.png").convert("RGB"); im.resize((2048, round(im.height * 2048 / im.width)), Image.LANCZOS).save(small, quality=92)

with httpx.Client(timeout=180) as h:
    r = h.post(API, json={"title": "Achievers Studio - Naya Saal Naya Podcast (9:16)", "mode": "studio", "video_provider": "veo",
                          "video_model": "gemini-omni-1.2-flash", "aspect_ratio": "9:16"})
    r.raise_for_status(); d = r.json()["data"]
    s = {"project_id": d["id"], "assets": {}, "clips": {}}
    ST.write_text(json.dumps(s, indent=2)); print("project", d["id"], d.get("title"))
    for key, p in [("logo", HERE / "brand" / "achievers_studio_logo_tight.png"), ("watermark_color", HERE / "brand" / "prometrix_P_color.png"),
                   ("room_real", small), ("host_ref", HERE / "source" / "host_ref_booking_fA.png")]:
        mime = "image/png" if p.suffix == ".png" else "image/jpeg"
        a = h.post(f"{API}/{d['id']}/assets", files={"file": (p.name, p.read_bytes(), mime)}).json()["data"]
        s["assets"][key] = a["id"]; ST.write_text(json.dumps(s, indent=2)); print(key, a["id"], a.get("handle"))
