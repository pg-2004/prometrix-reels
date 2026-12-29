"""CAST timeline for the RightStep "Family Group" reel (project in state.json, made by new.py).
Picture = the HTML stage clip (render.py, muted), the numpy bed, the soft chat SFX, two white serif lines in the bottom band,
the RightStep logo top right until the end card (the end card itself is drawn in the stage).
  python tl.py upload-pic <file.mp4> <key>
  python tl.py upload-audio <file.wav> <key>
  python tl.py save
  (export: python cast_export.py <project_id> out/<name>.mp4 with CAST's venv python)"""
import json, subprocess, sys
from pathlib import Path
import httpx
from cast_paths import FFMPEG
HERE = Path(__file__).parent; ST = HERE / "state.json"; API = "http://localhost:3001/api/reel-lab/projects"
s = json.loads(ST.read_text())
def save_state(): ST.write_text(json.dumps(s, indent=2))
def base(): return f"{API}/{s['project_id']}"
END, CARD = 30.0, 27.0
LOGO = {"x": 0.875, "y": 0.075, "w": 0.17}
BED_VOL, SFX_VOL = 0.48, 0.26
LINES = [("10th ka result aate hi…", 0.25, 4.60, 0.075),
         ("Sabne bata diya…\ntumse kisi ne poocha?", 4.75, 9.50, 0.07),
         ("Toh khud se poocho.", 9.90, 13.60, 0.075),
         ("Kaunsa career path…\nkaunse subjects… tumhare liye.", 18.70, 21.90, 0.066),
         ("Stream marks se nahi…\ntumse match honi chahiye.", 22.40, 27.00, 0.07)]


def dur(p):
    out = subprocess.run([FFMPEG, "-i", str(p)], capture_output=True, text=True).stderr
    h, m, sec = out.split("Duration: ")[1].split(",")[0].split(":"); return round(int(h) * 3600 + int(m) * 60 + float(sec), 3)


def text(i, txt, a, b, em, y=0.905):
    return {"id": f"t_{i}", "text": txt, "start": a, "end": b, "x": 0.5, "y": y, "w": 0.9, "em": em, "font": "times",
            "align": "center", "text_align": "center", "color": "#FFFFFF", "italic": False, "shadow": True, "stroke": 0.0,
            "stroke_color": "#0A0F1A", "background": False, "bg_color": "#000000", "bg_opacity": 0.0, "track": 1}


def audio(k, vol, fi=0.0, fo=0.0):
    return {"id": f"a_{k}", "asset_id": s["audio"][k], "start": 0.0, "trim_in": 0.0, "trim_out": s["audio_dur"][k],
            "volume": vol, "fade_in": fi, "fade_out": fo}


def build():
    return {"version": 2,
            "video": [{"id": "v_pic", "clip_id": s["clips_up"]["stage"], "trim_in": 0.0, "trim_out": round(END + 0.001, 3),
                       "volume": 0.0, "muted": True, "transition": {"type": "cut", "duration": 0}}],
            "text": [text(i, *l) for i, l in enumerate(LINES)],
            "audio": [audio("bed", BED_VOL, 0.3, 0.8), audio("sfx", SFX_VOL)],
            "overlay": [{"id": "o_logo", "asset_id": s["assets"]["logo"], "start": 0.0, "end": CARD, "full": False,
                         "x": LOGO["x"], "y": LOGO["y"], "w": LOGO["w"], "opacity": 1.0, "track": 0}],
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
            a = h.post(f"{base()}/assets/audio", files={"file": (f.name, f.read_bytes(), "audio/wav")}).json()["data"]
            s.setdefault("audio", {})[key] = a["id"]; s.setdefault("audio_dur", {})[key] = dur(f); save_state(); print(key, a["id"], s["audio_dur"][key])
        elif c == "save":
            r = h.put(f"{base()}/timeline", json={"timeline": build()})
            print(r.status_code, r.json()["data"].get("duration_seconds") if r.status_code == 200 else r.text[:400])
