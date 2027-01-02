"""CAST timeline for the VIDYA "Owner ya clerk?" reel. Ananya's Omni clips live in the 16:9 project (state.project_id);
the 9:16 edit lives in its own project (state.edit_project_id), so neither project flips shape.
Picture from pic.py (uploaded 30 fps clip, muted), Ananya's voice (speech-to-speech take, loudness-matched), the bed,
the Prometrix logo overlay top-left, and every subtitle as an editable CAST text item (pic.TEXTS).
  python tl.py new-edit
  python tl.py upload <pic.mp4> <bed.wav> <voice.wav> <key>
  python tl.py save <key>
  (export: python cast_export.py <edit_project_id> out/<name>.mp4)"""
import json, subprocess, sys
from pathlib import Path
import httpx
import pic
from cast_paths import FFMPEG
HERE = Path(__file__).parent; ST = HERE / "state.json"; API = "http://localhost:3001/api/reel-lab/projects"
s = json.loads(ST.read_text()); save = lambda: ST.write_text(json.dumps(s, indent=2))
def base(): return f"{API}/{s['edit_project_id']}"
BED_VOL = 0.30


def dur(p):
    out = subprocess.run([FFMPEG, "-i", str(p)], capture_output=True, text=True).stderr
    h, m, sec = out.split("Duration: ")[1].split(",")[0].split(":"); return round(int(h) * 3600 + int(m) * 60 + float(sec), 3)


def text(i, txt, a, b, y=0.468, em=0.08, **kw):
    d = {"id": f"t_{i}", "text": txt, "start": a, "end": b, "x": 0.5, "y": y, "w": 0.92, "em": em, "font": "times_bold",
         "align": "center", "text_align": "center", "color": "#FFFFFF", "italic": False, "shadow": True, "stroke": 0.0,
         "stroke_color": "#000814", "background": False, "bg_color": "#000000", "bg_opacity": 0.0, "track": 1}
    d.update(kw); return d


def build(key):
    end = pic.DUR
    return {"version": 2,
            "video": [{"id": "v_pic", "clip_id": s["edit"]["clips"][key], "trim_in": 0.0, "trim_out": round(end + 0.001, 3),
                       "volume": 0.0, "muted": True, "transition": {"type": "cut", "duration": 0}}],
            "text": [text(i, t, a, b) for i, (t, a, b) in enumerate(pic.TEXTS)],
            "audio": [{"id": "a_vo", "asset_id": s["edit"]["audio"][f"vo_{key}"], "start": 0.0, "trim_in": 0.0, "trim_out": end,
                       "volume": 1.0, "fade_in": 0.0, "fade_out": 0.05},
                      {"id": "a_bed", "asset_id": s["edit"]["audio"][f"bed_{key}"], "start": 0.0, "trim_in": 0.0, "trim_out": end,
                       "volume": BED_VOL, "fade_in": 0.0, "fade_out": 0.0}],
            "overlay": [{"id": "o_logo", "asset_id": s["edit"]["assets"]["logo"], "start": 0.0, "end": end, "full": False,
                         "x": 0.21, "y": 0.042, "w": 0.36, "opacity": 1.0, "track": 0}],
            "captions": {"enabled": False}}


if __name__ == "__main__":
    c = sys.argv[1]
    with httpx.Client(timeout=900) as h:
        if c == "new-edit":
            if s.get("edit_project_id"): raise SystemExit("edit project exists")
            r = h.post(API, json={"title": "Prometrix VIDYA: Owner ya clerk? (9:16 edit)", "mode": "studio", "video_provider": "veo",
                                  "video_model": "gemini-omni-1.2-flash", "aspect_ratio": "9:16"}).json()["data"]
            s["edit_project_id"] = r["id"]; s["edit"] = {"assets": {}, "clips": {}, "audio": {}}; save(); print("edit project", r["id"])
            p = HERE / "brand" / "prometrix_logo_chip.png"
            s["edit"]["assets"]["logo"] = h.post(f"{base()}/assets", files={"file": (p.name, p.read_bytes(), "image/png")}).json()["data"]["id"]; save()
            p = HERE / "brand" / "prometrix_P_chip.png"
            s["edit"]["assets"]["pchip"] = h.post(f"{base()}/assets", files={"file": (p.name, p.read_bytes(), "image/png")}).json()["data"]["id"]; save()
            print("logo", s["edit"]["assets"])
        elif c == "upload":
            pf, bed, vo, key = Path(sys.argv[2]), Path(sys.argv[3]), Path(sys.argv[4]), sys.argv[5]
            d = h.post(f"{base()}/clips/upload", files={"file": (pf.name, pf.read_bytes(), "video/mp4")}).json()["data"]
            s["edit"]["clips"][key] = d["id"]; save(); print("clip", d["id"], d.get("duration_seconds"))
            for k, f in ((f"bed_{key}", bed), (f"vo_{key}", vo)):
                a = h.post(f"{base()}/assets/audio", files={"file": (f.name, f.read_bytes(), "audio/wav")}).json()["data"]
                s["edit"]["audio"][k] = a["id"]; save(); print(k, a["id"], dur(f))
        elif c == "save":
            r = h.put(f"{base()}/timeline", json={"timeline": build(sys.argv[2])})
            print(r.status_code, r.json()["data"].get("duration_seconds") if r.status_code == 200 else r.text[:400])
