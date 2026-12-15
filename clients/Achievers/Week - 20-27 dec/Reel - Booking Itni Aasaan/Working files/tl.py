"""Achievers Studio "Booking itni aasaan" host reel (copied from Studio Host, 2026-12-15): builds the CAST timeline straight from the Omni clips (their style: plain cuts, no text),
the speech-to-speech voice under each shot, low music, and the colour Prometrix "P" watermark (Kreo mark) as an editor overlay
(delete the overlay in the editor and re-export to remove it). Run ONE at a time (state.json).
  python tl.py up-audio <file> <key>      python tl.py up-image <file> <key>
  python tl.py up-clip <mp4> <key>        (a locally made clip, e.g. the end card)
  python tl.py save sample|full|v2        python tl.py render <name>"""
import json, subprocess, sys, time
from pathlib import Path
import httpx
HERE = Path(__file__).parent; ST = HERE / "state.json"; OUT = HERE / "out"
FF = "d:/My Agent/CAST/backend/venv/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v7.1.exe"
s = json.loads(ST.read_text()); BASE = f"http://localhost:3001/api/reel-lab/projects/{s['project_id']}"
def save_state(): ST.write_text(json.dumps(s, indent=2))

# (clip key, voice key, first 24 fps frame, length in 30 fps output frames: a multiple of 5 so nominal = real)
# speech (silencedetect): cA 0.60-3.83, cB 0.48-4.96, cC 0.00-3.85, cD 0.50-3.56, cE 0.45-6.81 s
SHOTS = {"sample": [("cA", "sA", 10, 105), ("cB", "sB", 8, 145)],
         "full": [("cA", "sA", 10, 105), ("cB", "sB", 8, 145), ("cC", "sC", 0, 115, 0.06), ("cD", "sD", 8, 115), ("cE", "sE", 8, 200)]}
MUSIC_KEY, MUSIC_VOL = "music", 0.16
WATERMARK = dict(x=0.923, y=0.9635, w=0.060, opacity=0.8)   # colour Prometrix P (Kreo mark), 2026-12-11; the white P was replaced


def dur(p):
    out = subprocess.run([FF, "-i", str(p)], capture_output=True, text=True).stderr
    h, m, sec = out.split("Duration: ")[1].split(",")[0].split(":"); return round(int(h) * 3600 + int(m) * 60 + float(sec), 3)


def build(kind):
    video, audio, t = [], [], 0.0
    for i, (clip, voice, f0, n, *over) in enumerate(SHOTS[kind]):      # over: seconds the voice may run past the cut
        k = 4 * n // 5; tin = int(f0 / 24 * 1000) / 1000; length = round(k / 24, 3)    # fixed CAST (2026-12-12): no +0.001, see playbook/reel-export-trim-bug.md
        video.append({"id": f"v_{clip}", "clip_id": s["clips"][clip], "trim_in": tin, "trim_out": round(tin + length, 3),
                      "volume": 0.0, "muted": True, "transition": {"type": "cut", "duration": 0}})
        a_in = f0 / 24
        audio.append({"id": f"a_{voice}", "asset_id": s["audio"][voice], "start": round(t, 4), "trim_in": round(a_in, 4),
                      "trim_out": round(min(a_in + n / 30 + (over[0] if over else 0), s["audio_dur"][voice]), 4), "volume": 1.0, "fade_in": 0.0, "fade_out": 0.0})
        t += n / 30
    audio.append({"id": "a_music", "asset_id": s["audio"][MUSIC_KEY], "start": 0.0, "trim_in": 0.0, "trim_out": round(min(t, s["audio_dur"][MUSIC_KEY]), 3),
                  "volume": MUSIC_VOL, "fade_in": 0.3, "fade_out": 1.2})
    overlay = [{"id": "o_prometrix_wm", "asset_id": s["assets"]["watermark_color"], "start": 0.0, "end": round(t, 3), "full": True,
                "x": WATERMARK["x"], "y": WATERMARK["y"], "w": WATERMARK["w"], "opacity": WATERMARK["opacity"], "track": 0}]
    return {"version": 2, "video": video, "text": [], "audio": audio, "overlay": overlay, "captions": {"enabled": False}}


