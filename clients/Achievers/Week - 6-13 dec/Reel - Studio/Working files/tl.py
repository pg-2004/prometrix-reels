"""Builds the Achievers Studio opening in CAST (picture = one exact clip from assemble.py, sound = one mix from mix.py,
subtitles = editable text items) and exports it. Run ONE at a time (state.json).
  python tl.py upload <narr>        -> uploads out/picture_<narr>.mp4 and out/mix_<narr>.wav
  python tl.py save <narr>          -> writes the timeline
  python tl.py render <name>        -> exports, saves out/<name>.mp4"""
import json, subprocess, sys, time
from pathlib import Path
import httpx
HERE = Path(__file__).parent; ST = HERE / "state.json"; OUT = HERE / "out"
FF = "d:/My Agent/CAST/backend/venv/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v7.1.exe"
s = json.loads(ST.read_text()); BASE = f"http://localhost:3001/api/reel-lab/projects/{s['project_id']}"
def save_state(): ST.write_text(json.dumps(s, indent=2))
WHITE, YELLOW = "#FFFFFF", "#FFD400"


def frames(p):
    out = subprocess.run([FF, "-i", str(p), "-map", "0:v:0", "-c", "copy", "-f", "null", "-"], capture_output=True, text=True).stderr
    return int(out.split("frame=")[-1].split()[0])


def text(i, txt, a, b, y, em, **kw):
    d = {"id": f"t_{i}", "text": txt, "start": round(a, 3), "end": round(b, 3), "x": 0.5, "y": y, "w": 0.92, "em": em, "font": "times",
         "align": "bottom", "text_align": "center", "color": WHITE, "italic": False, "shadow": True, "stroke": 0.004,
         "stroke_color": "#000000", "background": False, "bg_color": "#000000", "bg_opacity": 0.0, "track": 0}
    d.update(kw); return d


def say(i, hi, en, a, b, y=0.872, em=0.06, em_en=0.048):
    """A Hinglish line in white serif, its English in yellow just under it (Hindi grows up from y, English down from y+0.01)."""
    out = [text(f"{i}_hi", hi, a, b, y, em)]
    if en: out.append(text(f"{i}_en", en, a, b, y + 0.012, em_en, align="top", color=YELLOW))
    return out


def build(narr):
    p = json.loads((OUT / f"plan_{narr}.json").read_text()); L = p["lmc_words"]
    n = s["picture_frames"][narr]; end = round(n / 30, 3)
    video = [{"id": "v_pic", "clip_id": s["clips_up"][f"picture_{narr}"], "trim_in": 0.0, "trim_out": round(n / 30 + 0.001, 3), "volume": 0.0,
              "muted": True, "transition": {"type": "cut", "duration": 0}}]
    aud = [{"id": "a_mix", "asset_id": s["audio"][f"mix_{narr}"], "start": 0.0, "trim_in": 0.0, "trim_out": end, "volume": 1.0,
            "fade_in": 0.0, "fade_out": 0.0}]
    txt = []
    # hook: the home podcaster (voice from 0.20 s: speech 0.24-1.96, 2.32-3.68, 4.08-), then the whistle
    txt += say("c1", "Hello doston, kaise ho aap sab?", "Hi friends, how is everyone?", 0.24, 2.10)
    txt += say("c2", "Welcome back to my podcast!\nAaj hum baat karenge—", "Today we are going to talk about—", 2.30, p["whistle"])
    txt.append(text("sfx", "[ pressure cooker whistle ]", p["whistle"] + 0.03, p["black"], 0.905, 0.05, italic=True, color=YELLOW))
    # black: the turn, centred
    txt += say("home", "Ghar ka podcast…\naisa hi sunayi deta hai.", "This is how a home podcast sounds.", 6.38, p["click"] - 0.05, y=0.50, em=0.078, em_en=0.056)
    # the studio powers on
    txt += say("studio", "Ab record kijiye…\nAchievers Studio mein.", "Now record at Achievers Studio.", 9.46, p["soft"] - 0.12)
    txt.append(text("l1", "Lights on…", L["lights"], p["cut_mic"], 0.93, 0.068))
    txt.append(text("l2", "Mic ready…", p["cut_mic"], p["cut_cam"], 0.93, 0.068, stroke=0.006))
    F = p.get("full") or {}
    txt.append(text("l3", "Aur camera… rolling!", p["cut_cam"], F["button"] - 0.05 if F else end, 0.93, 0.068))
    if F:                                                              # the full reel: button, packages, promise, CTA
        k = F["pk"]
        txt += say("btn", "Aur haan…\nyahan cooker ki koi seeti nahi.", "And yes… no cooker whistles here.", F["cooker_vo"], F["packages"] - 0.10)
        txt += say("p1", "Silver package, only ₹999\nek ghante ke liye.", "Silver package: only ₹999 for one hour.", F["pk_vo"], k["gold"] - 0.05)
        txt += say("p2", "Gold package mein\nHollyland collar mic.", "Gold comes with Hollyland collar mics.", k["gold"] - 0.05, k["plat"] - 0.05)
        txt += say("p3", "And Platinum mein camera bhi.", "And Platinum includes a camera too.", k["plat"] - 0.05, F["promise"] - 0.05)
        txt += say("pr", "Setup humara.\nKahaani aapki.", "Our setup. Your story.", F["promise_vo"], F["endcard"] - 0.66)
        txt += say("cta", "Achievers Studio, Ramprastha.\nAaj hi apna slot book kijiye.", "Book your slot today.", F["cta_vo"], end)
    return {"version": 2, "video": video, "text": txt, "audio": aud, "overlay": [], "captions": {"enabled": False}}


if __name__ == "__main__":
    c = sys.argv[1]
    with httpx.Client(timeout=900) as h:
        if c == "upload":
            narr = sys.argv[2]; pic = OUT / f"picture_{narr}.mp4"
            d = h.post(f"{BASE}/clips/upload", files={"file": (pic.name, pic.read_bytes(), "video/mp4")}).json()["data"]
            s.setdefault("clips_up", {})[f"picture_{narr}"] = d["id"]; s.setdefault("picture_frames", {})[narr] = frames(pic)
            a = h.post(f"{BASE}/assets/audio", files={"file": (f"mix_{narr}.wav", (OUT / f"mix_{narr}.wav").read_bytes(), "audio/wav")}).json()["data"]
            s.setdefault("audio", {})[f"mix_{narr}"] = a["id"]; save_state(); print("clip", d["id"], d.get("duration_seconds"), "frames", s["picture_frames"][narr], "audio", a["id"])
        elif c == "save":
            r = h.put(f"{BASE}/timeline", json={"timeline": build(sys.argv[2])})
            print(r.status_code, r.json()["data"].get("duration_seconds") if r.status_code == 200 else r.text[:600])
        elif c == "render":
            print(h.post(f"{BASE}/render", json={"quality": "1080p"}).status_code); t0 = time.time()
            while True:
                time.sleep(5)
                try: d = h.get(f"{BASE}/render").json()["data"]
                except httpx.HTTPError: continue
                if d.get("status") in ("done", "failed"):
                    print(int(time.time() - t0), d.get("status"), d.get("duration_seconds"), d.get("error"))
                    if d.get("final_video_url"): (OUT / f"{sys.argv[2]}.mp4").write_bytes(httpx.get(d["final_video_url"], timeout=300).content)
                    break
