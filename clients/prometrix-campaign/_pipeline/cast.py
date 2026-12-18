"""Put the v2 clip into its own CAST Reel Lab project (9:16: Reel Lab has no 4:5, see CAST-ISSUES.md),
with the music as a separate audio item, render with CAST and download the export.
Run ONE at a time (state.json).

  python cast.py new                      create the project (once)
  python cast.py up-clip <mp4> <key>      upload the stage render as a clip
  python cast.py up-audio <file> <key>    upload music
  python cast.py save                     timeline: picture (muted) + music
  python cast.py render <name>            CAST export -> out/<name>.mp4
  python cast.py mux <cast_export> <silent_4x5> <name>   the two WhatsApp files in the reel folder:
                                          4:5 = stage picture + CAST's music track; 9:16 = CAST export, Main/no B-frames
"""
import json, subprocess, sys, time
from pathlib import Path
import httpx

HERE = Path(__file__).parent; ST = HERE / "state.json"; OUT = HERE / "out"
API = "http://localhost:3001/api/reel-lab/projects"
FF = "D:/My Agent/CAST/backend/venv/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v7.1.exe"
s = json.loads(ST.read_text()) if ST.exists() else {}


def save_state():
    ST.write_text(json.dumps(s, indent=2))


def dur(p):
    out = subprocess.run([FF, "-i", str(p)], capture_output=True, text=True).stderr
    h, m, sec = out.split("Duration: ")[1].split(",")[0].split(":")
    return round(int(h) * 3600 + int(m) * 60 + float(sec), 3)


FRAMES = 768                      # the stage render: 25.6 s at 30 fps
MUSIC_VOL = 1.0                   # no voice: the music is the only sound; CAST's export normalises to -14 LUFS


def build():
    t = round(FRAMES / 30, 3)
    video = [{"id": "v_ai_test", "clip_id": s["clips_up"]["v2_9x16"], "trim_in": 0.0, "trim_out": t,
              "volume": 0.0, "muted": True, "transition": {"type": "cut", "duration": 0}}]
    audio = [{"id": "a_music", "asset_id": s["audio"]["music"], "start": 0.0, "trim_in": 0.0,
              "trim_out": min(t, s["audio_dur"]["music"]), "volume": MUSIC_VOL, "fade_in": 0.0, "fade_out": 1.6}]
    return {"version": 2, "video": video, "text": [], "audio": audio, "overlay": [], "captions": {"enabled": False}}


if __name__ == "__main__":
    c = sys.argv[1]
    if c == "mux":
        cast, silent, name = (HERE / sys.argv[2]), (HERE / sys.argv[3]), sys.argv[4]
        top = HERE.parent
        subprocess.run([FF, "-loglevel", "error", "-y", "-i", str(silent), "-i", str(cast), "-map", "0:v:0", "-map", "1:a:0",
                        "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart",
                        str(top / f"{name} (4x5 WhatsApp).mp4")], check=True)
        subprocess.run([FF, "-loglevel", "error", "-y", "-i", str(cast), "-c:v", "libx264", "-profile:v", "main", "-bf", "0",
                        "-preset", "slow", "-crf", "19", "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart",
                        str(top / f"{name} (9x16 WhatsApp).mp4")], check=True)
        print("wrote", name, "(4x5 WhatsApp) and (9x16 WhatsApp)"); sys.exit()
    with httpx.Client(timeout=300) as h:
        if c == "new":
            if s.get("project_id"):
                sys.exit("state.json already has a project; not creating another")
            r = h.post(API, json={"title": "Prometrix campaign \u2014 BEACON AI Test \u00b7 Skin \u00b7 Defence Colony",
                                  "mode": "studio", "video_provider": "veo",
                                  "video_model": "gemini-omni-1.2-flash", "aspect_ratio": "9:16"})
            r.raise_for_status(); d = r.json()["data"]
            s.update(project_id=d["id"]); save_state(); print("project", d["id"], d.get("title"))
            sys.exit()
        BASE = f"{API}/{s['project_id']}"
        if c == "up-clip":
            p = Path(sys.argv[2])
            d = h.post(f"{BASE}/clips/upload", files={"file": (p.name, p.read_bytes(), "video/mp4")}).json()["data"]
            s.setdefault("clips_up", {})[sys.argv[3]] = d["id"]; save_state(); print(sys.argv[3], d["id"], d.get("duration_seconds"))
        elif c == "up-audio":
            p = Path(sys.argv[2]); mime = "audio/wav" if p.suffix == ".wav" else "audio/mpeg"
            d = h.post(f"{BASE}/assets/audio", files={"file": (p.name, p.read_bytes(), mime)}).json()["data"]
            s.setdefault("audio", {})[sys.argv[3]] = d["id"]; s.setdefault("audio_dur", {})[sys.argv[3]] = dur(p)
            save_state(); print(sys.argv[3], d["id"], dur(p))
        elif c == "save":
            r = h.put(f"{BASE}/timeline", json={"timeline": build()})
            print(r.status_code, r.json()["data"].get("duration_seconds") if r.status_code == 200 else r.text[:400])
        elif c == "render":
            print(h.post(f"{BASE}/render", json={"quality": "1080p"}).status_code); t0 = time.time()
            while True:
                time.sleep(6)
                try:
                    d = h.get(f"{BASE}/render").json()["data"]
                except httpx.HTTPError:
                    continue
                if d.get("status") in ("done", "failed"):
                    print(int(time.time() - t0), d.get("status"), d.get("duration_seconds"), d.get("error"))
                    if d.get("final_video_url"):
                        OUT.mkdir(exist_ok=True)
                        (OUT / f"{sys.argv[2]}.mp4").write_bytes(httpx.get(d["final_video_url"], timeout=300).content)
                        s.setdefault("renders", {})[sys.argv[2]] = d.get("final_video_url", "")[:200]; save_state()
                    break
