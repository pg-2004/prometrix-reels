"""Jaladhaara Survey Booking reel: upload the rendered animation, place the 11 narration lines on their marks, add the bed, export.
  python tl.py upload | save | render [name]"""
import json, sys, time, httpx
from pathlib import Path
from timeline import START, END
HERE = Path(__file__).parent
s = json.loads((HERE / "state.json").read_text())
PICK = json.loads((HERE / "vo_pick.json").read_text(encoding="utf-8"))
BASE = f"http://localhost:3001/api/reel-lab/projects/{s['project_id']}"
FPS, F0 = 30, 1
SHIFT = F0 / FPS

def save_state(): (HERE / "state.json").write_text(json.dumps(s, indent=2))

def upload(c):
    p = HERE / "out" / "survey_anim.mp4"
    d = c.post(f"{BASE}/clips/upload", files={"file": (p.name, p.read_bytes(), "video/mp4")}, timeout=900).json()["data"]
    s["anim"] = d["id"]; print("clip", d["id"], d.get("status"), d.get("duration_seconds"))
    b = HERE / "out" / "bed.wav"
    a = c.post(f"{BASE}/assets/audio", files={"file": (b.name, b.read_bytes(), "audio/wav")}, timeout=300).json()["data"]
    s["bed"] = a["id"]; print("bed", a["id"], a.get("duration_seconds")); save_state()

def build():
    frames = round(END * FPS) - 2
    video = [{"id": "v_anim", "clip_id": s["anim"], "trim_in": round(SHIFT - 0.0005, 3), "trim_out": round(SHIFT - 0.0005 + frames / FPS + 0.001, 4),
              "volume": 0.0, "muted": True, "transition": {"type": "cut", "duration": 0}}]
    total = frames / FPS
    aud = [{"id": f"vo_{k}", "asset_id": PICK[k]["id"], "start": round(START[k] - SHIFT, 3), "trim_in": 0.0,
            "trim_out": round(PICK[k]["seconds"], 3), "volume": 1.0, "fade_in": 0.0, "fade_out": 0.0} for k in START]
    aud.append({"id": "bed", "asset_id": s["bed"], "start": 0.0, "trim_in": round(SHIFT, 3), "trim_out": round(SHIFT + total, 3),
                "volume": 0.55, "fade_in": 0.0, "fade_out": 0.8})
    return {"version": 2, "video": video, "text": [], "audio": aud, "overlay": [], "captions": {"enabled": False}}, total

if __name__ == "__main__":
    with httpx.Client(timeout=180) as c:
        cmd = sys.argv[1]
        if cmd == "upload": upload(c)
        elif cmd == "save":
            tl, total = build(); r = c.put(f"{BASE}/timeline", json={"timeline": tl}); print(r.status_code, r.json()["data"].get("duration_seconds"), "nominal", round(total, 3))
        else:
            name = sys.argv[2] if len(sys.argv) > 2 else "survey_v1"
            print(c.post(f"{BASE}/render", json={"quality": "1080p"}).status_code); t0 = time.time()
            while True:
                time.sleep(6)
                try: d = c.get(f"{BASE}/render").json()["data"]
                except httpx.HTTPError: continue
                if d.get("status") in ("done", "failed"):
                    print(int(time.time() - t0), d.get("status"), d.get("duration_seconds"), d.get("error"))
                    if d.get("final_video_url"): (HERE / "out" / f"{name}.mp4").write_bytes(httpx.get(d["final_video_url"], timeout=300).content)
                    break
