"""Builds the Axiona DHA reel's timeline in CAST and exports it.
  python tl.py upload-audio                -> uploads the picked voice takes (PICK) once
  python tl.py upload-pic <mp4> <key>      -> uploads a rendered picture as a clip
  python tl.py upload-bed <wav> <key>
  python tl.py upload-badge
  python tl.py save sample
  python tl.py render <name>"""
import json, subprocess, sys, time
from pathlib import Path
import httpx
HERE = Path(__file__).parent; ST = HERE / "state.json"; OUT = HERE / "out"
FF = "d:/My Agent/CAST/backend/venv/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v7.1.exe"
s = json.loads(ST.read_text()); BASE = f"http://localhost:3001/api/reel-lab/projects/{s['project_id']}"
def save_state(): ST.write_text(json.dumps(s, indent=2))

# v3: Ishan (energetic). Irina v2 is tl_irina_v2.py
PICK = {"i1": "ishan_e1_1.mp3", "i2": "ishan_e2_1.mp3", "i3": "ishan_e3_1.mp3", "i4": "ishan_e4_1.mp3",
        "e5": "ishan_e5_2.mp3", "e6": "ishan_e6_1.mp3", "e7": "ishan_e7_1.mp3", "e8": "ishan_e8_1.mp3", "e9": "ishan_e9_1.mp3",
        "e10": "ishan_e10_1.mp3"}
AT = {"i1": 0.30, "i2": 3.85, "i3": 9.50, "i4": 12.60,      # where each line starts on the reel (seconds)
      "e5": 15.00, "e6": 20.55, "e7": 24.00, "e8": 32.50, "e9": 39.20, "e10": 43.30}
SAMPLE_END = 15.5
FULL_END = 48.5
GOLD = "#DBA233"; NAVY = "#031634"
BED_VOL = {"sample": 0.32, "full": 0.32}


def dur(p):
    out = subprocess.run([FF, "-i", str(p)], capture_output=True, text=True).stderr
    h, m, sec = out.split("Duration: ")[1].split(",")[0].split(":"); return round(int(h) * 3600 + int(m) * 60 + float(sec), 3)


def text(i, txt, a, b, y, em, **kw):
    d = {"id": f"t_{i}", "text": txt, "start": a, "end": b, "x": 0.5, "y": y, "w": 0.9, "em": em, "font": "times",
         "align": "center", "text_align": "center", "color": "#FFFFFF", "italic": False, "shadow": True, "stroke": 0.003,
         "stroke_color": "#0A0F1A", "background": False, "bg_color": "#000000", "bg_opacity": 0.0, "track": 1}
    d.update(kw); return d


