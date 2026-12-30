"""Opening timeline for "The Admission Maze" (first 10 s): Clip c1 (Omni sound muted) + Kanika l1-l2 + logo, hook card,
dead-end card 1, numpy music and effects.
  python tl.py    (uploads anything not yet in state.json["assets"], then replaces the project timeline)"""
import json
from pathlib import Path
import httpx
from PIL import Image

HERE = Path(__file__).parent; ST = HERE / "state.json"; G = HERE / "gfx"; VO = HERE / "out" / "vo"; SND = HERE / "out" / "snd"
s = json.loads(ST.read_text()); BASE = f"http://localhost:3001/api/reel-lab/projects/{s['project_id']}"
c = httpx.Client(timeout=120)
VOICE = "kanika_in"; TAKES = {"l1": 1, "l2": 1}   # all 4 takes word for word; take 1 = the calmer read
CLIP_LEN = 10.0
T_MOVE, T_TURN, T_STOP, T_RED = 4.042, 5.45, 6.75, 7.042   # measured in c1: pawn starts, turns left, stops; lamp red (frame 169)
VO_AT = {"l1": 0.4,              # "After twelfth, admission can feel like a maze." while all is still
         "l2": T_RED - 2.18}     # "...you can lose that round": "lose" (2.18 s in) lands on the red lamp
CARD_Y = 0.885                   # bottom band: plain board below the maze (maze ends at y 0.75)


def wpx(name): return Image.open(G / f"{name}.png").width / 2 / 1080


OV = {"logo_box": (0.0, CLIP_LEN, 0.125, 0.082, 0.17),      # top-left; the gate is top-centre
      "patch_entr": (0.0, CLIP_LEN, 0.5625, 0.7164, 0.0333),  # hides a thin fill seam by the entrance wall (from c1 frame 0)
      "hook": (0.3, T_MOVE + 0.5, 0.5, CARD_Y, wpx("hook")),
      "x1": (T_RED, CLIP_LEN, 0.5, CARD_Y, wpx("x1"))}


def up(path, key, kind):
    if key in s["assets"]: return s["assets"][key]
    mime = {"img": "image/png", "wav": "audio/wav", "mp3": "audio/mpeg"}[kind]
    r = c.post(f"{BASE}/assets" if kind == "img" else f"{BASE}/assets/audio", files={"file": (path.name, path.read_bytes(), mime)}); r.raise_for_status()
    s["assets"][key] = r.json()["data"]["id"]; ST.write_text(json.dumps(s, indent=2)); print("up", key); return s["assets"][key]


ids = {n: up(G / f"{n}.png", n, "img") for n in OV}
snd = {k: up(p, k, "wav") for k, p in (("snd_pop", G / "pop.wav"), ("snd_music10", SND / "music_10.wav"),
                                         ("snd_tok", SND / "tok.wav"), ("snd_deadend", SND / "deadend.wav"))}
vo = {k: up(VO / f"{VOICE}_{k}_{n}.mp3", f"vo_{VOICE}_{k}_{n}", "mp3") for k, n in TAKES.items()}
assets = {x["id"]: x for x in c.get(f"{BASE}/studio").json()["data"]["assets"]}
lens = {k: float(assets[vo[k]]["duration_seconds"]) for k in vo}

overlay = [{"id": f"o_{n}", "track": 0 if n == "logo_box" else 1, "asset_id": ids[n], "full": False,
            "start": st, "end": en, "x": round(x, 4), "y": y, "w": round(w, 4), "opacity": 1.0} for n, (st, en, x, y, w) in OV.items()]
def a(id_, asset, start, length, vol): return {"id": id_, "asset_id": asset, "start": round(start, 3), "trim_in": 0.0, "trim_out": round(length, 3), "volume": vol, "fade_in": 0.0, "fade_out": 0.0}
audio = ([a(f"a_vo_{k}", vo[k], VO_AT[k], lens[k], 1.0) for k in vo]
         + [a("a_music", snd["snd_music10"], 0.0, CLIP_LEN, 0.3), a("a_pop_hook", snd["snd_pop"], 0.3, 0.4, 0.35)]
         + [a(f"a_tok{i}", snd["snd_tok"], t, 0.42, 0.45) for i, t in enumerate((T_MOVE, T_TURN, T_STOP))]
         + [a("a_dead1", snd["snd_deadend"], T_RED, 0.6, 0.7), a("a_pop_x1", snd["snd_pop"], T_RED + 0.05, 0.4, 0.3)])
tl = {"version": 2,
      "video": [{"id": "v_c1", "clip_id": s["clips"]["c1"], "trim_in": 0.0, "trim_out": CLIP_LEN, "volume": 0.0, "muted": True,
                 "transition": {"type": "cut", "duration": 0.1}}],
      "text": [], "audio": audio, "overlay": overlay, "captions": {"enabled": False, "asset_id": None, "style": "clean", "font": "poppins"}}
r = c.put(f"{BASE}/timeline", json={"timeline": tl}); r.raise_for_status()
d = r.json()["data"]
print("duration", d["duration_seconds"], "audio", len(d["timeline"]["audio"]), {k: round(VO_AT[k] + lens[k], 2) for k in vo})
