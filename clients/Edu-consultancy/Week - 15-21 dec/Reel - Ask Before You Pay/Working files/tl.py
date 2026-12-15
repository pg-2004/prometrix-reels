"""Build the CAST timeline for the "Ask before you pay" opening (Clip 1 + overlays + pops).
Uploads any graphic not yet in state.json["assets"]. Times come from the clip's word timestamps (clip1_transcript.json).
Run: <CAST venv python> tl.py"""
import json
from pathlib import Path
import httpx
from PIL import Image

HERE = Path(__file__).parent; ST = HERE / "state.json"; G = HERE / "graphics" / "gfx"
s = json.loads(ST.read_text()); BASE = f"http://localhost:3001/api/reel-lab/projects/{s['project_id']}"
c = httpx.Client(timeout=120)

CLIP = "clip1"
# Omni said "exact course" twice (7.68 and 8.24 s). Cut the second one in the pauses either side:
# keep 24 fps frames 0-180 (to 7.542) and 211-239 (8.791-10.0) -> "this exact course, approved?" as scripted.
CUTS = [(0.0, 7.542), (8.791, 10.0)]
CLIP_LEN = round(sum(b - a for a, b in CUTS), 3)
T_ONE = 4.35    # "One." (whisper small 4.32 / medium 4.40), before the cut so unchanged
CARD_Y = 0.875  # bottom band: the four-finger gesture (y 0.56-0.81 at 3 s) and his face stay clear


def wpx(name): return Image.open(G / f"{name}.png").width / 2 / 1080


# name: (start, end, x-centre, y-centre, width)
OV = {
    "logo_box": (0.0, CLIP_LEN, 0.895, 0.085, 0.12),
    "hook": (0.0, T_ONE, 0.5, CARD_Y, wpx("hook")),
    "q1": (T_ONE, CLIP_LEN, 0.5, CARD_Y, wpx("q1")),
}
POPS = ["q1"]


def up(name, kind):
    key = name if kind == "img" else f"snd_{name}"
    if key in s["assets"]: return s["assets"][key]
    p = G / (f"{name}.png" if kind == "img" else f"{name}.wav")
    url = f"{BASE}/assets" if kind == "img" else f"{BASE}/assets/audio"
    r = c.post(url, files={"file": (p.name, p.read_bytes(), "image/png" if kind == "img" else "audio/wav")}); r.raise_for_status()
    s["assets"][key] = r.json()["data"]["id"]; ST.write_text(json.dumps(s, indent=2)); print("up", key); return s["assets"][key]


ids = {n: up(n, "img") for n in OV}; pop = up("pop", "wav")
overlay = [{"id": f"o_{n}", "track": 0 if n == "logo_box" else 1 + (i % 2), "asset_id": ids[n], "full": False,
            "start": st, "end": en, "x": round(x, 4), "y": y, "w": round(w, 4), "opacity": 1.0}
           for i, (n, (st, en, x, y, w)) in enumerate(OV.items())]
audio = [{"id": f"a_pop_{n}", "asset_id": pop, "start": round(OV[n][0], 3), "trim_in": 0.0, "trim_out": 0.4,
          "volume": 0.35, "fade_in": 0.0, "fade_out": 0.0} for n in POPS]
tl = {"version": 2,
      "video": [{"id": f"v_clip1_{i}", "clip_id": s["clips"][CLIP], "trim_in": a, "trim_out": b, "volume": 1.0, "muted": False,
                 "transition": {"type": "cut", "duration": 0.1}} for i, (a, b) in enumerate(CUTS)],
      "text": [], "audio": audio, "overlay": overlay,
      "captions": {"enabled": False, "asset_id": None, "style": "clean", "font": "poppins"}}
r = c.put(f"{BASE}/timeline", json={"timeline": tl}); r.raise_for_status()
d = r.json()["data"]; print("duration", d["duration_seconds"], "overlays", len(d["timeline"]["overlay"]), "audio", len(d["timeline"]["audio"]))
