"""Builds the Three Doors timeline in CAST and exports it.
  python tl.py upload-audio                -> uploads the picked voice takes (vo_pick.json) once
  python tl.py upload-pic <mp4> <key>      -> uploads a rendered picture as a clip
  python tl.py upload-bed <wav> <key>
  python tl.py save sample|full
  python tl.py render <name>"""
import json, sys, time
from pathlib import Path
import httpx
HERE = Path(__file__).parent; ST = HERE / "state.json"; OUT = HERE / "out"
s = json.loads(ST.read_text()); BASE = f"http://localhost:3001/api/reel-lab/projects/{s['project_id']}"
PICK = json.loads((HERE / "vo_pick.json").read_text())
def save_state(): ST.write_text(json.dumps(s, indent=2))

# where each voice file starts on the reel (seconds)
AT = {"dad": 0.30, "mom": 1.55, "dadaji": 3.75, "n1": 5.05, "n2": 7.25, "n3": 11.55, "n4": 16.75, "n5": 19.45}
VOL = {"dad": 0.85, "mom": 0.85, "dadaji": 0.85}
YEL = "#FFD400"
SUBS = [  # yellow English subtitles: (text, start, end)
    ("Take Science! Be a doctor.", 0.39, 1.62),
    ("No — Commerce. It's safe.", 1.66, 3.80),
    ("What's there in Arts?", 3.86, 5.00),
    ("After Class 10… three paths.", 5.20, 7.15),
    ("Everyone gives advice…\nbut a basis to choose by?", 7.35, 9.76),
    ("Nobody has one.", 9.78, 11.35),
    ("At RightStep Advisors,\nfirst a career assessment…", 11.85, 13.72),
    ("…then a talk with a counsellor.", 13.76, 16.70),
    ("So your stream has a basis.", 16.78, 18.70),
]


def sub(i, text, a, b):
    return {"id": f"t_s{i}", "text": text, "start": a, "end": b, "x": 0.5, "y": 0.915, "w": 0.92, "em": 0.052, "font": "times",
            "align": "center", "text_align": "center", "color": YEL, "italic": False, "shadow": True, "stroke": 0.004,
            "stroke_color": "#1A1A18", "background": False, "bg_color": "#000000", "bg_opacity": 0.0, "track": 2}


def build(kind):
    end = 11.4 if kind == "sample" else s["full_end"]
    pic = s["clips_up"]["sample_pic" if kind == "sample" else "full_pic"]
    pic_end = 11.4 if kind == "sample" else s["pic_end"]
    video = [{"id": "v_pic", "clip_id": pic, "trim_in": 0.0, "trim_out": round(pic_end + 0.001, 3), "volume": 0.0, "muted": True,
              "transition": {"type": "cut", "duration": 0}}]
    if kind == "full":
        video.append({"id": "v_end", "asset_id": s["assets"]["endcard"], "trim_in": 0.0, "trim_out": round(end - pic_end + 0.4, 3),
                      "transition": {"type": "crossfade", "duration": 0.4}})
    aud = []
    for k, t0 in AT.items():
        if t0 >= end or k not in s.get("audio", {}): continue
        aud.append({"id": f"a_{k}", "asset_id": s["audio"][k], "start": t0, "trim_in": 0.0, "trim_out": PICK[k]["dur"],
                    "volume": VOL.get(k, 1.0), "fade_in": 0.0, "fade_out": 0.0})
    aud.append({"id": "a_bed", "asset_id": s["audio"]["bed_" + kind], "start": 0.0, "trim_in": 0.0, "trim_out": end,
                "volume": 0.9, "fade_in": 0.0, "fade_out": 0.0})
    text = [sub(i, *x) for i, x in enumerate(SUBS) if x[1] < end]
    overlay = [{"id": "o_logo", "asset_id": s["assets"]["logo"], "start": 0.0, "end": min(end, 19.0), "full": False,
                "x": 0.885, "y": 0.072, "w": 0.17, "opacity": 1.0, "track": 3}]
    if kind == "full":
        aud.append({"id": "a_steps", "asset_id": s["audio"]["steps"], "start": 11.4, "trim_in": 0.0, "trim_out": 7.6,
                    "volume": 1.0, "fade_in": 0.0, "fade_out": 0.4})
        text = [t for t in text if t["start"] < 19.0]          # the end card carries its own words
        dark = "#1A1A18"
        def tx(i, txt, y, em, font="times", color=dark, **kw):
            d = {"id": f"t_e{i}", "text": txt, "start": 19.25, "end": end, "x": 0.5, "y": y, "w": 0.9, "em": em, "font": font,
                 "align": "center", "text_align": "center", "color": color, "italic": False, "shadow": False, "stroke": 0.0,
                 "stroke_color": "#000000", "background": False, "bg_color": "#000000", "bg_opacity": 0.0, "track": 1}
            d.update(kw); return d
        text += [tx(1, "Choose with a basis.", 0.535, 0.096, "times_bold"),
                 tx(2, "For Class 10 & 12 students", 0.595, 0.046),
                 tx(3, "  Book a session  ", 0.705, 0.058, "poppins", "#FFFFFF", background=True, bg_color="#5877D1", bg_opacity=1.0, w=0.62),
                 tx(4, "rightstep.edumilestones.com", 0.785, 0.044)]
        overlay.append({"id": "o_logo_end", "asset_id": s["assets"]["logo"], "start": 19.0, "end": end, "full": False,
                        "x": 0.5, "y": 0.30, "w": 0.40, "opacity": 1.0, "track": 3})
    return {"version": 2, "video": video, "text": text, "audio": aud, "overlay": overlay, "captions": {"enabled": False}}


def up_audio(path, key):
    p = Path(path); mime = "audio/wav" if p.suffix == ".wav" else "audio/mpeg"
    a = httpx.post(f"{BASE}/assets/audio", files={"file": (p.name, p.read_bytes(), mime)}, timeout=300).json()["data"]
    s.setdefault("audio", {})[key] = a["id"]; save_state(); print(key, a["id"], a.get("duration_seconds"))


if __name__ == "__main__":
    c = sys.argv[1]
    with httpx.Client(timeout=300) as h:
        if c == "upload-audio":
            for k, p in PICK.items():
                if k not in s.get("audio", {}): up_audio(HERE / "out" / "vo" / p["file"], k)
        elif c == "upload-bed": up_audio(sys.argv[2], sys.argv[3])
        elif c == "upload-pic":
            p = Path(sys.argv[2]); d = h.post(f"{BASE}/clips/upload", files={"file": (p.name, p.read_bytes(), "video/mp4")}, timeout=900).json()["data"]
            s.setdefault("clips_up", {})[sys.argv[3]] = d["id"]; save_state(); print("clip", d["id"], d.get("duration_seconds"))
        elif c == "save":
            r = h.put(f"{BASE}/timeline", json={"timeline": build(sys.argv[2])}); print(r.status_code, r.json()["data"].get("duration_seconds") if r.status_code == 200 else r.text[:400])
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
