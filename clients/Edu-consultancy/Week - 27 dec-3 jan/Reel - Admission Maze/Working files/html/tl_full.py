"""Full 38 s timeline of the 3D HTML "Admission Maze": stage clip (silent) + Kanika l1-l7 + numpy music/effects + cards + end overlay.
Voice placement comes from each take's ElevenLabs word timing (vo.json; l1/l2 from the teammate's ../vo.json), so the beats in
stage.js (T) land on words: red lamps on "lose" / "Stop" / "everyone", the guide line on "guide".
  CAST python tl_full.py <clip name in out/>       then tools/add_watermark.py is kept (the overlay o_prometrix_wm survives)."""
import json, sys
from pathlib import Path
import httpx
from PIL import Image

HERE = Path(__file__).parent; ST = HERE / "state.json"; G = HERE.parent / "gfx"; SND = HERE / "out" / "snd"; VOD = HERE / "out" / "vo"
s = json.loads(ST.read_text()); BASE = f"http://localhost:3001/api/reel-lab/projects/{s['project_id']}"
c = httpx.Client(timeout=600)
name = sys.argv[1]; LEN = 38.0

# stage.js T (beats on the 0.6 s music grid)
T = dict(go1=4.042, bump1=7.042, go2=8.842, bump2=11.842, go3=13.642, bump3=16.642, go4=17.842, stop4=19.042,
         guide0=21.442, guide1=23.242, go5=23.242, arrive=28.642, end0=34.0)
TAKES = {"l1": 1, "l2": 1, "l3": 1, "l4": 2, "l5": 1, "l6": 1, "l7": 1}   # all transcribed word for word; picked for even pace
vo_log = {**json.loads((HERE.parent / "vo.json").read_text(encoding="utf-8")), **json.loads((HERE / "vo.json").read_text(encoding="utf-8"))}


def word_at(k, word):
    """Start time (s) of `word` inside take TAKES[k], from the ElevenLabs character alignment."""
    e = next(x for x in vo_log[f"kanika_in_{k}"] if x["n"] == TAKES[k]); al = e["alignment"]
    txt = "".join(al["characters"]); i = txt.lower().index(word.lower())
    return al["character_start_times_seconds"][i]


VO_AT = {"l1": 0.4, "l2": T["bump1"] - word_at("l2", "lose"),
         "l3": T["bump2"] - word_at("l3", "Stop"), "l4": T["bump3"] - word_at("l4", "everyone"),
         "l5": T["guide0"] - word_at("l5", "guide"), "l6": 22.9, "l7": 29.3}
CY, CY1, CY2 = 0.885, 0.862, 0.924            # bottom band: one card, or two stacked


def wpx(n): return Image.open(G / f"{n}.png").width / 2 / 1080


cue = lambda k, w: round(VO_AT[k] + word_at(k, w), 3)
OV = {"logo_box": (0.0, T["end0"], 0.125, 0.082, 0.17, 0),
      "hook": (0.3, T["go1"] + 0.5, 0.5, CY, wpx("hook"), 1),
      "x1": (T["bump1"], T["go2"] + 0.4, 0.5, CY, wpx("x1"), 1),
      "x2": (T["bump2"], T["go3"] + 0.3, 0.5, CY, wpx("x2"), 1),
      "x3": (T["bump3"], VO_AT["l5"], 0.5, CY, wpx("x3"), 1),
      "turn": (VO_AT["l5"], 22.8, 0.5, CY, wpx("turn"), 1),
      "ok1": (cue("l6", "All UG"), 28.9, 0.5, CY1, wpx("ok1"), 1),
      "ok2": (cue("l6", "across"), 28.9, 0.5, CY2, wpx("ok2"), 2),
      "free": (VO_AT["l7"], T["end0"], 0.5, CY1, wpx("free"), 1),
      "cta": (cue("l7", "Talk"), T["end0"], 0.5, CY2, wpx("cta"), 2),
      "end_overlay": (T["end0"] + 0.2, LEN, 0.5, 0.5, 1.0, 3)}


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
snd = {k: up(SND / f, k, "wav") for k, f in (("snd_pop", "pop.wav"), ("snd_music38", "music_38.wav"), ("snd_tok", "tok.wav"),
                                              ("snd_deadend", "deadend.wav"), ("snd_chime", "chime.wav"), ("snd_swell", "swell.wav"))}
vo = {k: up(SND / f"vo_{k}.mp3", f"vo_kanika_in_{k}_1", "mp3") if k in ("l1", "l2") else up(VOD / f"kanika_in_{k}_{n}.mp3", f"vo_kanika_in_{k}_{n}", "mp3")
      for k, n in TAKES.items()}
assets = {x["id"]: x for x in c.get(f"{BASE}/studio").json()["data"]["assets"]}
lens = {k: float(assets[vo[k]]["duration_seconds"]) for k in vo}

overlay = [{"id": f"o_{n}", "track": tr, "asset_id": ids[n], "full": False, "start": round(st, 3), "end": round(en, 3),
            "x": round(x, 4), "y": y, "w": round(w, 4), "opacity": 1.0} for n, (st, en, x, y, w, tr) in OV.items()]
def a(id_, asset, start, length, vol, fo=0.0): return {"id": id_, "asset_id": asset, "start": round(start, 3), "trim_in": 0.0, "trim_out": round(length, 3), "volume": vol, "fade_in": 0.0, "fade_out": fo}
audio = ([a(f"a_vo_{k}", vo[k], VO_AT[k], lens[k], 1.0) for k in vo]
         + [a("a_music", snd["snd_music38"], 0.0, LEN, 0.3, 1.5)]
         + [a(f"a_pop_{n}", snd["snd_pop"], OV[n][0] + (0.05 if n.startswith("x") else 0), 0.4, 0.3) for n in ("hook", "x1", "x2", "x3", "ok1", "ok2", "cta")]
         + [a(f"a_tok{i}", snd["snd_tok"], T[g], 0.42, 0.45) for i, g in enumerate(("go1", "go2", "go3", "go4", "go5"))]
         + [a(f"a_dead{i + 1}", snd["snd_deadend"], T[b], 0.6, 0.7) for i, b in enumerate(("bump1", "bump2", "bump3"))]
         + [a("a_chime", snd["snd_chime"], T["guide0"], 1.6, 0.5), a("a_swell", snd["snd_swell"], T["arrive"] - 0.3, 3.0, 0.45)])
old = c.get(f"{BASE}/timeline").json().get("data", {}); old = old.get("timeline", old) if isinstance(old, dict) else {}
wm = [o for o in (old.get("overlay") or []) if o.get("id") == "o_prometrix_wm"]
for o in wm: o["track"] = 4
tl = {"version": 2,
      "video": [{"id": "v_stage", "clip_id": s["clips"][name], "trim_in": 0.0, "trim_out": LEN, "volume": 0.0, "muted": True,
                 "transition": {"type": "cut", "duration": 0.1}}],
      "text": [], "audio": audio, "overlay": overlay + wm, "captions": {"enabled": False, "asset_id": None, "style": "clean", "font": "poppins"}}
r = c.put(f"{BASE}/timeline", json={"timeline": tl}); r.raise_for_status()
d = r.json()["data"]
print("duration", d["duration_seconds"], "audio", len(d["timeline"]["audio"]), "overlays", len(d["timeline"]["overlay"]), "watermark kept", bool(wm))
for k in vo: print(f"  {k}: {VO_AT[k]:.3f} - {VO_AT[k] + lens[k]:.3f}")
print("  cues:", {n: OV[n][0] for n in ("ok1", "ok2", "cta")})
