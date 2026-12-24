"""CAST timeline for the Axiona "Next Year, Pakka" reel.
  python tl.py upload-pic <mp4> pic | upload-audio <file> <key> | save full"""
import json, subprocess, sys
from pathlib import Path
import httpx
from cast_paths import FFMPEG
HERE = Path(__file__).parent; ST = HERE / "state.json"; API = "http://localhost:3001/api/reel-lab/projects"
s = json.loads(ST.read_text())
def save_state(): ST.write_text(json.dumps(s, indent=2))
def base(): return f"{API}/{s['project_id']}"
BED_VOL = 0.3
LOGO = {"x": 0.80, "y": 0.075, "w": 0.32}


def dur(p):
    out = subprocess.run([FFMPEG, "-i", str(p)], capture_output=True, text=True).stderr
    h, m, sec = out.split("Duration: ")[1].split(",")[0].split(":"); return round(int(h) * 3600 + int(m) * 60 + float(sec), 3)


def text(i, txt, a, b, y=0.885, em=0.07, **kw):
    d = {"id": f"t_{i}", "text": txt, "start": round(a, 3), "end": round(b, 3), "x": 0.5, "y": y, "w": 0.9, "em": em, "font": "times",
         "align": "center", "text_align": "center", "color": "#FFFFFF", "italic": False, "shadow": True, "stroke": 0.0,
         "stroke_color": "#0A0F1A", "background": False, "bg_color": "#000000", "bg_opacity": 0.0, "track": 1}
    d.update(kw); return d


def voice(k, t0, fade_out=0.0):
    return {"id": f"a_{k}", "asset_id": s["audio"][k], "start": round(t0, 3), "trim_in": 0.0, "trim_out": s["audio_dur"][k],
            "volume": 1.0, "fade_in": 0.0, "fade_out": fade_out}


CARD, END = 6.7, 10.0
L1, L2, L3 = 0.25, 4.25, 6.85                       # voice starts; "chhabbees" begins 2.5 s into line 1


def build_sample(_):
    gold = {"color": "#031634", "background": True, "bg_color": "#DBA233", "bg_opacity": 1.0, "shadow": False}
    return {"version": 2,
            "video": [{"id": "v_pic", "clip_id": s["clips_up"]["pic"], "trim_in": 0.0, "trim_out": END, "volume": 0.0, "muted": True,
                       "transition": {"type": "cut", "duration": 0}}],
            "text": [text("y25", "2025: Gulf jaungi.", L1, 3.8, y=0.91, em=0.085),
                     text("y26", "2026: Gulf jaungi.", L1 + 2.5, 3.8, y=0.96, em=0.085),
                     text("y27", "2027: Pehla step.", L2 + 0.05, CARD, y=0.93, em=0.1, font="times_bold"),
                     text("cta", "Check your eligibility", CARD + 0.75, END, y=0.655, em=0.09),
                     text("btn", "WhatsApp +91 95828 99939", CARD + 1.0, END, y=0.735, em=0.052, font="poppins", **gold),
                     text("handle", "@axionahealthcare", CARD + 1.0, END, y=0.80, em=0.04, font="poppins"),
                     text("ai", "Some scenes made with AI", CARD + 1.0, END, y=0.85, em=0.026, font="poppins", color="#B8C2D4")],
            "audio": [voice("l1", L1), voice("l2", L2), voice("l3", L3),
                      {"id": "a_bed", "asset_id": s["audio"]["bed"], "start": 0.0, "trim_in": 0.0, "trim_out": END,
                       "volume": BED_VOL, "fade_in": 0.1, "fade_out": 0.5}],
            "overlay": [{"id": "o_logo", "asset_id": s["assets"]["badge"], "start": 0.0, "end": CARD, "full": False, **LOGO, "opacity": 1.0, "track": 0}],
            "captions": {"enabled": False}}


if __name__ == "__main__":
    c = sys.argv[1]
    with httpx.Client(timeout=900) as h:
        if c == "upload-pic":
            pic, key = Path(sys.argv[2]), sys.argv[3]
            d = h.post(f"{base()}/clips/upload", files={"file": (pic.name, pic.read_bytes(), "video/mp4")}).json()["data"]
            s.setdefault("clips_up", {})[key] = d["id"]; save_state(); print("clip", key, d["id"], d.get("duration_seconds"))
        elif c == "upload-audio":
            f, key = Path(sys.argv[2]), sys.argv[3]
            mime = "audio/wav" if f.suffix == ".wav" else "audio/mpeg"
            a = h.post(f"{base()}/assets/audio", files={"file": (f.name, f.read_bytes(), mime)}).json()["data"]
            s.setdefault("audio", {})[key] = a["id"]; s.setdefault("audio_dur", {})[key] = dur(f); save_state(); print(key, a["id"], s["audio_dur"][key])
        elif c == "save":
            r = h.put(f"{base()}/timeline", json={"timeline": build_sample(sys.argv[2])})
            print(r.status_code, r.json()["data"].get("duration_seconds") if r.status_code == 200 else r.text[:400])
