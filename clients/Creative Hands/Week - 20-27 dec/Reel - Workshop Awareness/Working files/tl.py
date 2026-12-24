"""Timeline for the Creative Hands workshop awareness reel (project in state.json). Uploads what is missing, then replaces the project timeline.
  python tl.py"""
import json, math, struct, wave
from pathlib import Path
import httpx
HERE = Path(__file__).parent; ST = HERE / "state.json"; G = HERE / "graphics"; VO = HERE / "out" / "vo"
s = json.loads(ST.read_text()); BASE = f"http://localhost:3001/api/reel-lab/projects/{s['project_id']}"
c = httpx.Client(timeout=180)


def up(path, key, kind):
    if key in s["assets"]: return s["assets"][key]
    mime = {"img": "image/png", "wav": "audio/wav", "mp3": "audio/mpeg"}[kind]
    r = c.post(f"{BASE}/assets" if kind == "img" else f"{BASE}/assets/audio", files={"file": (path.name, path.read_bytes(), mime)}); r.raise_for_status()
    s["assets"][key] = r.json()["data"]["id"]; ST.write_text(json.dumps(s, indent=2)); print("up", key); return s["assets"][key]


def make_chime(p):                                   # soft 1.4 s bell, our own synth (no licensing)
    sr = 44100; n = int(sr * 1.4); fr = [880, 1318.5, 1760]
    with wave.open(str(p), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes(b"".join(struct.pack("<h", int(9000 * math.exp(-3.2 * t / 1.4) * sum(math.sin(2 * math.pi * f * t / sr) / (i + 1) for i, f in enumerate(fr)) / 1.8)) for t in range(n)))


if not (G / "chime.wav").exists(): make_chime(G / "chime.wav")

TAKES = {"l1": 1, "l2": 2, "l3": 1, "l4": 2, "l5": 1}      # all transcribed word for word (qc/vo_transcripts.txt)
VO_AT = {"l1": 0.4, "l2": 8.4, "l3": 16.3, "l4": 22.0, "l5": 29.8}
HOLD = 5.0; CLIP = 8.0
END_AT = round(3 * CLIP + HOLD - 0.5, 3); END_LEN = 9.5     # end card crossfades in over the last 0.5 s of the hold

vo = {k: up(VO / f"kanika_{k}_{n}.mp3", f"vo_kanika_{k}_{n}", "mp3") for k, n in TAKES.items()}
assets = c.get(f"{BASE}/studio").json()["data"]["assets"]
lens = {k: float(next(a for a in assets if a["id"] == vo[k])["duration_seconds"]) for k in vo}
ids = {"logo_box": up(G / "logo_box.png", "logo_box", "img"), "dates_band": up(G / "dates_band.png", "dates_band", "img"),
       "end_card": up(G / "end_card.png", "end_card", "img"), "g3_last": up(HERE / "stills" / "g3_last.png", "g3_last", "img")}
chime = up(G / "chime.wav", "snd_chime", "wav")

tr = {"type": "cut", "duration": 0.1}
video = [{"id": f"v_{k}", "clip_id": s["clips"][k], "trim_in": 0.0, "trim_out": CLIP, "volume": 1.0, "muted": False, "transition": tr} for k in ("g1", "g2", "g3")]
video.append({"id": "v_hold", "asset_id": ids["g3_last"], "trim_in": 0, "trim_out": HOLD, "transition": tr})
video.append({"id": "v_endcard", "asset_id": ids["end_card"], "trim_in": 0, "trim_out": END_LEN, "transition": {"type": "crossfade", "duration": 0.5}})

overlay = [{"id": "o_logo", "track": 0, "asset_id": ids["logo_box"], "full": False, "start": 0.0, "end": END_AT, "x": 0.16, "y": 0.10, "w": 0.257, "opacity": 1.0},
           {"id": "o_dates", "track": 1, "asset_id": ids["dates_band"], "full": False, "start": VO_AT["l4"], "end": END_AT, "x": 0.5, "y": 0.5, "w": 1.0, "opacity": 1.0}]


def a(id_, asset, st, length, vol): return {"id": id_, "asset_id": asset, "start": round(st, 3), "trim_in": 0.0, "trim_out": round(length, 3), "volume": vol, "fade_in": 0.0, "fade_out": 0.0}
audio = [a(f"a_vo_{k}", vo[k], VO_AT[k], lens[k], 1.0) for k in vo] + [a("a_chime", chime, END_AT + 0.2, 1.4, 0.5)]

tl = {"version": 2, "video": video, "text": [], "audio": audio, "overlay": overlay, "captions": {"enabled": False, "asset_id": None, "style": "clean", "font": "poppins"}}
r = c.put(f"{BASE}/timeline", json={"timeline": tl}); r.raise_for_status(); d = r.json()["data"]
print("duration", d["duration_seconds"], "video", len(d["timeline"]["video"]), "audio", len(d["timeline"]["audio"]), "overlay", len(d["timeline"]["overlay"]))
print("VO", {k: (VO_AT[k], round(VO_AT[k] + lens[k], 2)) for k in vo}, "END_AT", END_AT)
