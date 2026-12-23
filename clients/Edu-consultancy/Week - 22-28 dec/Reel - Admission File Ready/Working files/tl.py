"""Opening timeline for "Is your admission file ready?": Clip 1 (clip1b, printed marksheets) + voice lines 1-2 + logo, hook card, document chip 1, pop.
  python tl.py <nivaan|kanika>    (uploads anything not yet in state.json["assets"], then replaces the project timeline)"""
import json, sys
from pathlib import Path
import httpx
from PIL import Image

HERE = Path(__file__).parent; ST = HERE / "state.json"; G = HERE / "graphics" / "gfx"; VO = HERE / "out" / "vo"
s = json.loads(ST.read_text()); BASE = f"http://localhost:3001/api/reel-lab/projects/{s['project_id']}"
c = httpx.Client(timeout=120)
VOICE = sys.argv[1]
TAKES = {"nivaan": {"l1": 1, "l2": 1}, "kanika": {"l1": 1, "l2": 1}}[VOICE]   # picked: calmer takes, all word for word
CLIP_LEN = 10.0          # 240 frames of 24 fps picture
VO_AT = {"l1": 0.35,     # "...Is your file ready?" lands as the folder opens (2.5-3.5 s)
         "l2": 4.0}      # "First, your tenth and twelfth marksheets..." as sheet 1 comes in (4.2 s)
T_D1 = 4.0
CARD_Y = 0.225           # top band: plain desk above the folder (folder top at y 0.31; hands fill the bottom half)


def wpx(name): return Image.open(G / f"{name}.png").width / 2 / 1080


OV = {"logo_box": (0.0, CLIP_LEN, 0.105, 0.085, 0.12),      # top-left: the plant sits top-right
      "hook": (0.0, T_D1, 0.5, CARD_Y, wpx("hook")),
      "d1": (T_D1, CLIP_LEN, 0.5, CARD_Y, wpx("d1")),
      # crisp printed marksheet over the settled top sheet (sheet still from 9.0 s; same pixels as last1_class12.png)
      "ov_class12": (9.0, CLIP_LEN, 0.4972, 0.5060, 0.4167)}


def up(path, key, kind):
    if key in s["assets"]: return s["assets"][key]
    mime = {"img": "image/png", "wav": "audio/wav", "mp3": "audio/mpeg"}[kind]
    r = c.post(f"{BASE}/assets" if kind == "img" else f"{BASE}/assets/audio", files={"file": (path.name, path.read_bytes(), mime)}); r.raise_for_status()
    s["assets"][key] = r.json()["data"]["id"]; ST.write_text(json.dumps(s, indent=2)); print("up", key); return s["assets"][key]


ids = {n: up(G / f"{n}.png", n, "img") for n in OV}
pop = up(G / "pop.wav", "snd_pop", "wav")
vo = {k: up(VO / f"{VOICE}_{k}_{n}.mp3", f"vo_{VOICE}_{k}_{n}", "mp3") for k, n in TAKES.items()}
lens = {}
for k in vo:
    a = next(x for x in c.get(f"{BASE}/studio").json()["data"]["assets"] if x["id"] == vo[k]); lens[k] = float(a["duration_seconds"])

overlay = [{"id": f"o_{n}", "track": 0 if n == "logo_box" else (3 if n.startswith("ov_") else 1 + (i % 2)), "asset_id": ids[n], "full": False,
            "start": st, "end": en, "x": round(x, 4), "y": y, "w": round(w, 4), "opacity": 1.0} for i, (n, (st, en, x, y, w)) in enumerate(OV.items())]
def a(id_, asset, start, length, vol): return {"id": id_, "asset_id": asset, "start": round(start, 3), "trim_in": 0.0, "trim_out": round(length, 3), "volume": vol, "fade_in": 0.0, "fade_out": 0.0}
audio = [a(f"a_vo_{k}", vo[k], VO_AT[k], lens[k], 1.0) for k in vo] + [a("a_pop_d1", pop, T_D1, 0.4, 0.35)]
tl = {"version": 2,
      "video": [{"id": "v_clip1", "clip_id": s["clips"]["clip1b"], "trim_in": 0.0, "trim_out": CLIP_LEN, "volume": 1.0, "muted": False,
                 "transition": {"type": "cut", "duration": 0.1}}],
      "text": [], "audio": audio, "overlay": overlay, "captions": {"enabled": False, "asset_id": None, "style": "clean", "font": "poppins"}}
r = c.put(f"{BASE}/timeline", json={"timeline": tl}); r.raise_for_status()
d = r.json()["data"]
print(VOICE, "duration", d["duration_seconds"], "audio", len(d["timeline"]["audio"]), {k: round(VO_AT[k] + lens[k], 2) for k in vo})
