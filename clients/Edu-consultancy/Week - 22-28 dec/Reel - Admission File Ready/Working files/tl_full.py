"""Full timeline for "Is your admission file ready?".
  python tl_full.py [kanika|kanika_in]   (kanika_in = Kanika with Indian pronunciation, the v2 default)      (uploads anything not yet in state.json["assets"], then replaces the project timeline)

Picture: clip1b (opening) -> c2..c8, each chained still to still, so every cut is on an identical frame.
Holds: still images where a voice line runs longer than its clip (after c3, after c5, after c8).
Crisp prop overlays (ov_s*) sit on the stack only while no hand or moving sheet is over it.
Cards: one per voice line, top band, with a pop; logo top-left until the end card."""
import json, sys
from pathlib import Path
import httpx
from PIL import Image

HERE = Path(__file__).parent; ST = HERE / "state.json"; G = HERE / "graphics" / "gfx"; VO = HERE / "out" / "vo"; STILLS = HERE / "stills"
s = json.loads(ST.read_text()); BASE = f"http://localhost:3001/api/reel-lab/projects/{s['project_id']}"
c = httpx.Client(timeout=120)

VOICE = sys.argv[1] if len(sys.argv) > 1 else "kanika_in"
TAKES = {"kanika": {"l1": 1, "l2": 1, "l3": 1, "l4": 2, "l5": 2, "l6": 1, "l7": 2, "l8": 2, "l9": 1, "l10": 1},   # v1; l10_2 sounded announced
         "kanika_in": {k: 1 for k in [f"l{i}" for i in range(1, 11)]}}[VOICE]                                    # v2: all 10 word for word
CARD_Y = 0.225
SETTLE = 3.65      # c2-c5: the hand has left and the stack is still (motion < 0.3) from 3.62 s
HAND_IN = 0.5      # raw clip time the incoming sheet / hand first reaches the stack area
CARD_LEN = 3.0


def wpx(name): return Image.open(G / f"{name}.png").width / 2 / 1080


def up(path, key, kind):
    if key in s["assets"]: return s["assets"][key]
    mime = {"img": "image/png", "wav": "audio/wav", "mp3": "audio/mpeg"}[kind]
    r = c.post(f"{BASE}/assets" if kind == "img" else f"{BASE}/assets/audio", files={"file": (path.name, path.read_bytes(), mime)}); r.raise_for_status()
    s["assets"][key] = r.json()["data"]["id"]; ST.write_text(json.dumps(s, indent=2)); print("up", key); return s["assets"][key]


# ---- picture: (key, kind, trim_in, trim_out, volume) ; kind clip|still
SEQ = [("clip1b", "clip", 0.0, 10.0, 1.0),
       ("c2", "clip", 0.0, 4.0, 1.0),
       ("c3", "clip", 0.25, 4.0, 1.0), ("s2", "still", 0, 0.6, 0),
       ("c4", "clip", 0.25, 4.0, 1.0),
       ("c5", "clip", 0.25, 4.0, 1.0), ("s4", "still", 0, 0.75, 0),
       ("c6", "clip", 0.25, 5.0, 1.0),
       ("c7", "clip", 0.25, 4.0, 0.5),          # camera click at 2.3 s peaks -4.8 dB
       ("c8", "clip", 0.25, 7.0, 1.0), ("c8_end", "still", 0, 1.0, 0)]   # hold >= 2x crossfade (CAST caps a transition at half a neighbour)
start = {}; t = 0.0
for key, kind, ti, to, _ in SEQ:
    start[key] = t; t = round(t + to - ti, 3)
CARD_AT = round(t - 0.5, 3)                     # end card crossfades in over the last 0.5 s
def raw(key, x):                                # reel time of raw clip time x
    ti = next(i[2] for i in SEQ if i[0] == key); return round(start[key] + x - ti, 3)

# ---- voice: line -> reel start
VO_AT = {"l1": 0.35, "l2": 4.0 if VOICE == "kanika" else 3.75,     # kanika_in's l2 is 0.4 s longer: start it earlier, after l1 ends (3.35 s)
         "l3": raw("c2", 0.35 if VOICE == "kanika" else 0.45), "l4": raw("c3", 0.4), "l5": raw("c4", 0.4), "l6": raw("c5", 0.4),
         "l7": raw("c6", 0.4), "l8": raw("c7", 0.4), "l9": raw("c8", 0.35), "l10": raw("c8", 3.75)}
vo = {k: up(VO / f"{VOICE}_{k}_{n}.mp3", f"vo_{VOICE}_{k}_{n}", "mp3") for k, n in TAKES.items()}
assets = c.get(f"{BASE}/studio").json()["data"]["assets"]
lens = {k: float(next(a for a in assets if a["id"] == vo[k])["duration_seconds"]) for k in vo}
ends = {k: round(VO_AT[k] + lens[k], 2) for k in vo}

