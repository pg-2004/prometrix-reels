"""CAST timeline for the Axiona "5 questions" reel (project in state.json; made by `python tl.py new`).
Picture from q5.py (uploaded clip, muted), the Axiona logo badge as an overlay (top right, as in the Which Licence reel),
Ishan's voice lines (one audio item each, at q5's times) and the music bed under them. The end-card CTA, WhatsApp number and link will be CAST text items in the full reel.
  python tl.py new                       -> creates the Reel Lab project, writes state.json
  python tl.py upload <pic.mp4> <bed.wav> <key>
  python tl.py upload-voice
  python tl.py save <key> <end>
  (export: python cast_export.py <project_id> out/<name>.mp4 — CAST's Export button fails on ffmpeg 7+, see CAST-ISSUES)"""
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


BED_VOL = 0.30
GOLD = "#DBA233"; NAVY = "#031634"
WHATSAPP = "+91 95828 99939"          # OPEN: confirm with Axiona (website shows +91 89296 47040)
LINK = "axionahealth.com"             # OPEN: booking link from Axiona


def text(i, txt, a, b, y, em, **kw):
    d = {"id": f"t_{i}", "text": txt, "start": round(a, 3), "end": round(b, 3), "x": 0.5, "y": y, "w": 0.9, "em": em, "font": "times",
         "align": "center", "text_align": "center", "color": "#FFFFFF", "italic": False, "shadow": False, "stroke": 0.0,
         "stroke_color": "#0A0F1A", "background": False, "bg_color": "#000000", "bg_opacity": 0.0, "track": 1}
    d.update(kw); return d


def end_texts(end):
    import q5
    e = q5.END_AT
    if end <= e: return []
    return [text("cta", "Book a free eligibility check", e + 1.6, end, 0.655, 0.064),
            text("btn", f"  WhatsApp  {WHATSAPP}  ", e + 2.0, end, 0.735, 0.056, font="poppins", color=NAVY,
                 background=True, bg_color=GOLD, bg_opacity=1.0, w=0.8),
            text("link", f"{LINK}  ·  @axionahealthcare", e + 2.3, end, 0.81, 0.034, font="poppins", color="#C8D4E6"),
            text("note", "General guidance only. Rules vary by authority and can change.", e + 2.3, end, 0.9, 0.026,
                 font="poppins", color="#8FA0BC", track=2)]


def voice_items(end):
    import q5
    at = {"h": q5.H_VO, **{f"q{i + 1}": q5.QV_AT[i] for i in range(5)}, **{f"a{i + 1}": q5.A_AT[i] for i in range(5)}, "close": q5.CLOSE_VO}
    return [{"id": f"a_{k}", "asset_id": s["audio"][k], "start": round(t0, 3), "trim_in": 0.0, "trim_out": s["audio_dur"][k],
             "volume": 1.0, "fade_in": 0.0, "fade_out": 0.0} for k, t0 in at.items() if k in s.get("audio", {}) and t0 < end]


def build(key, end):
    return {"version": 2,
            "video": [{"id": "v_pic", "clip_id": s["clips_up"][key], "trim_in": 0.0, "trim_out": round(end + 0.001, 3),
                       "volume": 0.0, "muted": True, "transition": {"type": "cut", "duration": 0}}],
            "text": end_texts(end),
            "audio": voice_items(end) + [{"id": "a_bed", "asset_id": s["audio"][f"bed_{key}"], "start": 0.0, "trim_in": 0.0, "trim_out": end,
                       "volume": BED_VOL, "fade_in": 0.0, "fade_out": 0.0}],
            "overlay": [{"id": "o_badge", "asset_id": s["assets"]["badge"], "start": 0.0, "end": round(min(end, __import__("q5").END_AT), 3), "full": False,
                         "x": 0.80, "y": 0.072, "w": 0.36, "opacity": 1.0, "track": 0}],
            "captions": {"enabled": False}}


if __name__ == "__main__":
    c = sys.argv[1]
    with httpx.Client(timeout=300) as h:
        if c == "new":
            r = h.post(API, json={"title": "Axiona — 5 Questions Doctors Ask (Know your level)", "mode": "studio", "video_provider": "veo",
                                  "video_model": "gemini-omni-1.2-flash", "aspect_ratio": "9:16"}).json()["data"]
            s.clear(); s["project_id"] = r["id"]; save_state(); print("project", r["id"], r.get("title"))
            p = HERE / "brand" / "badge.png"
            s["assets"] = {"badge": h.post(f"{base()}/assets", files={"file": (p.name, p.read_bytes(), "image/png")}).json()["data"]["id"]}
            save_state(); print("badge", s["assets"]["badge"])
        elif c == "upload":
            pic, bed, key = Path(sys.argv[2]), Path(sys.argv[3]), sys.argv[4]
            d = h.post(f"{base()}/clips/upload", files={"file": (pic.name, pic.read_bytes(), "video/mp4")}, timeout=900).json()["data"]
            s.setdefault("clips_up", {})[key] = d["id"]; save_state(); print("clip", d["id"], d.get("duration_seconds"))
            a = h.post(f"{base()}/assets/audio", files={"file": (bed.name, bed.read_bytes(), "audio/wav")}).json()["data"]
            s.setdefault("audio", {})[f"bed_{key}"] = a["id"]; s.setdefault("audio_dur", {})[f"bed_{key}"] = dur(bed); save_state(); print("bed", a["id"])
        elif c == "upload-voice":                 # python tl.py upload-voice  (the picked takes in q5.PICK, once each)
            import q5
            for k, n in q5.PICK.items():
                if k in s.get("audio", {}): continue
                f = HERE / "out" / "vo" / f"ishan_{k}_{n}.mp3"
                a = h.post(f"{base()}/assets/audio", files={"file": (f.name, f.read_bytes(), "audio/mpeg")}).json()["data"]
                s.setdefault("audio", {})[k] = a["id"]; s.setdefault("audio_dur", {})[k] = dur(f); save_state(); print(k, a["id"], s["audio_dur"][k])
        elif c == "save":
            r = h.put(f"{base()}/timeline", json={"timeline": build(sys.argv[2], float(sys.argv[3]))})
            print(r.status_code, r.json()["data"].get("duration_seconds") if r.status_code == 200 else r.text[:400])
