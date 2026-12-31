"""Builds the Konkan "EV lene se pehle 5 sawaal" timeline in CAST: the HTML-stage picture (render.py, all words baked in),
the music bed (sfx.py) and Kanika's two lines (vo.py). Run ONE at a time (state.json).
  python tl.py upload-pic <mp4> <key> | upload-audio <file> <key> | save
Export with: python cast_export.py <project_id> <abs path>.mp4   (CAST's Export button fails on ffmpeg 9)"""
import json, subprocess, sys
from pathlib import Path
import httpx
from cast_paths import FFMPEG as FF
HERE = Path(__file__).parent; ST = HERE / "state.json"
s = json.loads(ST.read_text()); BASE = f"http://localhost:3001/api/reel-lab/projects/{s['project_id']}"
CUES = json.loads((HERE / "out" / "cues.json").read_text())
REEL_END = CUES["reel_end"]; BED_VOL = 0.22
VO = [("h", 0.30), ("q1", 4.80), ("a1", 7.80), ("q2", 12.50), ("a2", 15.45), ("q3", 19.20), ("a3", 21.25),
      ("q4", 23.70), ("a4", 25.90), ("q5", 31.50), ("a5", 35.25), ("e", 38.30)]   # Kanika takes: see stage/reel.html header
def save_state(): ST.write_text(json.dumps(s, indent=2))


def dur(p):
    out = subprocess.run([FF, "-i", str(p)], capture_output=True, text=True).stderr
    h, m, sec = out.split("Duration: ")[1].split(",")[0].split(":"); return round(int(h) * 3600 + int(m) * 60 + float(sec), 3)


def build():
    video = [{"id": "v_pic", "clip_id": s["clips_up"]["pic"], "trim_in": 0.0, "trim_out": round(REEL_END + 0.001, 3),
              "volume": 1.0, "muted": True, "transition": {"type": "cut", "duration": 0}}]
    aud = [{"id": "a_bed", "asset_id": s["audio"]["bed"], "start": 0.0, "trim_in": 0.0, "trim_out": REEL_END,
            "volume": BED_VOL, "fade_in": 0.0, "fade_out": 0.4}]
    for k, at in VO:
        aud.append({"id": f"a_{k}", "asset_id": s["audio"][k], "start": round(at, 2), "trim_in": 0.0, "trim_out": s["audio_dur"][k],
                    "volume": 1.0, "fade_in": 0.0, "fade_out": 0.0})
    return {"version": 2, "video": video, "text": [], "audio": aud, "overlay": [], "captions": {"enabled": False}}


if __name__ == "__main__":
    c = sys.argv[1]
    with httpx.Client(timeout=900) as h:
        if c == "upload-audio":
            p = Path(sys.argv[2]); mime = "audio/wav" if p.suffix == ".wav" else "audio/mpeg"
            a = h.post(f"{BASE}/assets/audio", files={"file": (p.name, p.read_bytes(), mime)}).json()["data"]
            s.setdefault("audio", {})[sys.argv[3]] = a["id"]; s.setdefault("audio_dur", {})[sys.argv[3]] = dur(p); save_state(); print(sys.argv[3], a["id"])
        elif c == "upload-pic":
            p = Path(sys.argv[2]); d = h.post(f"{BASE}/clips/upload", files={"file": (p.name, p.read_bytes(), "video/mp4")}).json()["data"]
            s.setdefault("clips_up", {})[sys.argv[3]] = d["id"]; save_state(); print("clip", d["id"], d.get("duration_seconds"))
        elif c == "save":
            r = h.put(f"{BASE}/timeline", json={"timeline": build()})
            print(r.status_code, r.json()["data"].get("duration_seconds") if r.status_code == 200 else r.text[:400])
