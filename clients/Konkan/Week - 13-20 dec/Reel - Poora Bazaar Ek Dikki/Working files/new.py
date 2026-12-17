"""Creates this reel's own Reel Lab project (9:16, Omni 1.2) and uploads the brand pieces. Run once.
  python new.py"""
import json
from pathlib import Path
import httpx
from PIL import Image
HERE = Path(__file__).parent; ST = HERE / "state.json"; API = "http://localhost:3001/api/reel-lab/projects"
if ST.exists(): raise SystemExit("state.json exists: the project is already made")
# the official cut-out on a white 2:3 canvas (gpt-image keeps framing only for 2:3 references)
im = Image.open(HERE / "brand" / "nduro2_cutout.png").convert("RGBA"); im = im.crop(im.getchannel("A").getbbox())
s = 900 / im.width; im = im.resize((900, int(im.height * s)), Image.LANCZOS)
can = Image.new("RGB", (1024, 1536), "white"); can.paste(im, ((1024 - im.width) // 2, (1536 - im.height) // 2 + 80), im)
can.save(HERE / "brand" / "nduro2_ref_2x3.png")
with httpx.Client(timeout=300) as h:
    r = h.post(API, json={"title": "Konkan GreenCo: NDuro 2.0, Poora bazaar ek dikki mein (9:16)", "mode": "studio", "video_provider": "veo",
                          "video_model": "gemini-omni-1.2-flash", "aspect_ratio": "9:16"}).json()["data"]
    st = {"project_id": r["id"], "assets": {}}; print("project", r["id"], r.get("title"))
    for key, f in (("nduro_ref", "nduro2_ref_2x3.png"), ("logo_pill", "logo_pill.png")):
        p = HERE / "brand" / f
        st["assets"][key] = h.post(f"{API}/{r['id']}/assets", files={"file": (p.name, p.read_bytes(), "image/png")}).json()["data"]["id"]
        print(key, st["assets"][key])
ST.write_text(json.dumps(st, indent=2))