# ---- cards (each from its line to the next line); guide + CTA stay to the end card
_al = next(x for x in json.loads((HERE / "vo.json").read_text(encoding="utf-8"))[f"{VOICE}_l10"] if x["n"] == TAKES["l10"])["alignment"]
T_CTA = round(VO_AT["l10"] + _al["character_start_times_seconds"]["".join(_al["characters"]).find("We'll")] - 0.02, 3)   # CTA pops on "We'll"
CARDS = [("hook", 0.0, VO_AT["l2"]), ("d1", VO_AT["l2"], VO_AT["l3"]), ("d2", VO_AT["l3"], VO_AT["l4"]),
         ("d3", VO_AT["l4"], VO_AT["l5"]), ("d4", VO_AT["l5"], VO_AT["l6"]), ("d5", VO_AT["l6"], VO_AT["l7"]),
         ("d6", VO_AT["l7"], VO_AT["l8"]), ("tip", VO_AT["l8"], VO_AT["l9"]), ("own_list", VO_AT["l9"], VO_AT["l10"])]
OV = [("logo_box", 0.0, CARD_AT, 0.105, 0.085, 0.12)]
OV += [(n, a, b, 0.5, CARD_Y, wpx(n)) for n, a, b in CARDS]
OV += [("guide", VO_AT["l10"], CARD_AT, 0.5, 0.185, wpx("guide")), ("cta", T_CTA, CARD_AT, 0.5, 0.262, wpx("cta"))]

# ---- crisp prop overlays on the settled stack
SX, SY, SW = 0.5000, 0.5078, 0.4722
CRISP = [("ov_class12", 9.0, raw("c2", HAND_IN), 0.4972, 0.5060, 0.4167),
         ("ov_s1", raw("c2", SETTLE), raw("c3", HAND_IN), SX, SY, SW),
         ("ov_s2", raw("c3", SETTLE), raw("c4", HAND_IN), SX, SY, SW),
         ("ov_s3", raw("c4", SETTLE), raw("c5", HAND_IN), SX, SY, SW),
         ("ov_s4", raw("c5", SETTLE), raw("c6", HAND_IN), SX, SY, SW),
         ("ov_s5", start["c7"], raw("c7", 1.1), SX, SY, SW),               # phone lifted over the stack 1.1-3.4 s
         ("ov_s5", raw("c7", 3.4), raw("c8", 0.45), SX, SY, SW)]           # hands reach the folder at 0.45 s

names = {o[0] for o in OV + CRISP} | {"end_card"}
ids = {n: up(G / f"{n}.png", n, "img") for n in names}
ids["c8_end"] = up(STILLS / "c8_end_720.png", "c8_end", "img")
pop = up(G / "pop.wav", "snd_pop", "wav"); chime = up(G / "chime.wav", "snd_chime", "wav")

overlay = []
for i, (n, st, en, x, y, w) in enumerate(OV):
    overlay.append({"id": f"o_{n}", "track": 0 if n == "logo_box" else 1 + (i % 2), "asset_id": ids[n], "full": False,
                    "start": round(st, 3), "end": round(en, 3), "x": x, "y": y, "w": round(w, 4), "opacity": 1.0})
for i, (n, st, en, x, y, w) in enumerate(CRISP):
    overlay.append({"id": f"o_crisp{i}", "track": 3, "asset_id": ids[n], "full": False,
                    "start": round(st, 3), "end": round(en, 3), "x": x, "y": y, "w": w, "opacity": 1.0})


def a(id_, asset, st, length, vol): return {"id": id_, "asset_id": asset, "start": round(st, 3), "trim_in": 0.0, "trim_out": round(length, 3), "volume": vol, "fade_in": 0.0, "fade_out": 0.0}
audio = [a(f"a_vo_{k}", vo[k], VO_AT[k], lens[k], 1.0) for k in vo]
audio += [a(f"a_pop_{n}", pop, st, 0.4, 0.35) for n, st, _ in CARDS[1:]] + [a("a_pop_cta", pop, T_CTA, 0.4, 0.35)]
audio += [a("a_chime", chime, CARD_AT + 0.1, 1.4, 0.5)]

video = []
for key, kind, ti, to, vol in SEQ:
    tr = {"type": "cut", "duration": 0.1}
    if kind == "clip":
        video.append({"id": f"v_{key}", "clip_id": s["clips"][key], "trim_in": ti, "trim_out": to, "volume": vol, "muted": False, "transition": tr})
    else:
        video.append({"id": f"v_{key}", "asset_id": ids[key] if key == "c8_end" else s["assets"][key], "trim_in": 0, "trim_out": to, "transition": tr})
video.append({"id": "v_endcard", "asset_id": ids["end_card"], "trim_in": 0, "trim_out": CARD_LEN, "transition": {"type": "crossfade", "duration": 0.5}})

tl = {"version": 2, "video": video, "text": [], "audio": audio, "overlay": overlay,
      "captions": {"enabled": False, "asset_id": None, "style": "clean", "font": "poppins"}}
r = c.put(f"{BASE}/timeline", json={"timeline": tl}); r.raise_for_status()
d = r.json()["data"]
print("duration", d["duration_seconds"], "video", len(d["timeline"]["video"]), "audio", len(d["timeline"]["audio"]), "overlay", len(d["timeline"]["overlay"]))
print("starts", start, "CARD_AT", CARD_AT)
print("VO", {k: (VO_AT[k], ends[k]) for k in vo})
