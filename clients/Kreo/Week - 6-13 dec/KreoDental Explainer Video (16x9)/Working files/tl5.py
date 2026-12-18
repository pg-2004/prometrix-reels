"""KreoDental explainer v5 (names/numbers masked): build a NEW Reel Lab project, upload, split the front-desk voice line with beeps,
render. The v4 project (state.json) is never touched. Run ONE command at a time; state is kept in state_v5.json.
  python tl5.py new                      create the project (same studio / 16:9 settings as v4)
  python tl5.py up-audio <file> <key>    python tl5.py up-image <file> <key>    python tl5.py up-clip <file> <key>
  python tl5.py save                     python tl5.py render <name>"""
import json, subprocess, sys, time
from pathlib import Path
import httpx
HERE = Path(__file__).parent; ST = HERE / "state_v5.json"; OUT = HERE / "out"
FF = "d:/My Agent/CAST/backend/venv/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v7.1.exe"
API = "http://localhost:3001/api/reel-lab"
s = json.loads(ST.read_text()) if ST.exists() else {}
def base(): return f"{API}/projects/{s['project_id']}"
def save_state(): ST.write_text(json.dumps(s, indent=2))
TRIM_IN = 0.033
MASK = json.loads((OUT / "vo_mask.json").read_text())           # from mask_vo.py: windows + speech segments, in paced-file seconds
def dur(p):
    out = subprocess.run([FF, "-i", str(p)], capture_output=True, text=True).stderr
    h, m, sec = out.split("Duration: ")[1].split(",")[0].split(":"); return round(int(h) * 3600 + int(m) * 60 + float(sec), 3)
def item(iid, key, start, a, b, vol=1.0, fi=0.0, fo=0.0):
    """an audio item playing source seconds a..b of an uploaded file, placed at timeline `start`"""
    return {"id": iid, "asset_id": s["audio"][key], "start": round(max(0, start), 3), "trim_in": round(a, 3), "trim_out": round(b, 3),
            "volume": vol, "fade_in": fi, "fade_out": fo}
def build():
    W = json.loads((OUT / "warp.json").read_text()); clip_len = s["clip_dur"]["film_v5"]
    video = [{"id": "v_film", "clip_id": s["clips_up"]["film_v5"], "trim_in": TRIM_IN, "trim_out": round(clip_len - 0.033, 3),
              "volume": 0.0, "muted": True, "transition": {"type": "cut", "duration": 0.1}}]
    a = []
    for k, at in W["vo"]:
        t0 = at - TRIM_IN; name = k[3:]                       # p3_kanika_r1_2 -> kanika_r1_2
        if name in MASK:                                      # split around the masked words, a beep in each gap
            m = MASK[name]; n = len(m["speech"])
            for i, (x, y) in enumerate(m["speech"]):
                a.append(item(f"a_{k}_s{i}", k, t0 + x, x, min(y, s["audio_dur"][k]), fi=0.005 if x > 0 else 0.0, fo=0.005 if y < m["total"] else 0.0))
            for w in m["windows"]:
                bk = f"beep_{name}_{w['label']}"
                a.append(item(f"a_{bk}", bk, t0 + w["new"][0], 0.0, s["audio_dur"][bk]))
        else:
            a.append(item(f"a_{k}", k, t0, 0.0, s["audio_dur"][k]))
    a.append(item("a_pad", "pad_v4", 0.0, 0.0, s["audio_dur"]["pad_v4"], 0.35, 0.0, 1.5))   # music at 0.35 (user's v1 edit), no sfx track
    overlay = [{"id": "o_watermark", "asset_id": s["assets"]["p_watermark"], "start": 0.0, "end": W["end"], "full": True,
                "x": 0.957, "y": 0.935, "w": 0.034, "opacity": 0.8, "track": 0}]
    return {"version": 2, "video": video, "text": [], "audio": a, "overlay": overlay, "captions": {"enabled": False}}


if __name__ == "__main__":
    c = sys.argv[1]
    with httpx.Client(timeout=600) as h:
        if c == "new":
            assert "project_id" not in s, "project already created"
            r = h.post(f"{API}/projects", json={"title": "KreoDental explainer (16:9) v5 - numbers masked", "mode": "studio", "video_provider": "veo",
                                                 "video_model": "gemini-omni-1.2-flash", "aspect_ratio": "16:9"})
            print(r.status_code, r.text[:300]); d = r.json()["data"]; s["project_id"] = d.get("id") or d["project"]["id"]; save_state(); print(s["project_id"])
        elif c == "up-audio":
            p = Path(sys.argv[2]); mime = "audio/wav" if p.suffix == ".wav" else "audio/mpeg"
            r = h.post(f"{base()}/assets/audio", files={"file": (p.name, p.read_bytes(), mime)}); d = r.json()["data"]
            s.setdefault("audio", {})[sys.argv[3]] = d["id"]; s.setdefault("audio_dur", {})[sys.argv[3]] = dur(p); save_state(); print(sys.argv[3], d["id"], dur(p))
        elif c == "up-image":
            p = Path(sys.argv[2]); d = h.post(f"{base()}/assets", files={"file": (p.name, p.read_bytes(), "image/png")}).json()["data"]
            s.setdefault("assets", {})[sys.argv[3]] = d["id"]; save_state(); print(sys.argv[3], d["id"], d.get("handle"))
        elif c == "up-clip":
            p = Path(sys.argv[2]); r = h.post(f"{base()}/clips/upload", files={"file": (p.name, p.read_bytes(), "video/mp4")})
            d = r.json()["data"]; s.setdefault("clips_up", {})[sys.argv[3]] = d["id"]; s.setdefault("clip_dur", {})[sys.argv[3]] = dur(p)
            save_state(); print(sys.argv[3], d["id"], d.get("duration_seconds"), dur(p))
        elif c == "save":
            tl = build(); r = h.put(f"{base()}/timeline", json={"timeline": tl})
            print(r.status_code, r.json()["data"].get("duration_seconds") if r.status_code == 200 else r.text[:600])
            (OUT / "timeline_v5.json").write_text(json.dumps(tl, indent=1))
        elif c == "render":
            print(h.post(f"{base()}/render", json={"quality": "1080p"}).status_code); t0 = time.time()
            while True:
                time.sleep(6)
                try: d = h.get(f"{base()}/render").json()["data"]
                except httpx.HTTPError: continue
                if d.get("status") in ("done", "failed"):
                    print(int(time.time() - t0), d.get("status"), d.get("duration_seconds"), d.get("error"))
                    if d.get("final_video_url"): (OUT / f"{sys.argv[2]}.mp4").write_bytes(httpx.get(d["final_video_url"], timeout=300).content)
                    break
