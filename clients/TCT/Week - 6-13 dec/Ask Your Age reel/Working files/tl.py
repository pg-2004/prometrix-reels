"""Builds the TCT "Ask Your Age" reel's timeline in CAST and exports it. Run ONE at a time (state.json).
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
sys.path.insert(0, str(HERE)); import pic                                       # noqa: E402
s = json.loads(ST.read_text()); BASE = f"http://localhost:3001/api/reel-lab/projects/{s['project_id']}"
def save_state(): ST.write_text(json.dumps(s, indent=2))

PICK = {"hook": "alisha_hook_1.mp3", "ask": "alisha_ask_1.mp3", "d40": "alisha_d40_2.mp3", "hook5": "alisha_hook_5.mp3",
        "d50": "alisha_d50_1.mp3", "d60": "alisha_d60_2.mp3", "d70": "alisha_d70_2.mp3", "share": "alisha_share_1.mp3", "end": "alisha_end_2.mp3",
        "d20": "alisha_d20_2.mp3", "end2": "alisha_end2_2.mp3"}
AT = {"hook5": 0.25, "ask": pic.AT["intro"] + 0.35, "d20": pic.AT["d20"] + 0.2, "d40": pic.AT["d40"] + 0.31, "d50": pic.AT["d50"] + 0.15, "d60": pic.AT["d60"] + 0.2,
      "d70": pic.AT["d70"] + 0.2, "share": pic.AT["share"] + 0.15, "end2": pic.AT["end"] + 0.3}      # where each line starts on the reel
INK = "#1A1A18"
BED_VOL = {"sample": 0.22, "full": 0.22}


def dur(p):
    out = subprocess.run([FF, "-i", str(p)], capture_output=True, text=True).stderr
    h, m, sec = out.split("Duration: ")[1].split(",")[0].split(":"); return round(int(h) * 3600 + int(m) * 60 + float(sec), 3)


def text(i, txt, a, b, y, em, **kw):
    d = {"id": f"t_{i}", "text": txt, "start": round(a, 2), "end": round(b, 2), "x": 0.5, "y": y, "w": 0.9, "em": em, "font": "times",
         "align": "center", "text_align": "center", "color": INK, "italic": False, "shadow": False, "stroke": 0.0,
         "stroke_color": "#000000", "background": False, "bg_color": "#000000", "bg_opacity": 0.0, "track": 1}
    d.update(kw); return d


def sub(i, txt, a, b):                               # what is said, in ink serif at the bottom of the paper
    return text(i, txt, a, b, 0.905, 0.052)


def build(kind):
    full = kind == "full"; end = pic.FULL_END if full else pic.SAMPLE_END
    pic_id = s["clips_up"]["pic_full" if full else "pic_sample"]
    video = [{"id": "v_pic", "clip_id": pic_id, "trim_in": 0.0, "trim_out": round(end + 0.001, 3),
              "volume": 1.0, "muted": False, "transition": {"type": "cut", "duration": 0}}]
    aud = [{"id": f"a_{k}", "asset_id": s["audio"][k], "start": round(t0, 3), "trim_in": 0.0, "trim_out": s["audio_dur"][k],
            "volume": 1.0, "fade_in": 0.0, "fade_out": 0.0} for k, t0 in AT.items() if t0 < end and k in s.get("audio", {})]
    aud.append({"id": "a_bed", "asset_id": s["audio"]["bed_full" if full else "bed_sample"], "start": 0.0, "trim_in": 0.0, "trim_out": end,
                "volume": BED_VOL[kind], "fade_in": 0.0, "fade_out": 0.0})
    ti = pic.AT["intro"]
    txt = [sub("h1", "Your age changes every year.", 0.35, 2.65),
           sub("h2", "Your check-up list… doesn't.", 3.3, pic.HOOK_END),
           sub("c1", "Eyes — with me!", ti + 4.3, ti + 5.65),
           sub("c2", "Teeth — with me!", ti + 5.65, ti + 6.6)]
    if full:
        txt.append(sub("w1", "Welcome to The Caring Touch!", pic.AT["welcome"] + 1.7, pic.AT["end"] + 0.2))
        # the end card's disclosure as an editable text, over a paper box that hides the lines drawn into the picture
        txt.append(text("disclosure", chr(10).join(pic.DISCLOSURE), pic.AT["end"] + 0.65, end, 0.808, 0.0222, font="poppins",
                        color="#8A867C", w=0.92, track=3))
    overlay = [{"id": "o_logo", "asset_id": s["assets"]["logo"], "start": 0.0, "end": round(pic.AT["end"] + 0.2, 2) if full else end, "full": False,
                "x": 0.5, "y": 0.062, "w": 0.25, "opacity": 1.0, "track": 2}]
    if full:
        overlay.append({"id": "o_disclosure_cover", "asset_id": s["assets"]["disclosure_cover"], "start": round(pic.AT["end"] + 0.6, 2),
                        "end": end, "full": False, "x": 0.5, "y": 0.8115, "w": round(1000 / 1080, 4), "opacity": 1.0, "track": 2})
    return {"version": 2, "video": video, "text": txt, "audio": aud, "overlay": overlay, "captions": {"enabled": False}}


def up_audio(path, key):
    p = Path(path); mime = "audio/wav" if p.suffix == ".wav" else "audio/mpeg"
    a = httpx.post(f"{BASE}/assets/audio", files={"file": (p.name, p.read_bytes(), mime)}, timeout=300).json()["data"]
    s.setdefault("audio", {})[key] = a["id"]; s.setdefault("audio_dur", {})[key] = dur(p); save_state()
    print(key, a["id"], s["audio_dur"][key])


if __name__ == "__main__":
    c = sys.argv[1]
    with httpx.Client(timeout=300) as h:
        if c == "upload-audio":
            for k, f in PICK.items():
                if k not in s.get("audio", {}): up_audio(OUT / "vo" / f, k)
        elif c == "upload-bed": up_audio(sys.argv[2], sys.argv[3])
        elif c == "upload-cover":
            p = HERE / "brand" / "disclosure_cover.png"
            d = h.post(f"{BASE}/assets", files={"file": (p.name, p.read_bytes(), "image/png")}).json()["data"]
            s.setdefault("assets", {})["disclosure_cover"] = d["id"]; save_state(); print("cover", d["id"])
        elif c == "upload-logo":
            p = HERE / "brand" / "logo.png"
            d = h.post(f"{BASE}/assets", files={"file": (p.name, p.read_bytes(), "image/png")}).json()["data"]
            s.setdefault("assets", {})["logo"] = d["id"]; save_state(); print("logo", d["id"])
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
