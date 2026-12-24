"""Timeline for Creative Hands workshop reel v2 (process: pencil, glue, gold sheet, rub, brush, reveal).
  python tl.py [kanika|nivaan]     (uploads what is missing, replaces the project timeline)"""
import json, sys
from pathlib import Path
import httpx
HERE = Path(__file__).parent; ST = HERE / "state.json"; G = HERE / "graphics"; VO = HERE / "out" / "vo"
VOICE = sys.argv[1] if len(sys.argv) > 1 else "kanika"
s = json.loads(ST.read_text()); BASE = f"http://localhost:3001/api/reel-lab/projects/{s['project_id']}"
c = httpx.Client(timeout=180)


def up(path, key, kind):
    if key in s["assets"]: return s["assets"][key]
    mime = {"img": "image/png", "wav": "audio/wav", "mp3": "audio/mpeg"}[kind]
    r = c.post(f"{BASE}/assets" if kind == "img" else f"{BASE}/assets/audio", files={"file": (path.name, path.read_bytes(), mime)}); r.raise_for_status()
    s["assets"][key] = r.json()["data"]["id"]; ST.write_text(json.dumps(s, indent=2)); print("up", key); return s["assets"][key]


CLIPS = [("A", 5.0), ("B", 5.0), ("C", 5.0), ("D", 6.0), ("E", 6.0), ("F", 6.0)]
HOLD = 2.0
PICT = sum(l for _, l in CLIPS)                       # 33.0
END_AT = round(PICT + HOLD - 0.5, 3); END_LEN = 7.5   # end card crossfades in over the last 0.5 s of the hold
VO_AT = {"l1": 0.3, "l2": 5.3, "l3": 10.3, "l4": 15.4, "l5": 21.4, "l6": 27.3, "l7": 30.5, "l8": 35.3}
vo = {k: up(VO / f"{VOICE}_{k}_1.mp3", f"vo_{VOICE}_{k}_1", "mp3") for k in VO_AT}
assets = c.get(f"{BASE}/studio").json()["data"]["assets"]
lens = {k: float(next(a for a in assets if a["id"] == vo[k])["duration_seconds"]) for k in vo}
ids = {"logo_box": up(G / "logo_box.png", "logo_box", "img"), "dates_band": up(G / "dates_band.png", "dates_band", "img"),
       "end_card": up(G / "end_card.png", "end_card", "img"), "F_last": up(HERE / "stills" / "F_last.png", "F_last", "img")}
chime = up(G / "chime.wav", "snd_chime", "wav")

tr = {"type": "cut", "duration": 0.1}
video = [{"id": f"v_{k}", "clip_id": s["clips"][k], "trim_in": 0.0, "trim_out": l, "volume": 1.0, "muted": False, "transition": tr} for k, l in CLIPS]
video.append({"id": "v_hold", "asset_id": ids["F_last"], "trim_in": 0, "trim_out": HOLD, "transition": tr})
video.append({"id": "v_endcard", "asset_id": ids["end_card"], "trim_in": 0, "trim_out": END_LEN, "transition": {"type": "crossfade", "duration": 0.5}})
overlay = [{"id": "o_logo", "track": 0, "asset_id": ids["logo_box"], "full": False, "start": 0.0, "end": END_AT, "x": 0.16, "y": 0.10, "w": 0.257, "opacity": 1.0},
           {"id": "o_dates", "track": 1, "asset_id": ids["dates_band"], "full": False, "start": VO_AT["l7"], "end": END_AT, "x": 0.5, "y": 0.5, "w": 1.0, "opacity": 1.0}]


def a(id_, asset, st, length, vol): return {"id": id_, "asset_id": asset, "start": round(st, 3), "trim_in": 0.0, "trim_out": round(length, 3), "volume": vol, "fade_in": 0.0, "fade_out": 0.0}
audio = [a(f"a_vo_{k}", vo[k], VO_AT[k], lens[k], 1.0) for k in vo] + [a("a_chime", chime, END_AT + 0.2, 1.4, 0.5)]
tl = {"version": 2, "video": video, "text": [], "audio": audio, "overlay": overlay, "captions": {"enabled": False, "asset_id": None, "style": "clean", "font": "poppins"}}
r = c.put(f"{BASE}/timeline", json={"timeline": tl}); r.raise_for_status(); d = r.json()["data"]
print(VOICE, "duration", d["duration_seconds"], "VO", {k: (VO_AT[k], round(VO_AT[k] + lens[k], 2)) for k in vo}, "END_AT", END_AT)
