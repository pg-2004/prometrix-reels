"""One locality -> one NEW Reel Lab project in the owner's CAST, with ALL words as CAST text items.

  python cast_run.py "<Locality>" [--render-only]

Needs (made by timeline.py + render.py): Working files/rec/texts.json and Working files/out/stage_silent.mp4.
Project: picture (muted stage render: ChatGPT recording + boxes + shapes), music (own audio item), the Prometrix
logo chip and the colour P chip (overlays, whole clip), and every word as a text item. Then a CAST export, and the
WhatsApp-safe file (Main profile, no B-frames) in the reel folder. State goes to Working files/state.json.
Run ONE locality at a time (the CAST wallet and Reel Lab are shared)."""
import json, subprocess, sys, time
from pathlib import Path
import httpx
from cohort import C, folder

HERE = Path(__file__).parent
LOC = sys.argv[1]
REEL = HERE.parent / folder(LOC)
WF = REEL / "Working files"; OUT = WF / "out"; ST = WF / "state.json"
API = "http://localhost:3001/api/reel-lab/projects"
FF = "D:/My Agent/CAST/backend/venv/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v7.1.exe"
BRAND = HERE.parent.parent.parent / "brand"
MUSIC = HERE / "music" / "music_628139.mp3"
MUSIC_VOL = C["music"]      # skin 0.25; dental 0.0625 (see cohort.py).  Originally: owner, 17 Dec 2026: "if this volume is 100 make it 25", for all videos.
# CAST's export re-normalises the whole mix to -14 LUFS, so with music as the only sound its volume slider changes
# nothing in the export (CAST-ISSUES.md). The 25 % is applied again in the final re-encode below.
s = json.loads(ST.read_text()) if ST.exists() else {}
save_state = lambda: ST.write_text(json.dumps(s, indent=2))


def dur(p):
    out = subprocess.run([FF, "-i", str(p)], capture_output=True, text=True).stderr
    h, m, sec = out.split("Duration: ")[1].split(",")[0].split(":")
    return round(int(h) * 3600 + int(m) * 60 + float(sec), 3)


def build():
    T = json.loads((WF / "rec" / "texts.json").read_text(encoding="utf-8"))
    total = round(T["frames"] / 30, 3)
    video = [{"id": "v_ai_test", "clip_id": s["clip"], "trim_in": 0.0, "trim_out": total, "volume": 0.0, "muted": True,
              "transition": {"type": "cut", "duration": 0}}]
    audio = [{"id": "a_music", "asset_id": s["music"], "start": 0.0, "trim_in": 0.0,
              "trim_out": min(total, s["music_dur"]), "volume": MUSIC_VOL, "fade_in": 0.0, "fade_out": 1.6}]
    # logo top-left, colour P watermark BOTTOM-RIGHT (owner, 17 Dec 2026): white chips so they read on navy and on white
    overlay = [{"id": "o_logo", "asset_id": s["logo"], "full": True, "start": 0, "end": total, "x": 0.215, "y": 0.034, "w": 0.37, "opacity": 1.0},
               {"id": "o_p", "asset_id": s["pmark"], "full": True, "start": 0, "end": total, "x": 0.915, "y": 0.951, "w": 0.115, "opacity": 1.0}]
    return {"version": 2, "video": video, "text": T["texts"], "audio": audio, "overlay": overlay, "captions": {"enabled": False}}


with httpx.Client(timeout=300) as h:
    if "--render-only" not in sys.argv:
        if not s.get("project_id"):       # a re-run continues the same project; it never makes a second one
            r = h.post(API, json={"title": f"Prometrix campaign \u2014 BEACON AI Test \u00b7 {C['folder']} \u00b7 {LOC}", "mode": "studio",
                                  "video_provider": "veo", "video_model": "gemini-omni-1.2-flash", "aspect_ratio": "9:16"})
            r.raise_for_status(); s["project_id"] = r.json()["data"]["id"]; save_state()
        BASE = f"{API}/{s['project_id']}"
        p = OUT / "stage_silent.mp4"
        if not s.get("clip"):
            s["clip"] = h.post(f"{BASE}/clips/upload", files={"file": (p.name, p.read_bytes(), "video/mp4")}).json()["data"]["id"]; save_state()
        if not s.get("music"):
            s["music"] = h.post(f"{BASE}/assets/audio", files={"file": (MUSIC.name, MUSIC.read_bytes(), "audio/mpeg")}).json()["data"]["id"]
            s["music_dur"] = dur(MUSIC); save_state()
        for key, f in (("logo", "prometrix_logo_chip.png"), ("pmark", "prometrix_P_chip.png")):
            if not s.get(key):
                s[key] = h.post(f"{BASE}/assets", files={"file": (f, (BRAND / f).read_bytes(), "image/png")}).json()["data"]["id"]; save_state()
        r = h.put(f"{BASE}/timeline", json={"timeline": build()})
        print("timeline", r.status_code, r.text[:300] if r.status_code != 200 else r.json()["data"].get("duration_seconds"))
        if r.status_code != 200:
            sys.exit(1)
    BASE = f"{API}/{s['project_id']}"
    print("project", f"http://localhost:3001/cast/reel-lab/{s['project_id']}")
    print("render", h.post(f"{BASE}/render", json={"quality": "1080p"}).status_code); t0 = time.time()
    while True:
        time.sleep(6)
        try:
            d = h.get(f"{BASE}/render").json()["data"]
        except httpx.HTTPError:
            continue
        if d.get("status") in ("done", "failed"):
            print(int(time.time() - t0), "s", d.get("status"), d.get("duration_seconds"), d.get("error"))
            if d.get("final_video_url"):
                (OUT / "cast_9x16.mp4").write_bytes(httpx.get(d["final_video_url"], timeout=300).content)
            break
src, name = OUT / "cast_9x16.mp4", REEL / f"AI Test v3 - {C['folder']} - {LOC} (9x16 WhatsApp).mp4"
subprocess.run([FF, "-loglevel", "error", "-y", "-i", str(src), "-c:v", "libx264", "-profile:v", "main", "-bf", "0", "-preset", "slow",
                "-crf", "19", "-maxrate", "3500k", "-bufsize", "7000k", "-pix_fmt", "yuv420p", "-af", f"volume={MUSIC_VOL}", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", str(name)], check=True)
print("wrote", name.name, round(name.stat().st_size / 1e6, 1), "MB")
