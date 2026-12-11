"""KreoDental explainer opening: one stage clip + VO + pad + sfx in CAST (project in state.json). Run ONE at a time.
  python tl.py up-audio <file> <key>   python tl.py up-clip <file> <key>   python tl.py save   python tl.py render <name>"""
import json, subprocess, sys, time
from pathlib import Path
import httpx
HERE = Path(__file__).parent; ST = HERE / "state.json"; OUT = HERE / "out"
FF = "d:/My Agent/CAST/backend/venv/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v7.1.exe"
s = json.loads(ST.read_text()); BASE = f"http://localhost:3001/api/reel-lab/projects/{s['project_id']}"
def save_state(): ST.write_text(json.dumps(s, indent=2))
TRIM_IN = 0.033
def dur(p):
    out = subprocess.run([FF, "-i", str(p)], capture_output=True, text=True).stderr
    h, m, sec = out.split("Duration: ")[1].split(",")[0].split(":"); return round(int(h) * 3600 + int(m) * 60 + float(sec), 3)
def aud(key, at, vol=1.0, fi=0.0, fo=0.0):
    return {"id": f"a_{key}", "asset_id": s["audio"][key], "start": round(max(0, at - TRIM_IN), 3), "trim_in": 0.0,
            "trim_out": s["audio_dur"][key], "volume": vol, "fade_in": fi, "fade_out": fo}
def build():
    W = json.loads((OUT / "warp.json").read_text())
    clip_len = s["clip_dur"]["film_v4"]
    video = [{"id": "v_film", "clip_id": s["clips_up"]["film_v4"], "trim_in": TRIM_IN, "trim_out": round(clip_len - 0.033, 3),
              "volume": 0.0, "muted": True, "transition": {"type": "cut", "duration": 0.1}}]
    a = [aud(k, at) for k, at in W["vo"]]
    a += [aud("pad_v4", 0.0, 0.35, 0.0, 1.5)]  # user's v1 edit: no sfx track, music at 0.35
    overlay = [{"id": "o_watermark", "asset_id": s["assets"]["p_watermark"], "start": 0.0, "end": W["end"], "full": True,
                "x": 0.957, "y": 0.935, "w": 0.034, "opacity": 0.8, "track": 0}]
    return {"version": 2, "video": video, "text": [], "audio": a, "overlay": overlay, "captions": {"enabled": False}}


if __name__ == "__main__":
    c = sys.argv[1]
    with httpx.Client(timeout=600) as h:
        if c == "up-audio":
            p = Path(sys.argv[2]); mime = "audio/wav" if p.suffix == ".wav" else "audio/mpeg"
            r = h.post(f"{BASE}/assets/audio", files={"file": (p.name, p.read_bytes(), mime)}); d = r.json()["data"]
            s.setdefault("audio", {})[sys.argv[3]] = d["id"]; s.setdefault("audio_dur", {})[sys.argv[3]] = dur(p); save_state(); print(sys.argv[3], d["id"], dur(p))
        elif c == "up-image":
            p = Path(sys.argv[2]); d = h.post(f"{BASE}/assets", files={"file": (p.name, p.read_bytes(), "image/png")}).json()["data"]
            s.setdefault("assets", {})[sys.argv[3]] = d["id"]; save_state(); print(sys.argv[3], d["id"], d.get("handle"))
        elif c == "up-clip":
            p = Path(sys.argv[2]); r = h.post(f"{BASE}/clips/upload", files={"file": (p.name, p.read_bytes(), "video/mp4")})
            d = r.json()["data"]; s.setdefault("clips_up", {})[sys.argv[3]] = d["id"]; s.setdefault("clip_dur", {})[sys.argv[3]] = dur(p)
            save_state(); print(sys.argv[3], d["id"], d.get("duration_seconds"), dur(p))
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
