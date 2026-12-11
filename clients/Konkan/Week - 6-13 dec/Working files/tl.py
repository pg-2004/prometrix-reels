"""Builds the Andaaz E-Metro reel's timeline in CAST and exports it. Run ONE at a time (state.json).
  python tl.py upload-audio                -> uploads the picked voice takes (PICK) once
  python tl.py upload-pic <mp4> <key>      -> uploads a rendered picture as a clip
  python tl.py upload-bed <wav> <key>
  python tl.py upload-logo
  python tl.py save sample|full
  python tl.py render <name>"""
import json, subprocess, sys, time
from pathlib import Path
import httpx
HERE = Path(__file__).parent; ST = HERE / "state.json"; OUT = HERE / "out"
FF = "d:/My Agent/CAST/backend/venv/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v7.1.exe"
s = json.loads(ST.read_text()); BASE = f"http://localhost:3001/api/reel-lab/projects/{s['project_id']}"
def save_state(): ST.write_text(json.dumps(s, indent=2))

PICK = {"v1": "bunty_v1_2.mp3", "v2": "bunty_v2_1.mp3", "v3": "bunty_v3_2.mp3", "v4": "bunty_v4_2.mp3", "v5": "bunty_v5_1.mp3",
        "v6": "bunty_v6_1.mp3", "v7": "bunty_v7_1.mp3", "v8": "bunty_v8_1.mp3"}
AT = {"v1": 3.85, "v2": 9.00, "v3": 12.35, "v4": 15.90, "v5": 20.10, "v6": 23.30, "v7": 28.00, "v8": 39.30}
NAVY = "#0E2A47"; TEAL = "#0F9E8E"; END_IN = 38.80         # where each line starts on the reel (seconds)
SAMPLE_END = 15.6
FULL_END = 45.0
YELLOW = "#FFD400"
BED_VOL = {"sample": 0.30, "full": 0.30}


def dur(p):
    out = subprocess.run([FF, "-i", str(p)], capture_output=True, text=True).stderr
    h, m, sec = out.split("Duration: ")[1].split(",")[0].split(":"); return round(int(h) * 3600 + int(m) * 60 + float(sec), 3)


def text(i, txt, a, b, y, em, **kw):
    d = {"id": f"t_{i}", "text": txt, "start": a, "end": b, "x": 0.5, "y": y, "w": 0.9, "em": em, "font": "times",
         "align": "center", "text_align": "center", "color": "#FFFFFF", "italic": False, "shadow": True, "stroke": 0.003,
         "stroke_color": "#0A0F1A", "background": False, "bg_color": "#000000", "bg_opacity": 0.0, "track": 1}
    d.update(kw); return d


def sub(i, txt, a, b, y=0.915, em=0.062):           # English subtitle of a Hindi line: yellow serif, no box
    return text(i, txt, a, b, y, em, color=YELLOW)


def build(kind):
    full = kind == "full"; end = FULL_END if full else SAMPLE_END
    pic = s["clips_up"]["pic_full" if full else "pic_sample"]
    video = [{"id": "v_pic", "clip_id": pic, "trim_in": 0.0, "trim_out": round(end + 0.001, 3),
              "volume": 1.0, "muted": False, "transition": {"type": "cut", "duration": 0}}]
    aud = [{"id": f"a_{k}", "asset_id": s["audio"][k], "start": t0, "trim_in": 0.0, "trim_out": s["audio_dur"][k],
            "volume": 1.0, "fade_in": 0.0, "fade_out": 0.0} for k, t0 in AT.items() if t0 < end and k in s.get("audio", {})]
    aud.append({"id": "a_bed", "asset_id": s["audio"]["bed_full" if full else "bed_sample"], "start": 0.0, "trim_in": 0.0, "trim_out": end,
                "volume": BED_VOL[kind], "fade_in": 0.0, "fade_out": 0.0})
    txt = [sub("hook", "Electric?\nWill this last the whole day?", 0.85, 3.45, y=0.895),
           sub("v2", "The first fare of the morning…", 9.00, 10.90),
           sub("v3", "A full load, and the climb is easy.", 12.35, 15.10)]
    fine = dict(font="poppins", color="#C8D4E6", shadow=False, stroke=0.0)
    txt += [text("fn_range", "Range as per the Andaaz brochure, at full load. Real-world range varies.", 4.60, 8.55, 0.955, 0.02, **fine)]
    if full:
        txt += [text("fn_terms", "Warranty and finance subject to terms and conditions.", 28.00, 34.95, 0.955, 0.02, **fine),
                sub("v4", "The afternoon rush…", 15.90, 17.60),
                sub("v5", "And till evening, no charging worries!", 20.10, 22.70),
                sub("v6", "Plug in at night. Full in 5–6 hours.", 23.30, 26.60),
                sub("ask", "Where's the showroom?", 36.20, 37.90),
                text("name", "Andaaz E-Metro", 39.10, end, 0.625, 0.085, color=NAVY, shadow=False, stroke=0.0),
                text("dealer", "Authorised Andaaz dealer · Goa", 39.40, end, 0.685, 0.042, color=NAVY, shadow=False, stroke=0.0),
                text("btn", "Call  +91 77092 63457", 40.70, end, 0.785, 0.05, font="poppins", color="#FFFFFF", shadow=False, stroke=0.0, w=0.86),
                text("addr", "Panelim, Tiswadi, Goa", 40.90, end, 0.85, 0.03, font="poppins", color="#5C6B78", shadow=False, stroke=0.0)]
    overlay = [{"id": "o_logo", "asset_id": s["assets"]["logo_pill"], "start": 3.70, "end": END_IN if full else end, "full": False,
                "x": 0.775, "y": 0.062, "w": 0.41, "opacity": 1.0, "track": 2}]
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
        elif c == "upload-logo":
            p = HERE / "brand" / "logo_pill.png"
            d = h.post(f"{BASE}/assets", files={"file": (p.name, p.read_bytes(), "image/png")}).json()["data"]
            s.setdefault("assets", {})["logo_pill"] = d["id"]; save_state(); print("logo_pill", d["id"])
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
