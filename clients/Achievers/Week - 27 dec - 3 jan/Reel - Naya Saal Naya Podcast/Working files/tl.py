"""Achievers Studio "Naya Saal, Naya Podcast" (22 Dec 2026, copied from Booking Itni Aasaan v2): CAST timeline straight from the Omni clips,
the speech-to-speech voice under each shot, low music, the Achievers.Studio logo top-left and the colour Prometrix "P" as editor overlays
(delete an overlay in the editor and re-export to remove it). Run ONE at a time (state.json).
  python tl.py up-audio <file> <key>      python tl.py up-image <file> <key>
  python tl.py up-clip <mp4> <key>        (a locally made clip, e.g. the end card)
  python tl.py save sample|full
  export (this machine's ffmpeg 9 breaks CAST's own render): <CAST venv python> cast_export.py <project_id> out/<name>.mp4"""
import json, subprocess, sys, time
from pathlib import Path
import httpx
HERE = Path(__file__).parent; ST = HERE / "state.json"; OUT = HERE / "out"
from cast_paths import FFMPEG as FF
s = json.loads(ST.read_text()); BASE = f"http://localhost:3001/api/reel-lab/projects/{s['project_id']}"
def save_state(): ST.write_text(json.dumps(s, indent=2))

# (clip, voice, video first 24 fps frame, 30 fps frames (multiple of 5), transition into it, voice starts at this in-clip second, voice may run past the cut)
# speech (silencedetect): cA 0.65-4.04, cB 0.70-6.15, cC 0.30-4.58, cD2 1.05-5.66, cE 0.75-6.52, cF 0.61-4.31, cG 0.10-7.74 s (namaste from ~7.0)
# Voice starts were checked so no two voices overlap through a transition (C->D, D->E).
SHOTS = {"sample": [("cA", "sA", 10, 125, ("cut", 0), 0.417, 0),
                    ("cB", "sB", 10, 180, ("crossfade", 0.3), 0.60, 0)],
         "full": [("cA", "sA", 10, 125, ("cut", 0), 0.417, 0),
                  ("cB", "sB", 10, 180, ("crossfade", 0.3), 0.60, 0),
                  ("cC", "sC", 4, 140, ("cut", 0), 0.167, 0),
                  ("cD2", "sD", 19, 150, ("slide_left", 0.3), 0.90, 0),
                  ("cE", "sE", 12, 185, ("slide_left", 0.3), 0.70, 0),
                  ("cF", "sF", 12, 130, ("cut", 0), 0.50, 0),
                  ("cG", "sG", 0, 235, ("cut", 0), 0.0, 0)]}   # cG uses 24 fps frames 0-187; the end card starts on frame 188
MUSIC_KEY, MUSIC_VOL = "music", 0.16
WATERMARK = dict(x=0.923, y=0.9635, w=0.060, opacity=0.8)     # colour Prometrix P
LOGO = dict(x=0.27, y=0.075, w=0.46, opacity=1.0)              # tight-cropped website wordmark, clear of the Reels top bar
ENDCARD_FRAMES = 135


def dur(p):
    out = subprocess.run([FF, "-i", str(p)], capture_output=True, text=True).stderr
    h, m, sec = out.split("Duration: ")[1].split(",")[0].split(":"); return round(int(h) * 3600 + int(m) * 60 + float(sec), 3)


# v2 (teammate, 22 Dec): "change the voice, make it energetic": the same cut with Sia (ElevenLabs library, "Excited & Enthusiastic Creator")
# by speech-to-speech at stability 0.3 / style 0.5 (voice keys vA-vG), music a little higher.
VOICE_SETS = {"full": "s", "v2": "v"}
MUSIC_VOLS = {"v2": 0.20}


def build(kind):
    video, audio, t = [], [], 0.0
    prefix = VOICE_SETS.get(kind, "s"); shots = SHOTS["full" if kind in VOICE_SETS else kind]
    for clip, voice, f0, n, (tr, td), a0, over in shots:
        voice = prefix + voice[1:] if voice else voice
        start = t - td; tin = int(f0 / 24 * 1000) / 1000
        video.append({"id": f"v_{clip}", "clip_id": s["clips"][clip], "trim_in": tin, "trim_out": round(tin + n / 30, 3),
                      "volume": 0.0, "muted": True, "transition": {"type": tr, "duration": td}})
        if voice:
            audio.append({"id": f"a_{voice}", "asset_id": s["audio"][voice], "start": round(start + a0 - f0 / 24, 4), "trim_in": round(a0, 4),
                          "trim_out": round(min(f0 / 24 + n / 30 + over, s["audio_dur"][voice]), 4), "volume": 1.0, "fade_in": 0.0, "fade_out": 0.0})
        t = start + n / 30
    shots_end = t
    if kind in VOICE_SETS and "endcard" in s.get("clips_up", {}):
        video.append({"id": "v_endcard", "clip_id": s["clips_up"]["endcard"], "trim_in": 0.0, "trim_out": round(ENDCARD_FRAMES / 30, 3),
                      "volume": 0.0, "muted": True, "transition": {"type": "cut", "duration": 0}})
        t += ENDCARD_FRAMES / 30
    audio.append({"id": "a_music", "asset_id": s["audio"][MUSIC_KEY], "start": 0.0, "trim_in": 0.0, "trim_out": round(t, 3),
                  "volume": MUSIC_VOLS.get(kind, MUSIC_VOL), "fade_in": 0.3, "fade_out": 1.5})
    overlay = [{"id": "o_prometrix_wm", "asset_id": s["assets"]["watermark_color"], "start": 0.0, "end": round(t, 3), "full": True,
                "x": WATERMARK["x"], "y": WATERMARK["y"], "w": WATERMARK["w"], "opacity": WATERMARK["opacity"], "track": 0},
               {"id": "o_logo", "asset_id": s["assets"]["logo"], "start": 0.0, "end": round(shots_end, 3), "full": False,
                "x": LOGO["x"], "y": LOGO["y"], "w": LOGO["w"], "opacity": LOGO["opacity"], "track": 1}]
    print("voices start at", [a["start"] for a in audio[:-1]], "shots end", round(shots_end, 3), "total", round(t, 3), "frames", round(t * 30))
    return {"version": 2, "video": video, "text": [], "audio": audio, "overlay": overlay, "captions": {"enabled": False}}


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
            p = Path(sys.argv[2]); d = h.post(f"{BASE}/clips/upload", files={"file": (p.name, p.read_bytes(), "video/mp4")}).json()["data"]
            s.setdefault("clips_up", {})[sys.argv[3]] = d["id"]; save_state(); print(sys.argv[3], d["id"], d.get("duration_seconds"))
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
