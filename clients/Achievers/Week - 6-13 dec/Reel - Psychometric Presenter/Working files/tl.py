"""RightStep psychometric presenter reel: builds the CAST timeline from the Omni clips (their format: one locked-off presenter,
no text, logo top-right, logo on black at the end) + one voice + the code-made bed. Run ONE at a time (state.json).
  python tl.py up-audio <file> <key>      python tl.py up-image <file> <key>
  python tl.py save sample|full <voice>   (voice: alisha | vanishree | orig = Omni's own voice)
  python tl.py render <name>"""
import json, subprocess, sys, time
from pathlib import Path
import httpx
HERE = Path(__file__).parent; ST = HERE / "state.json"; OUT = HERE / "out"
FF = "d:/My Agent/CAST/backend/venv/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v7.1.exe"
s = json.loads(ST.read_text()); BASE = f"http://localhost:3001/api/reel-lab/projects/{s['project_id']}"
def save_state(): ST.write_text(json.dumps(s, indent=2))

# (clip key, first 24 fps frame, length in 30 fps output frames: a multiple of 5 so nominal = real, voice key, voice start frame)
# — memory reel-export-trim-bug. cA frames 300-318 are cut out (she said "psychometric" twice); cA2 = cA from frame 319 with a
# 1.12x punch-in (out/cA_tail_punch.mp4), so the jump cut reads as intentional.
SEGS = {"sample": [("cA", 0, 375, "A", 0), ("cA2", 0, 50, "A", 319)],
        "full": [("cA", 0, 375, "A", 0), ("cA2", 0, 50, "A", 319),
                 ("cB", 8, 440, "B", 8),          # B from its look-up (0.33 s) to its last frame; "...samajhta hai" ends 14.96 s
                 ("cC", 0, 415, "C", 0)]}         # C speech ends ~13.4 s; ends on frame 332 (smile), then the card
CARD_FRAMES = 90                      # 3.0 s logo end card
LOGO = dict(x=0.875, y=0.088, w=0.22, opacity=1.0)      # approved RightStep placement (visible ~0.2 wide)
MUSIC_VOL = 0.13


def dur(p):
    out = subprocess.run([FF, "-i", str(p)], capture_output=True, text=True).stderr
    h, m, sec = out.split("Duration: ")[1].split(",")[0].split(":"); return round(int(h) * 3600 + int(m) * 60 + float(sec), 3)


def build(kind, voice):
    video, audio, t = [], [], 0.0
    for i, (clip, f0, n, vclip, vf0) in enumerate(SEGS[kind]):
        k = 4 * n // 5; tin = int(f0 / 24 * 1000) / 1000; length = round(k / 24 + 0.001, 3)
        orig = voice == "orig"
        video.append({"id": f"v{i}_{clip}", "clip_id": s["clips"][clip], "trim_in": tin, "trim_out": round(tin + length, 3),
                      "volume": 1.0 if orig else 0.0, "muted": not orig, "transition": {"type": "cut", "duration": 0}})
        if not orig:
            key = f"s{vclip}_{voice}"; a_in = vf0 / 24
            audio.append({"id": f"a{i}_{key}", "asset_id": s["audio"][key], "start": round(t, 4), "trim_in": round(a_in, 4),
                          "trim_out": round(min(a_in + n / 30, s["audio_dur"][key]), 4), "volume": 1.0, "fade_in": 0.0, "fade_out": 0.0})
        t += n / 30
    talk_end = t
    video.append({"id": "v_card", "asset_id": s["assets"]["endcard"], "trim_in": 0.0, "trim_out": round((CARD_FRAMES + 0.75) / 30, 3),
                  "transition": {"type": "crossfade", "duration": 0.4}})
    t += CARD_FRAMES / 30
    audio.append({"id": "a_bed", "asset_id": s["audio"][f"bed_{kind}"], "start": 0.0, "trim_in": 0.0, "trim_out": round(min(t, s["audio_dur"][f"bed_{kind}"]), 3),
                  "volume": MUSIC_VOL, "fade_in": 0.5, "fade_out": 1.0})
    overlay = [{"id": "o_logo", "asset_id": s["assets"]["logo"], "start": 0.0, "end": round(talk_end, 3), "full": False,
                "x": LOGO["x"], "y": LOGO["y"], "w": LOGO["w"], "opacity": LOGO["opacity"], "track": 0}]
    return {"version": 2, "video": video, "text": [], "audio": audio, "overlay": overlay, "captions": {"enabled": False}}, t, talk_end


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
        elif c == "save":
            tl, total, _ = build(sys.argv[2], sys.argv[3])
            r = h.put(f"{BASE}/timeline", json={"timeline": tl})
            print(r.status_code, total, r.json()["data"].get("duration_seconds") if r.status_code == 200 else r.text[:400])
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