# v2 (owner, 2026-12-15): brand logo top-left, short transitions, animated end card (endcard.py, uploaded as clip "endcard").
# (clip, voice, video first 24 fps frame, 30 fps frames, transition into it, voice starts at this in-clip second, voice may run past the cut)
# Each transition overlaps the item before by its length; voice starts were checked so no two voices ever overlap
# (sA ends 3.84, sB 0.47-5.00, sC 0.00-3.86, sD 0.50-3.56, sE 0.45-6.81 s in their clips).
V2 = [("cA", "sA", 10, 105, ("cut", 0), 0.417, 0),
      ("cB", "sB", 2, 160, ("crossfade", 0.3), 0.40, 0),
      ("cC", "sC", 0, 115, ("slide_left", 0.3), 0.0, 0.06),
      ("cD", "sD", 0, 130, ("slide_left", 0.3), 0.40, 0),
      ("cE", "sE", 8, 200, ("crossfade", 0.3), 0.333, 0)]
ENDCARD_FRAMES = 105
LOGO = dict(x=0.27, y=0.075, w=0.46, opacity=1.0)              # tight-cropped website wordmark, clear of the Reels top bar


def build_v2():
    video, audio, t = [], [], 0.0
    for clip, voice, f0, n, (kind, td), a0, over in V2:
        start = t - td; k = 4 * n // 5; tin = int(f0 / 24 * 1000) / 1000
        video.append({"id": f"v_{clip}", "clip_id": s["clips"][clip], "trim_in": tin, "trim_out": round(tin + round(k / 24, 3), 3),
                      "volume": 0.0, "muted": True, "transition": {"type": kind, "duration": td}})
        audio.append({"id": f"a_{voice}", "asset_id": s["audio"][voice], "start": round(start + a0 - f0 / 24, 4), "trim_in": round(a0, 4),
                      "trim_out": round(min(f0 / 24 + n / 30 + over, s["audio_dur"][voice]), 4), "volume": 1.0, "fade_in": 0.0, "fade_out": 0.0})
        t = start + n / 30
    e_end = t
    video.append({"id": "v_endcard", "clip_id": s["clips_up"]["endcard"], "trim_in": 0.0, "trim_out": round(ENDCARD_FRAMES / 30, 3),
                  "volume": 0.0, "muted": True, "transition": {"type": "cut", "duration": 0}})
    t += ENDCARD_FRAMES / 30
    audio.append({"id": "a_music", "asset_id": s["audio"][MUSIC_KEY], "start": 0.0, "trim_in": 0.0, "trim_out": round(t, 3),
                  "volume": MUSIC_VOL, "fade_in": 0.3, "fade_out": 1.5})
    overlay = [{"id": "o_prometrix_wm", "asset_id": s["assets"]["watermark_color"], "start": 0.0, "end": round(t, 3), "full": True,
                "x": WATERMARK["x"], "y": WATERMARK["y"], "w": WATERMARK["w"], "opacity": WATERMARK["opacity"], "track": 0},
               {"id": "o_logo", "asset_id": s["assets"]["logo"], "start": 0.0, "end": round(e_end, 3), "full": False,
                "x": LOGO["x"], "y": LOGO["y"], "w": LOGO["w"], "opacity": LOGO["opacity"], "track": 1}]
    print("voices start at", [round(v, 3) for v in [a["start"] for a in audio[:-1]]], "E ends", round(e_end, 3), "total", round(t, 3))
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
            r = h.put(f"{BASE}/timeline", json={"timeline": build_v2() if sys.argv[2] == "v2" else build(sys.argv[2])})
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
