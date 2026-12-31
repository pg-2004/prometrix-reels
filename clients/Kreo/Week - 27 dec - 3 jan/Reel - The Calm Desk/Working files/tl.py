"""Timeline for "The Calm Desk" opening sample (about 18 s): c1 waiting room -> c2 receptionist dictates (Kanika STS over Omni's line)
-> real KreoPMS registration insert while she keeps talking -> back to c2 as she turns to the patient.
  python tl.py    (uploads anything not yet in state.json, then replaces the project timeline)"""
import json
from pathlib import Path
import httpx

HERE = Path(__file__).parent; ST = HERE / "state.json"; OUT = HERE / "out"
s = json.loads(ST.read_text()); BASE = f"http://localhost:3001/api/reel-lab/projects/{s['project_id']}"
c = httpx.Client(timeout=900)

C2_IN = 0.30                 # c2 starts here (her glance); reel time = c2 time + C2_SHIFT
T_C2 = 5.0; C2_SHIFT = T_C2 - C2_IN
T_INS = 8.4                  # cut to the real screen while she is still talking (c2 3.7 s, between "male." and "Fever")
T_BACK = 16.5                # back to her: she turns to the patient and nods (c2 8.35-9.95)
END = T_BACK + 1.6
PAD = 0.35


def up(path, key, kind):
    box = {"clip": "clips_up", "audio": "audio"}[kind]
    if key in s.get(box, {}): return s[box][key]
    url, mime = {"clip": ("clips/upload", "video/mp4"), "audio": ("assets/audio", "audio/wav" if path.suffix == ".wav" else "audio/mpeg")}[kind]
    d = c.post(f"{BASE}/{url}", files={"file": (path.name, path.read_bytes(), mime)}).json()["data"]
    s.setdefault(box, {})[key] = d["id"]; ST.write_text(json.dumps(s, indent=2)); print("up", key, d["id"]); return d["id"]


def text(i, txt, a, b, y=0.90, em=0.085, **kw):
    d = {"id": f"t_{i}", "text": txt, "start": a, "end": b, "x": 0.5, "y": y, "w": 0.9, "em": em, "font": "times", "align": "center", "text_align": "center",
         "color": "#FFFFFF", "italic": False, "shadow": True, "stroke": 0.003, "stroke_color": "#0A0F1A", "background": False, "bg_color": "#000000",
         "bg_opacity": 0.0, "track": 1}
    d.update(kw); return d


def a(id_, asset, start, tin, tout, vol, fi=0.05, fo=0.1):
    return {"id": id_, "asset_id": asset, "start": round(start, 3), "trim_in": tin, "trim_out": tout, "volume": vol, "fade_in": fi, "fade_out": fo}


ins = up(OUT / "ins_reg.mp4", "ins_reg", "clip")
vo = up(OUT / "vo" / "r1_1.mp3", "vo_r1_1", "audio")
room = up(OUT / "room_c1.wav", "room_c1", "audio")
pad = up(OUT / "pad_open.wav", "pad_open", "audio")

def v(id_, clip, tin, tout): return {"id": id_, "clip_id": clip, "trim_in": tin, "trim_out": tout, "volume": 0.0, "muted": True, "transition": {"type": "cut", "duration": 0}}
video = [v("v_c1", s["clips"]["c1"], 0.0, T_C2),
         v("v_c2a", s["clips"]["c2"], C2_IN, C2_IN + (T_INS - T_C2)),
         v("v_ins", ins, 0.0, T_BACK - T_INS),
         v("v_c2b", s["clips"]["c2"], 8.35, 8.35 + (END - T_BACK))]
audio = [a("a_vo", vo, T_C2, C2_IN, 9.0, 1.0, 0.02, 0.1),                     # her line, kept in sync with c2's lips
         a("a_room1", room, 0.0, 0.0, T_C2, 0.8, 0.3, 0.3),                    # waiting-room murmur from c1
         a("a_room2", room, T_C2, 1.0, 1.0 + (T_INS - T_C2), 0.3, 0.3, 0.4),
         a("a_room3", room, T_BACK, 2.0, 2.0 + (END - T_BACK), 0.3, 0.3, 0.3),
         a("a_pad", pad, 0.0, 0.0, END, PAD, 0.0, 0.4)]
txt = [text("hook1", "11 AM. Monday.", 0.4, 2.5), text("hook2", "Rush hour.", 2.7, T_C2),
       text("s1", "Rohan Khanna, 41, male.", 0.88 + C2_SHIFT, 3.5 + C2_SHIFT, em=0.07),
       text("s2", "Fever and cough, three days.", 3.94 + C2_SHIFT, 5.6 + C2_SHIFT, em=0.07),
       text("s3", "Book him today, 12:15,", 6.13 + C2_SHIFT, 7.55 + C2_SHIFT, em=0.07),
       text("s4", "with Dr. Neha.", 7.55 + C2_SHIFT, 8.6 + C2_SHIFT, em=0.07)]
tl = {"version": 2, "video": video, "text": txt, "audio": audio, "overlay": [], "captions": {"enabled": False, "asset_id": None, "style": "clean", "font": "poppins"}}
r = c.put(f"{BASE}/timeline", json={"timeline": tl}); r.raise_for_status()
print("duration", r.json()["data"]["duration_seconds"], "frames", round(END * 24))
