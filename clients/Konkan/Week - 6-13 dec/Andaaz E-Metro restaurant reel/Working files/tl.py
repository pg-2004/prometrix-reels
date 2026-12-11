"""Builds the Andaaz E-Metro restaurant reel's timeline in CAST and exports it. Run ONE at a time (state.json).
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

sys.path.insert(0, str(HERE)); import pic                      # noqa: E402  (the cut lives in pic.SHOTS)
SH = {}
for _x in pic.SHOTS: SH.setdefault(_x[0], _x)                 # a clip used twice (run 4) is keyed by its first shot
PICK = {"v1": "bunty_v1_2.mp3", "r1": "bunty_r1_1.mp3", "r2": "bunty_r2_1.mp3", "r3": "bunty_r3_1.mp3", "r4": "bunty_r4_1.mp3",
        "r5": "bunty_r5_1.mp3", "v6": "bunty_v6_1.mp3", "v7": "bunty_v7_1.mp3", "end": "bunty_end_2.mp3"}   # v1, v6, v7: the first reel's takes
AT = {"v1": pic.V1, "r1": 9.75, "r2": 13.35, "r3": SH["cR3"][1] + 0.25, "r4": SH["cR4"][1] + 0.25, "r5": SH["cR5"][1] + 0.25,
      "v6": SH["cN"][1] + 0.35, "v7": pic.V7, "end": pic.END_IN + 0.40}          # where each line starts on the reel (seconds)
NAVY = "#0E2A47"; TEAL = "#0F9E8E"; END_IN = pic.END_IN
SAMPLE_END = 16.7
FULL_END = pic.REEL_END
YELLOW = "#FFD400"
JOKE_Q = (0.40, 1.70); JOKE_A = (2.40, 3.60)        # the joke's two lines, seconds into the clip (set from its speech)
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
    pic_id = s["clips_up"]["pic_full" if full else "pic_sample"]
    video = [{"id": "v_pic", "clip_id": pic_id, "trim_in": 0.0, "trim_out": round(end + 0.001, 3),
              "volume": 1.0, "muted": False, "transition": {"type": "cut", "duration": 0}}]
    aud = [{"id": f"a_{k}", "asset_id": s["audio"][k], "start": t0, "trim_in": 0.0, "trim_out": s["audio_dur"][k],
            "volume": 1.0, "fade_in": 0.0, "fade_out": 0.0} for k, t0 in AT.items() if t0 < end and k in s.get("audio", {})]
    aud.append({"id": "a_bed", "asset_id": s["audio"]["bed_full" if full else "bed_sample"], "start": 0.0, "trim_in": 0.0, "trim_out": end,
                "volume": BED_VOL[kind], "fade_in": 0.0, "fade_out": 0.0})
    txt = [sub("hook", "Milk, bread, vegetables…\nand a catering order today!", 0.15, 4.35, y=0.895),
           sub("r1", "Crates of milk at dawn…", 9.75, 12.05),
           sub("r2", "Warm bread from the bakery…", 13.35, 15.45)]
    fine = dict(font="poppins", color="#C8D4E6", shadow=False, stroke=0.0)
    txt += [text("fn_range", "Range as per the Andaaz brochure, at full load. Real-world range varies.", 5.40, 9.35, 0.955, 0.04, **fine)]
    if full:
        j0 = SH["cJ"][1] - SH["cJ"][3]; spec = pic.SPEC_IN; plain = dict(shadow=False, stroke=0.0)
        r = lambda k, d: (AT[k], round(AT[k] + s["audio_dur"][k] + d, 2))
        txt += [sub("r3", "Fresh vegetables from the market…", *r("r3", 0.25)),
                sub("r4", "Catering deliveries at lunch…", *r("r4", 0.25)),
                sub("r5", "and stock in the evening.", *r("r5", 0.3)),
                sub("jq", "What's up? Out of charge?", round(j0 + JOKE_Q[0], 2), round(j0 + JOKE_Q[1] + 0.25, 2)),
                sub("ja", "Not the vehicle… me!", round(j0 + JOKE_A[0], 2), round(min(j0 + JOKE_A[1] + 0.5, SH["cJ"][2] - 0.05), 2)),
                sub("v6", "Plug in at night. Full in 5–6 hours.", AT["v6"], round(min(AT["v6"] + 3.3, SH["cN"][2] - 0.1), 2)),
                text("fn_terms", "Warranty and finance subject to terms and conditions.", spec + 0.30, pic.SPEC_OUT - 0.15, 0.955, 0.035, **fine),
                text("name", "Andaaz E-Metro", END_IN + 0.30, end, 0.625, 0.085, color=NAVY, **plain),
                text("for", "For restaurants, hotels & caterers", END_IN + 0.50, end, 0.68, 0.046, color=NAVY, italic=True, **plain),
                text("dealer", "Authorised Andaaz dealer · Goa", END_IN + 2.60, end, 0.725, 0.036, color="#3E5468", **plain),
                text("btn", "Call  +91 77092 63457", pic.BTN_AT, end, 0.80, 0.05, font="poppins", color="#FFFFFF", w=0.86, **plain),
                text("addr", "Panelim, Tiswadi, Goa", END_IN + 3.55, end, 0.865, 0.03, font="poppins", color="#5C6B78", **plain)]
    overlay = [{"id": "o_logo", "asset_id": s["assets"]["logo_pill"], "start": 4.50, "end": END_IN if full else end, "full": False,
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
