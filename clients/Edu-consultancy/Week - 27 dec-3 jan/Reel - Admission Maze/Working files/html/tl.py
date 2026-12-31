"""Opening timeline (first 10 s) for the 3D HTML version of "The Admission Maze".
The stage clip (silent) + the teammate's Kanika takes l1/l2, numpy music and effects (downloaded from project 73eb05be, read-only),
logo top-left, hook card, dead-end card 1. Timing is unchanged from the Omni sample: pawn starts 4.042 s, red lamp 7.042 s.
  python tl.py <clip name in out/>      e.g. python tl.py opening_html_v1"""
import json, sys
from pathlib import Path
import httpx
from PIL import Image

HERE = Path(__file__).parent; ST = HERE / "state.json"; G = HERE.parent / "gfx"; SND = HERE / "out" / "snd"
s = json.loads(ST.read_text()); BASE = f"http://localhost:3001/api/reel-lab/projects/{s['project_id']}"
c = httpx.Client(timeout=300)
name = sys.argv[1]; CLIP_LEN = 10.0
T_MOVE, T_RED = 4.042, 7.042                   # stage.js T.go1 / T.bump1
VO_AT = {"l1": 0.4,                            # "After twelfth, admission can feel like a maze." during the crane
         "l2": T_RED - 2.18}                   # "...you can lose that round": "lose" lands on the red lamp (as in the Omni sample)
CARD_Y = 0.885                                 # bottom band, plain board below the maze (maze ends at y 0.81)


def wpx(n): return Image.open(G / f"{n}.png").width / 2 / 1080


OV = {"logo_box": (0.0, CLIP_LEN, 0.125, 0.082, 0.17),
      "hook": (0.3, T_MOVE + 0.5, 0.5, CARD_Y, wpx("hook")),
      "x1": (T_RED, CLIP_LEN, 0.5, CARD_Y, wpx("x1"))}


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
snd = {k: up(SND / f, k, "wav") for k, f in (("snd_pop", "pop.wav"), ("snd_music10", "music_10.wav"), ("snd_tok", "tok.wav"), ("snd_deadend", "deadend.wav"))}
vo = {k: up(SND / f"vo_{k}.mp3", f"vo_kanika_in_{k}_1", "mp3") for k in ("l1", "l2")}
assets = {x["id"]: x for x in c.get(f"{BASE}/studio").json()["data"]["assets"]}
lens = {k: float(assets[vo[k]]["duration_seconds"]) for k in vo}

overlay = [{"id": f"o_{n}", "track": 0 if n == "logo_box" else 1, "asset_id": ids[n], "full": False,
            "start": st, "end": en, "x": round(x, 4), "y": y, "w": round(w, 4), "opacity": 1.0} for n, (st, en, x, y, w) in OV.items()]
def a(id_, asset, start, length, vol): return {"id": id_, "asset_id": asset, "start": round(start, 3), "trim_in": 0.0, "trim_out": round(length, 3), "volume": vol, "fade_in": 0.0, "fade_out": 0.0}
audio = ([a(f"a_vo_{k}", vo[k], VO_AT[k], lens[k], 1.0) for k in vo]
         + [a("a_music", snd["snd_music10"], 0.0, CLIP_LEN, 0.3), a("a_pop_hook", snd["snd_pop"], 0.3, 0.4, 0.35)]
         + [a("a_tok_go", snd["snd_tok"], T_MOVE, 0.42, 0.45)]
         + [a("a_dead1", snd["snd_deadend"], T_RED, 0.6, 0.7), a("a_pop_x1", snd["snd_pop"], T_RED + 0.05, 0.4, 0.3)])
old = c.get(f"{BASE}/timeline").json().get("data", {}); old = old.get("timeline", old) if isinstance(old, dict) else {}
overlay += [o for o in (old.get("overlay") or []) if o.get("id") == "o_prometrix_wm"]     # keep the watermark if added
tl = {"version": 2,
      "video": [{"id": "v_stage", "clip_id": s["clips"][name], "trim_in": 0.0, "trim_out": CLIP_LEN, "volume": 0.0, "muted": True,
                 "transition": {"type": "cut", "duration": 0.1}}],
      "text": [], "audio": audio, "overlay": overlay, "captions": {"enabled": False, "asset_id": None, "style": "clean", "font": "poppins"}}
r = c.put(f"{BASE}/timeline", json={"timeline": tl}); r.raise_for_status()
d = r.json()["data"]
print("duration", d["duration_seconds"], "audio", len(d["timeline"]["audio"]), {k: round(VO_AT[k] + lens[k], 2) for k in vo})
