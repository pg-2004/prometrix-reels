"""CAST timeline for the Axiona Consultancy "Workforce Partner" reel (project in state.json; made by `python tl.py new`).
Picture from pic.py (uploaded 30 fps clip, muted), the logo as an overlay (top left), the narrator's lines (one audio item each,
at the times in pic.TIMES) and the bed under them. Every word on screen is a CAST text item, so it can be edited.
  python tl.py new
  python tl.py upload <pic.mp4> <bed.wav> <key>
  python tl.py upload-voice                  (the takes named in pic.VO)
  python tl.py save <key> <end>
  (export: python cast_export.py <project_id> out/<name>.mp4)"""
import json, subprocess, sys
from pathlib import Path
import httpx
from cast_paths import FFMPEG
HERE = Path(__file__).parent; ST = HERE / "state.json"; API = "http://localhost:3001/api/reel-lab/projects"
s = json.loads(ST.read_text()) if ST.exists() else {}
def save_state(): ST.write_text(json.dumps(s, indent=2))
def base(): return f"{API}/{s['project_id']}"


def dur(p):
    out = subprocess.run([FFMPEG, "-i", str(p)], capture_output=True, text=True).stderr
    h, m, sec = out.split("Duration: ")[1].split(",")[0].split(":"); return round(int(h) * 3600 + int(m) * 60 + float(sec), 3)


BED_VOL = 0.40
GOLD = "#EEB534"


def text(i, txt, a, b, y, em, **kw):
    d = {"id": f"t_{i}", "text": txt, "start": round(a, 3), "end": round(b, 3), "x": 0.5, "y": y, "w": 0.92, "em": em, "font": "times",
         "align": "center", "text_align": "center", "color": "#FFFFFF", "italic": False, "shadow": True, "stroke": 0.0,
         "stroke_color": "#000814", "background": False, "bg_color": "#000000", "bg_opacity": 0.0, "track": 1}
    d.update(kw); return d


def texts(end):
    import pic
    out = []
    for i, (txt, a, b, y, em, col, kw) in enumerate(pic.TEXTS):
        if a < end: out.append(text(i, txt, a, min(b, end), y, em, color=col, **kw))
    return out


def voice_items(end):
    """One stand-in take per clip, placed where its picture segment starts and trimmed exactly like the picture."""
    import pic
    return [{"id": f"a_{k}", "asset_id": s["audio"][k], "start": round(at, 3), "trim_in": round(a, 3),
             "trim_out": round(min(b, s["audio_dur"][k]), 3), "volume": 1.0, "fade_in": 0.0, "fade_out": 0.03}
            for k, at, a, b in pic.VO_ITEMS if k in s.get("audio", {}) and at < end]


def baked():
    import pic
    return getattr(pic, "BAKED", False)                # texts and logo animated inside the picture (pic.py / fx.py)


def logo_end():
    import pic
    return getattr(pic, "END_AT", 1e9) + 0.25          # the end card has its own big logo (cut mid-dissolve)


def build(key, end):
    return {"version": 2,
            "video": [{"id": "v_pic", "clip_id": s["clips_up"][key], "trim_in": 0.0, "trim_out": round(end + 0.001, 3),
                       "volume": 0.0, "muted": True, "transition": {"type": "cut", "duration": 0}}],
            "text": [] if baked() else texts(end),
            "audio": voice_items(end) + [{"id": "a_bed", "asset_id": s["audio"][f"bed_{key}"], "start": 0.0, "trim_in": 0.0,
                                          "trim_out": end, "volume": BED_VOL, "fade_in": 0.0, "fade_out": 0.0}],
            "overlay": [] if baked() else [{"id": "o_logo", "asset_id": s["assets"]["logo"], "start": 0.0, "end": round(min(end, logo_end()), 3), "full": False,
                         "x": 0.25, "y": 0.068, "w": 0.40, "opacity": 1.0, "track": 0}],
            "captions": {"enabled": False}}


if __name__ == "__main__":
    c = sys.argv[1]
    with httpx.Client(timeout=300) as h:
        if c == "new":
            r = h.post(API, json={"title": "Axiona Consultancy — Workforce Partner", "mode": "studio", "video_provider": "veo",
                                  "video_model": "gemini-omni-1.2-flash", "aspect_ratio": "9:16"}).json()["data"]
            s.clear(); s["project_id"] = r["id"]; save_state(); print("project", r["id"], r.get("title"))
            p = HERE / "brand" / "logo_alpha.png"
            s["assets"] = {"logo": h.post(f"{base()}/assets", files={"file": (p.name, p.read_bytes(), "image/png")}).json()["data"]["id"]}
            save_state(); print("logo", s["assets"]["logo"])
        elif c == "upload":
            pic_f, bed, key = Path(sys.argv[2]), Path(sys.argv[3]), sys.argv[4]
            d = h.post(f"{base()}/clips/upload", files={"file": (pic_f.name, pic_f.read_bytes(), "video/mp4")}, timeout=900).json()["data"]
            s.setdefault("clips_up", {})[key] = d["id"]; save_state(); print("clip", d["id"], d.get("duration_seconds"))
            a = h.post(f"{base()}/assets/audio", files={"file": (bed.name, bed.read_bytes(), "audio/wav")}).json()["data"]
            s.setdefault("audio", {})[f"bed_{key}"] = a["id"]; s.setdefault("audio_dur", {})[f"bed_{key}"] = dur(bed); save_state(); print("bed", a["id"])
        elif c == "upload-voice":
            import pic
            for k, stem in pic.VO.items():                       # pic.VO: timeline key -> take file stem
                if k in s.get("audio", {}): continue
                f = HERE / "out" / "vo" / f"{stem}.mp3"
                a = h.post(f"{base()}/assets/audio", files={"file": (f.name, f.read_bytes(), "audio/mpeg")}).json()["data"]
                s.setdefault("audio", {})[k] = a["id"]; s.setdefault("audio_dur", {})[k] = dur(f); save_state(); print(k, a["id"], s["audio_dur"][k])
        elif c == "save":
            r = h.put(f"{base()}/timeline", json={"timeline": build(sys.argv[2], float(sys.argv[3]))})
            print(r.status_code, r.json()["data"].get("duration_seconds") if r.status_code == 200 else r.text[:400])
