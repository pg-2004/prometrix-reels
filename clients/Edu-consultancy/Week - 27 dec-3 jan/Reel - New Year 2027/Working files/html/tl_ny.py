"""CAST timeline for the Edu "New Year 2027" greeting (10 s): stage clip (silent) + Kanika l1/l2 + numpy music and fireworks fx,
logo, countdown tiles, HAPPY NEW YEAR 2027, "Naya saal, sahi raasta.", end overlay (with the number button). Keeps the watermark overlay if added.
  CAST python tl_ny.py <clip name in out/>        then tools/add_watermark.py <project_id>"""
import json, sys
from pathlib import Path
import httpx
from PIL import Image

HERE = Path(__file__).parent; ST = HERE / "state.json"; G = HERE.parent / "gfx"; SND = HERE / "out" / "snd"; VOD = HERE / "out" / "vo"
s = json.loads(ST.read_text()); BASE = f"http://localhost:3001/api/reel-lab/projects/{s['project_id']}"
c = httpx.Client(timeout=600)
name = sys.argv[1]; LEN = 10.0
T = dict(lamp=[0.5, 1.1, 1.7], zero=2.3, end0=8.2)      # stage.js T
TAKES = {"l1": 2, "l2": 1}                              # transcribed word for word; l1 take 2 is less rushed, l2 take 1 fits 10 s
VO_AT = {"l1": T["zero"] + 0.15, "l2": 4.9}             # "Happy New Year!" on zero; the wish as the camera settles on the college


def wpx(n): return Image.open(G / f"{n}.png").width / 2 / 1080


OV = {"logo_box": (0.0, T["end0"], 0.125, 0.082, 0.17, 0),
      "count3": (T["lamp"][0], T["lamp"][1], 0.5, 0.52, wpx("count3"), 1),
      "count2": (T["lamp"][1], T["lamp"][2], 0.5, 0.52, wpx("count2"), 1),
      "count1": (T["lamp"][2], T["zero"], 0.5, 0.52, wpx("count1"), 1),
      "hny": (2.9, VO_AT["l2"], 0.5, 0.88, wpx("hny"), 1),
      "line": (VO_AT["l2"], T["end0"], 0.5, 0.885, wpx("line"), 1),
      "end_overlay": (T["end0"] + 0.1, LEN, 0.5, 0.5, 1.0, 2)}


def up(path, k, kind):
    if k in s["assets"]: return s["assets"][k]
    mime = {"img": "image/png", "wav": "audio/wav", "mp3": "audio/mpeg"}[kind]
    r = c.post(f"{BASE}/assets" if kind == "img" else f"{BASE}/assets/audio", files={"file": (path.name, path.read_bytes(), mime)}); r.raise_for_status()
    s["assets"][k] = r.json()["data"]["id"]; ST.write_text(json.dumps(s, indent=2)); print("up", k); return s["assets"][k]


if name not in s["clips"]:
    p = HERE / "out" / f"{name}.mp4"
    r = c.post(f"{BASE}/clips/upload", files={"file": (p.name, p.read_bytes(), "video/mp4")}); r.raise_for_status()
    s["clips"][name] = r.json()["data"]["id"]; ST.write_text(json.dumps(s, indent=2)); print("clip", name)
ids = {n: up(G / f"{n}.png", n, "img") for n in OV}
snd = {k: up(SND / f, k, "wav") for k, f in (("snd_music", "music_ny.wav"), ("snd_fx", "fx_ny.wav"))}
vo = {k: up(VOD / f"kanika_in_{k}_{n}.mp3", f"vo_kanika_in_{k}_{n}", "mp3") for k, n in TAKES.items()}
assets = {x["id"]: x for x in c.get(f"{BASE}/studio").json()["data"]["assets"]}
lens = {k: float(assets[vo[k]]["duration_seconds"]) for k in vo}

overlay = [{"id": f"o_{n}", "track": tr, "asset_id": ids[n], "full": False, "start": round(st, 3), "end": round(en, 3),
            "x": round(x, 4), "y": y, "w": round(w, 4), "opacity": 1.0} for n, (st, en, x, y, w, tr) in OV.items()]
def a(id_, asset, start, length, vol): return {"id": id_, "asset_id": asset, "start": round(start, 3), "trim_in": 0.0, "trim_out": round(length, 3), "volume": vol, "fade_in": 0.0, "fade_out": 0.0}
audio = ([a(f"a_vo_{k}", vo[k], VO_AT[k], lens[k], 1.0) for k in vo]
         + [a("a_music", snd["snd_music"], 0.0, LEN, 0.34), a("a_fx", snd["snd_fx"], 0.0, LEN, 0.42)])
old = c.get(f"{BASE}/timeline").json().get("data", {}); old = old.get("timeline", old) if isinstance(old, dict) else {}
wm = [o for o in (old.get("overlay") or []) if o.get("id") == "o_prometrix_wm"]
for o in wm: o["track"] = 3
tl = {"version": 2,
      "video": [{"id": "v_stage", "clip_id": s["clips"][name], "trim_in": 0.0, "trim_out": LEN, "volume": 0.0, "muted": True,
                 "transition": {"type": "cut", "duration": 0.1}}],
      "text": [], "audio": audio, "overlay": overlay + wm, "captions": {"enabled": False, "asset_id": None, "style": "clean", "font": "poppins"}}
r = c.put(f"{BASE}/timeline", json={"timeline": tl}); r.raise_for_status()
d = r.json()["data"]
print("duration", d["duration_seconds"], "audio", len(d["timeline"]["audio"]), "overlays", len(d["timeline"]["overlay"]), "watermark kept", bool(wm))
for k in vo: print(f"  {k}: {VO_AT[k]:.3f} - {VO_AT[k] + lens[k]:.3f}")
