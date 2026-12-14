"""The 10 s exchange in CAST's editor: one clip, two voices, music, room tone, subtitles, names and the AI label, each its own item.
  python tl.py up | save | render <name>"""
import json, subprocess, sys, time, wave
from pathlib import Path
import httpx, numpy as np
OUT = Path("out"); ST = Path("state.json"); s = json.loads(ST.read_text()); BASE = f"http://localhost:3001/api/reel-lab/projects/{s['project_id']}"
PICK = {"host": "host_2", "doc": "doc_1"}; SR = 44100
def level(k):                                               # both men equally loud, peaks rounded off
    x = np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f"out/vo/{PICK[k]}.mp3","-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True,stdin=subprocess.DEVNULL).stdout, np.float32).astype(float)
    r = np.sqrt((x[:len(x)//441*441].reshape(-1,441)**2).mean(1)); g = 10**(-18.5/20)/np.sqrt((r[r > r.max()*.1]**2).mean()); y = x*g; y = np.where(abs(y)>.6, np.sign(y)*(.6+.25*np.tanh((abs(y)-.6)/.25)), y)
    with wave.open(f"out/lvl/{k}.wav","wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(y,-1,1)*32767).astype("<i2").tobytes())
def text(i, t, a, b, x, y, em, **kw):
    return {"id": i, "text": t, "start": a, "end": b, "x": x, "y": y, "w": .5, "em": em, "font": "times", "align": "center", "text_align": "left", "color": "#FFFFFF", "italic": False,
            "shadow": True, "stroke": 0.0, "stroke_color": "#000000", "background": False, "bg_color": "#000000", "bg_opacity": .1, "track": 0, **kw}
def build():
    sub = [(1.3, 3.2, "Doctor, welcome to Prometrix,"), (3.25, 4.75, "and welcome to the show!"), (5.4, 6.5, "Thank you, Piyush."), (6.85, 8.8, "Achha laga Prometrix mein aake.")]
    txt = [text(f"sub{n}", w, a, b, .5, .965, .062, w=.94, align="bottom", text_align="center", stroke=.002, track=1) for n, (a, b, w) in enumerate(sub)]
    txt += [text("host", "Piyush", 1.3, 4.75, .875, .79, .06, w=.22, track=2), text("host2", "Host, The Doctor Is In", 1.3, 4.75, .875, .845, .029, w=.22, font="poppins", shadow=False, track=3),
            text("doc", "Dr. Neeraj Manchanda", 5.4, 8.8, .315, .79, .06, track=2), text("doc2", "MBBS, DO, DNB (Ophthalmology)", 5.4, 8.8, .315, .845, .029, font="poppins", shadow=False, track=3),
            text("ai", "AI-generated video", 0, 10, .262, .026, .026, font="poppins", shadow=False, stroke=.0015, track=4)]
    A = s["audio"]; aud = [(("host"), 0, 4.9, 1, .02, .05), ("doc", 4.9, 5.1, 1, .02, .05), ("theme8", 0, 10, .13, .2, 1.2), ("room60", 0, 10, 1, 0, 0)]
    return {"version": 2, "video": [{"id": "v1", "clip_id": s["clips"]["talk10"], "trim_in": 0, "trim_out": 10.0, "volume": 0, "muted": True, "transition": {"type": "cut", "duration": 0}}], "text": txt,
            "audio": [{"id": f"a_{k}", "asset_id": A[k], "start": a, "trim_in": 0, "trim_out": n, "volume": v, "fade_in": i, "fade_out": o} for k, a, n, v, i, o in aud],
            "overlay": [{"id": "shade", "asset_id": s["assets"]["subtitle_shade"], "full": False, "start": 1.2, "end": 8.9, "x": .5, "y": .5, "w": 1, "opacity": .8, "track": 0},
                        {"id": "b1", "asset_id": s["assets"]["name_bar"], "full": False, "start": 1.3, "end": 4.75, "x": .75, "y": .812, "w": .028, "opacity": 1, "track": 5},
                        {"id": "b2", "asset_id": s["assets"]["name_bar"], "full": False, "start": 5.4, "end": 8.8, "x": .055, "y": .812, "w": .028, "opacity": 1, "track": 5}], "captions": {"enabled": False}}
with httpx.Client(timeout=600) as h:
    c = sys.argv[1]
    if c == "up":
        s.setdefault("audio", {})
        for k in PICK: level(k)
        for k in ("host", "doc", "theme8", "room60"): s["audio"][k] = h.post(f"{BASE}/assets/audio", files={"file": (f"{k}.wav", (OUT/"lvl"/f"{k}.wav").read_bytes(), "audio/wav")}).json()["data"]["id"]
        for k in ("name_bar", "subtitle_shade"): s["assets"][k] = h.post(f"{BASE}/assets", files={"file": (f"{k}.png", Path(f"frames/{k}.png").read_bytes(), "image/png")}).json()["data"]["id"]
        ST.write_text(json.dumps(s, indent=2)); print("uploaded")
    elif c == "save":
        r = h.put(f"{BASE}/timeline", json={"timeline": build()}); d = r.json(); print(r.status_code, d["data"].get("duration_seconds") if r.status_code == 200 else r.text[:600])
    else:
        print(h.post(f"{BASE}/render", json={"quality": "1080p"}).status_code); t0 = time.time()
        while time.time() - t0 < 400:
            time.sleep(4); d = h.get(f"{BASE}/render").json()["data"]
            if d.get("status") in ("done", "failed"):
                print(round(time.time()-t0), d["status"], d.get("duration_seconds"), d.get("error"))
                if d.get("final_video_url"): (OUT/f"{sys.argv[2]}.mp4").write_bytes(httpx.get(d["final_video_url"], timeout=300).content)
                break
