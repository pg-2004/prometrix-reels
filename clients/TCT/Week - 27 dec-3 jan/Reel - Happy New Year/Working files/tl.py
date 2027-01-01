"""CAST timeline for TCT "Happy New Year 2027" (project in state.json).
Picture out/cast/pic.mp4 (build.py pic); on top as CAST items: the TCT logo, the Hinglish + English subtitles, the end lines,
the "Animated characters · Made with AI" label, the voice track and the music bed.
  python tl.py upload          -> uploads pic.mp4, voice.wav, bed.wav (each once; --force re-uploads)
  python tl.py save            -> writes the clean timeline (watermark: tools/add_watermark.py <project_id>, no --render)
Export: CAST_BACKEND=... venv python cast_export.py <project_id> <out.mp4>"""
import json, subprocess, sys
from pathlib import Path
import httpx
from cast_paths import FFMPEG

HERE = Path(__file__).parent; ST = HERE / "state.json"; OUT = HERE / "out"; CAST = OUT / "cast"
s = json.loads(ST.read_text()); BASE = f"http://localhost:3001/api/reel-lab/projects/{s['project_id']}"
def save_state(): ST.write_text(json.dumps(s, indent=2))
INK, TEAL, GREY = "#1A1A18", "#17857E", "#8A867C"
HALO = dict(stroke=0.006, stroke_color="#F2EFE7")   # paper-coloured outline: confetti falls through the subtitle band
END = 10.0

SUBS = [  # (start, end, Hinglish, English)   Blinky's "Happy New Year!" has no subtitle: the title on screen says it
    (3.40, 6.20, "Naye saal mein muskuraate rahiye!", "Keep smiling in the new year!"),
    (6.35, 8.25, "Aur saaf dekhte rahiye!", "And keep seeing clearly!"),
]


def text(i, txt, a, b, y, em, **kw):
    d = {"id": f"t_{i}", "text": txt, "start": round(a, 3), "end": round(b, 3), "x": 0.5, "y": y, "w": 0.92, "em": em, "font": "times",
         "align": "bottom", "text_align": "center", "color": INK, "italic": False, "shadow": False, "stroke": 0.0,
         "stroke_color": "#000000", "background": False, "bg_color": "#000000", "bg_opacity": 0.0, "track": 0}
    d.update(kw); return d


def build():
    video = [{"id": "v_pic", "clip_id": s["clips_up"]["pic"], "trim_in": 0.0, "trim_out": END, "volume": 1.0, "muted": True,
              "transition": {"type": "cut", "duration": 0}}]
    txt = []
    for n, (a, b, hi, en) in enumerate(SUBS):
        txt.append(text(f"s{n}", hi, a, b, 0.912, 0.05, **HALO))
        txt.append(text(f"e{n}", en, a, b, 0.952, 0.036, color=TEAL, italic=True, track=1, **HALO))
    txt.append(text("end_name", "The Caring Touch", 8.35, END, 0.912, 0.075, **HALO))
    txt.append(text("end_sub", "Dental & Eye Care · New Rajinder Nagar, New Delhi", 8.35, END, 0.952, 0.034, color=TEAL, italic=True, track=1, **HALO))
    txt.append(text("ai", "Animated characters · Made with AI", 0.0, END, 0.022, 0.026, color=GREY, italic=True, track=2,
                    align="top", text_align="right"))
    overlay = [{"id": "o_logo", "asset_id": s["assets"]["logo"], "start": 0.0, "end": END, "full": False,
                "x": 0.136, "y": 0.065, "w": 0.2, "opacity": 1.0, "track": 3}]
    aud = [{"id": "a_voice", "asset_id": s["audio"]["voice"], "start": 0.0, "trim_in": 0.0, "trim_out": s["audio_dur"]["voice"],
            "volume": 1.0, "fade_in": 0.0, "fade_out": 0.0},
           {"id": "a_bed", "asset_id": s["audio"]["bed"], "start": 0.0, "trim_in": 0.0, "trim_out": s["audio_dur"]["bed"],
            "volume": 1.0, "fade_in": 0.0, "fade_out": 0.0}]
    return {"version": 2, "video": video, "text": txt, "audio": aud, "overlay": overlay, "captions": {"enabled": False}}


def dur(p):
    out = subprocess.run([FFMPEG, "-i", str(p)], capture_output=True, text=True).stderr
    h, m, sec = out.split("Duration: ")[1].split(",")[0].split(":"); return round(int(h) * 3600 + int(m) * 60 + float(sec), 3)


def up_audio(h, path, key):
    a = h.post(f"{BASE}/assets/audio", files={"file": (path.name, path.read_bytes(), "audio/wav")}, timeout=300).json()["data"]
    s.setdefault("audio", {})[key] = a["id"]; s.setdefault("audio_dur", {})[key] = dur(path); save_state(); print(key, a["id"], s["audio_dur"][key])


if __name__ == "__main__":
    c = sys.argv[1]; force = "--force" in sys.argv
    with httpx.Client(timeout=300) as h:
        if c == "upload":
            if force or "pic" not in s.get("clips_up", {}):
                p = CAST / "pic.mp4"
                d = h.post(f"{BASE}/clips/upload", files={"file": (p.name, p.read_bytes(), "video/mp4")}, timeout=900).json()["data"]
                s.setdefault("clips_up", {})["pic"] = d["id"]; save_state(); print("clip", d["id"], d.get("duration_seconds"))
            for k in ("voice", "bed"):
                if force or k not in s.get("audio", {}): up_audio(h, CAST / f"{k}.wav", k)
        elif c == "save":
            t = build(); (OUT / "timeline.json").write_text(json.dumps(t, indent=1, ensure_ascii=False), encoding="utf-8")
            r = h.put(f"{BASE}/timeline", json={"timeline": t})
            print(r.status_code, r.json()["data"].get("duration_seconds") if r.status_code == 200 else r.text[:400])