def build(kind):
    full = kind == "full"; end = FULL_END if full else SAMPLE_END
    pic = s["clips_up"]["pic_full" if full else "pic_sample3"]
    video = [{"id": "v_pic", "clip_id": pic, "trim_in": 0.0, "trim_out": round(end + 0.001, 3),
              "volume": 1.0, "muted": False, "transition": {"type": "cut", "duration": 0}}]
    aud = [{"id": f"a_{k}", "asset_id": s["audio"][k], "start": t0, "trim_in": 0.0, "trim_out": s["audio_dur"][k],
            "volume": 1.0, "fade_in": 0.0, "fade_out": 0.0} for k, t0 in AT.items() if t0 < end]
    aud.append({"id": "a_bed", "asset_id": s["audio"]["bed_full" if full else "bed_sample3"], "start": 0.0, "trim_in": 0.0, "trim_out": end,
                "volume": BED_VOL[kind], "fade_in": 0.0, "fade_out": 0.0})
    txt = [text("hook1", "Doctor? Nurse?", 0.40, 3.73, 0.84, 0.092),
           text("hook2", "Dreaming of the Gulf?", 1.92, 3.73, 0.905, 0.075),
           text("stuck", "Most people get stuck\nright here.", 10.55, 11.88, 0.885, 0.072)]
    overlay = [{"id": "o_badge", "asset_id": s["assets"]["badge"], "start": 0.0, "end": 11.90, "full": False,
                "x": 0.80, "y": 0.072, "w": 0.36, "opacity": 1.0, "track": 2}]
    if full:
        txt += [text("dha", "DHA licence", 17.40, 20.45, 0.835, 0.095),
                text("dha2", "Dubai Health Authority", 19.05, 20.45, 0.905, 0.058),
                text("cm", "One case manager.\nEvery step.", 32.55, 36.25, 0.875, 0.075),
                text("skills", "Your skills deserve\nthe right opportunity.", 39.25, 42.95, 0.875, 0.075),
                text("cta", "Check your DHA eligibility", 43.60, end, 0.585, 0.068, shadow=False, stroke=0.0),
                text("btn", "  WhatsApp  +91 95828 99939  ", 44.15, end, 0.688, 0.056, font="poppins", color=NAVY,
                     shadow=False, stroke=0.0, background=True, bg_color=GOLD, bg_opacity=1.0, w=0.8),
                text("handle", "@axionahealthcare", 44.40, end, 0.772, 0.034, font="poppins", color="#C8D4E6", shadow=False, stroke=0.0)]
        overlay.append({"id": "o_badge2", "asset_id": s["assets"]["badge"], "start": 14.90, "end": 43.00, "full": False,
                        "x": 0.80, "y": 0.072, "w": 0.36, "opacity": 1.0, "track": 2})
    return {"version": 2, "video": video, "text": txt, "audio": aud, "overlay": overlay, "captions": {"enabled": False}}


def up_audio(path, key):
    p = Path(path); mime = "audio/wav" if p.suffix == ".wav" else "audio/mpeg"
    a = httpx.post(f"{BASE}/assets/audio", files={"file": (p.name, p.read_bytes(), mime)}, timeout=300).json()["data"]
    s.setdefault("audio", {})[key] = a["id"]; s.setdefault("audio_dur", {})[key] = dur(p); save_state()
    print(key, a["id"], a.get("duration_seconds"), s["audio_dur"][key])


if __name__ == "__main__":
    c = sys.argv[1]
    with httpx.Client(timeout=300) as h:
        if c == "upload-audio":
            for k, f in PICK.items():
                if k not in s.get("audio", {}): up_audio(OUT / "vo" / f, k)
        elif c == "upload-bed": up_audio(sys.argv[2], sys.argv[3])
        elif c == "upload-badge":
            p = HERE / "brand" / "badge.png"
            d = h.post(f"{BASE}/assets", files={"file": (p.name, p.read_bytes(), "image/png")}).json()["data"]
            s.setdefault("assets", {})["badge"] = d["id"]; save_state(); print("badge", d["id"])
        elif c == "upload-pic":
            p = Path(sys.argv[2]); d = h.post(f"{BASE}/clips/upload", files={"file": (p.name, p.read_bytes(), "video/mp4")}, timeout=900).json()["data"]
            s.setdefault("clips_up", {})[sys.argv[3]] = d["id"]; save_state(); print("clip", d["id"], d.get("duration_seconds"))
        elif c == "save":
            r = h.put(f"{BASE}/timeline", json={"timeline": build(sys.argv[2])})
            print(r.status_code, r.json()["data"].get("duration_seconds") if r.status_code == 200 else r.text[:400])
        elif c == "render":
            print(h.post(f"{BASE}/render", json={"quality": "1080p"}).status_code); t0 = time.time()
            while True:
                time.sleep(6)
                try: d = h.get(f"{BASE}/render").json()["data"]
                except httpx.HTTPError: continue
                if d.get("status") in ("done", "failed"):
                    print(int(time.time() - t0), d.get("status"), d.get("duration_seconds"), d.get("error"))
                    if d.get("final_video_url"): (OUT / f"{sys.argv[2]}.mp4").write_bytes(httpx.get(d["final_video_url"], timeout=300).content)
                    break
