"""CAST timeline for the RightStep "Marks Ya Tum" reel (project in state.json, made by new.py).
Picture from pic.py (uploaded clip, with the pen taps), RightStep logo overlay top right, voice items, the numpy bed,
subtitles as CAST text items (white serif, bottom band over the bare desk).
  python tl.py upload-pic <pic.mp4> <key>
  python tl.py upload-audio <file> <key>
  python tl.py save <sampleA|sampleB>
  (export: CAST_BACKEND=... python cast_export.py <project_id> out/<name>.mp4)"""
import json, subprocess, sys
from pathlib import Path
import httpx
from cast_paths import FFMPEG
HERE = Path(__file__).parent; ST = HERE / "state.json"; API = "http://localhost:3001/api/reel-lab/projects"
s = json.loads(ST.read_text())
def save_state(): ST.write_text(json.dumps(s, indent=2))
def base(): return f"{API}/{s['project_id']}"
BED_VOL = 0.18
LOGO = {"x": 0.875, "y": 0.088, "w": 0.2}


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


# OPENING SAMPLE (mA, 10 s). Speech onsets from silencedetect on mA: 0.59 / 3.44 / 5.29 / 7.78, ends 2.51 / 4.75 / 7.14 / 9.56.
# In the 1.25x hook her clasped hands sit at y~0.87, so the hook line sits lower (0.945); 1.12x shot hands at y~0.79.
SAMPLES = {
    "sample": {"pic": "sample", "end": 10.0, "bed": "bed_sample", "voices": [],
               "subs": [("95% aaye…\ntoh Science le lo?", 0.55, 3.0, 0.08, 0.925),
                        ("Ye line har ghar mein sunte hain.", 3.40, 5.15, 0.068),
                        ("Par marks batate hain\ntumne kitna padha…", 5.25, 7.60, 0.068),
                        ("…ye nahi ki tumhe\nkya suit karta hai.", 7.74, 10.0, 0.068)]},
}


def build_sample(name):
    c = SAMPLES[name]; end = c["end"]; bed = c.get("bed", "bed_sample")
    return {"version": 2,
            "video": [{"id": "v_pic", "clip_id": s["clips_up"][c["pic"]], "trim_in": 0.0, "trim_out": round(end + 0.001, 3),
                       "volume": 1.0, "muted": False, "transition": {"type": "cut", "duration": 0}}],
            "text": [text(i, sub[0], sub[1], sub[2], em=sub[3], y=(sub[4] if len(sub) > 4 else 0.885),
                          font=(sub[5] if len(sub) > 5 else "times")) for i, sub in enumerate(c["subs"])],
            "audio": [voice(k, t0) for k, t0 in c["voices"]] +
                     [{"id": "a_bed", "asset_id": s["audio"][bed], "start": 0.0, "trim_in": 0.0, "trim_out": end,
                       "volume": BED_VOL, "fade_in": 0.3, "fade_out": 0.8}],
            "overlay": [{"id": "o_logo", "asset_id": s["assets"]["logo"], "start": 0.0, "end": c.get("logo_end", end), "full": False,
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
            mime = "audio/wav" if f.suffix == ".wav" else "audio/mpeg"
            a = h.post(f"{base()}/assets/audio", files={"file": (f.name, f.read_bytes(), mime)}).json()["data"]
            s.setdefault("audio", {})[key] = a["id"]; s.setdefault("audio_dur", {})[key] = dur(f); save_state(); print(key, a["id"], s["audio_dur"][key])
        elif c == "save":
            r = h.put(f"{base()}/timeline", json={"timeline": build_sample(sys.argv[2])})
            print(r.status_code, r.json()["data"].get("duration_seconds") if r.status_code == 200 else r.text[:400])
