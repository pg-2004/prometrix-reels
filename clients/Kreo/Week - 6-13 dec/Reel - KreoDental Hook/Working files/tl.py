"""KreoDental hook 1 "Gloves on.": builds the CAST timeline (every text, the logo and the button are editor items).
  python tl.py up-audio <file> <key>   python tl.py up-image <file> <key>   python tl.py up-clip <file> <key>
  python tl.py save                    python tl.py render <name>
Run ONE at a time (state.json). Times match make.py T."""
import json, subprocess, sys, time
from pathlib import Path
import httpx
HERE = Path(__file__).parent; ST = HERE / "state.json"; OUT = HERE / "out"
FF = "d:/My Agent/CAST/backend/venv/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v7.1.exe"
s = json.loads(ST.read_text()); BASE = f"http://localhost:3001/api/reel-lab/projects/{s['project_id']}"
sys.path.insert(0, str(HERE)); from make import T  # noqa: E402
def save_state(): ST.write_text(json.dumps(s, indent=2))
NAVY = "#0F2B3D"


def dur(p):
    out = subprocess.run([FF, "-i", str(p)], capture_output=True, text=True).stderr
    h, m, sec = out.split("Duration: ")[1].split(",")[0].split(":"); return round(int(h) * 3600 + int(m) * 60 + float(sec), 3)


def clip(i, key, n, src="clips", vol=0.0):
    """n = length in 30 fps output frames (a multiple of 5); trims per memory reel-export-trim-bug"""
    k = 4 * n // 5
    return {"id": f"v_{i}", "clip_id": s[src][key], "trim_in": 0.0, "trim_out": round(k / 24 + 0.001, 3),
            "volume": vol, "muted": vol == 0.0, "transition": {"type": "cut", "duration": 0}}


def text(i, txt, a, b, y, em, **kw):
    d = {"id": f"t_{i}", "text": txt, "start": round(a, 3), "end": round(b, 3), "x": 0.5, "y": y, "w": 0.9, "em": em, "font": "times",
         "align": "center", "text_align": "center", "color": "#FFFFFF", "italic": False, "shadow": True, "stroke": 0.004,
         "stroke_color": "#0A1620", "background": False, "bg_color": "#000000", "bg_opacity": 0.0, "track": 1}
    d.update(kw); return d


def aud(i, key, at, vol=1.0, fi=0.0, fo=0.0, trim_in=0.0, trim_out=None):
    return {"id": f"a_{i}", "asset_id": s["audio"][key], "start": round(at, 3), "trim_in": trim_in,
            "trim_out": trim_out if trim_out is not None else s["audio_dur"][key], "volume": vol, "fade_in": fi, "fade_out": fo}


def build():
    E = T["end"]; STOP = T["stop"]
    video = [clip("h1", "h1", 105), clip("h2", "h2", 110, vol=0.8), clip("mont", "montage", 140, "clips_up"), clip("wave", "wave", 90, "clips_up"),
             {"id": "v_end", "asset_id": s["assets"]["endcard"], "trim_in": 0.0, "trim_out": round((135 + 0.75) / 30, 3),
              "transition": {"type": "cut", "duration": 0}}]
    m = T["mont"]; cuts = [m, m + 37 / 24, m + 62 / 24, m + 91 / 24, T["wave"]]
    plain = dict(shadow=False, stroke=0.0)
    txt = [text("gloves", "Gloves on.", 0.25, 3.40, 0.86, 0.085),
           text("type", "And you still\nhave to type?", 3.75, 7.10, 0.84, 0.085),
           text("w1", "Registration.", cuts[0] + 0.12, cuts[1], 0.86, 0.085),
           text("w2", "Case notes.", cuts[1] + 0.05, cuts[2], 0.86, 0.085),
           text("w3", "Prescriptions.", cuts[2] + 0.05, cuts[3], 0.86, 0.085),
           text("w4", "Bills.", cuts[3] + 0.05, cuts[4], 0.86, 0.085),
           text("whatif", "What if you\njust said it?", T["l4"] - 0.05, E, 0.62, 0.085, color=NAVY, **plain),
           text("name", "KreoDental", E + 0.45, STOP, 0.445, 0.06, font="poppins", color=NAVY, **plain),
           text("line", "Run your practice\nby voice.", E + 1.55, STOP, 0.56, 0.08, color=NAVY, **plain),
           text("call", "Call 90135 43543  ·  kreohealth.com", E + 2.45, STOP, 0.80, 0.037, font="poppins", color="#3E5468", **plain)]
    a = [aud("l1", "l1", T["l1"]), aud("l2", "l2", T["l2"]), aud("l3", "l3", T["l3"]), aud("l4", "l4", T["l4"]), aud("l5", "l5", T["l5"]),
         aud("bed", "bed", 0.0, 0.9, 0.0, 1.2),
         aud("clink", "clink", 0.10, 0.55), aud("clink2", "clink", 1.45, 0.35),
         aud("phone", "phone", cuts[0] + 0.02, 0.32, 0.0, 0.25), aud("typing", "typing", cuts[1], 0.9, 0.05, 0.1, trim_out=1.05),
         aud("pen", "pen", cuts[2] + 0.02, 0.6, 0.0, 0.15), aud("printer", "printer", cuts[3] + 0.02, 0.5, 0.0, 0.1, trim_out=0.85),
         aud("swell", "swell", T["wave"] - 0.30, 0.32, 0.05, 0.6)]
    overlay = [{"id": "o_logo", "asset_id": s["assets"]["logo_corner"], "start": 0.0, "end": E, "full": False,
                "x": 0.775, "y": 0.058, "w": 0.40, "opacity": 1.0, "track": 2},
               {"id": "o_button", "asset_id": s["assets"]["button"], "start": E + 2.05, "end": STOP, "full": False,
                "x": 0.5, "y": 0.70, "w": 0.70, "opacity": 1.0, "track": 2}]
    return {"version": 2, "video": video, "text": txt, "audio": a, "overlay": overlay, "captions": {"enabled": False}}


if __name__ == "__main__":
    c = sys.argv[1]
    with httpx.Client(timeout=300) as h:
        if c == "up-audio":
            p = Path(sys.argv[2]); mime = "audio/wav" if p.suffix == ".wav" else "audio/mpeg"
            d = h.post(f"{BASE}/assets/audio", files={"file": (p.name, p.read_bytes(), mime)}).json()["data"]
            s.setdefault("audio", {})[sys.argv[3]] = d["id"]; s.setdefault("audio_dur", {})[sys.argv[3]] = dur(p); save_state(); print(sys.argv[3], d["id"], dur(p))
        elif c == "up-image":
            p = Path(sys.argv[2]); d = h.post(f"{BASE}/assets", files={"file": (p.name, p.read_bytes(), "image/png")}).json()["data"]
            s.setdefault("assets", {})[sys.argv[3]] = d["id"]; save_state(); print(sys.argv[3], d["id"], d.get("handle"))
        elif c == "up-clip":
            p = Path(sys.argv[2]); r = h.post(f"{BASE}/clips/upload", files={"file": (p.name, p.read_bytes(), "video/mp4")})
            d = r.json()["data"]; s.setdefault("clips_up", {})[sys.argv[3]] = d["id"]; save_state(); print(sys.argv[3], d["id"], d.get("duration_seconds"))
        elif c == "save":
            r = h.put(f"{BASE}/timeline", json={"timeline": build()})
            print(r.status_code, r.json()["data"].get("duration_seconds") if r.status_code == 200 else r.text[:600])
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
