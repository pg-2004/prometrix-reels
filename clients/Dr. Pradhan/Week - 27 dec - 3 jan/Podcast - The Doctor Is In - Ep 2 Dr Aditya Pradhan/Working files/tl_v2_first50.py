"""The Doctor Is In, Ep 2 (Dr Aditya Pradhan): the opening 25 s, built in CAST's editor (every clip, voice, text, music item separate) and exported.
Run ONE at a time (state.json).  python tl.py up | save | render <name>
Frame rule (playbook/reel-export-trim-bug.md): Omni clips are 24 fps; every shot is N 30-fps frames with N a multiple of 5,
trim_in = first 24-fps frame rounded down to 3 decimals."""
import json, sys, time
from pathlib import Path
import httpx
HERE = Path(__file__).parent; ST = HERE / "state.json"; OUT = HERE / "out"
s = json.loads(ST.read_text()); BASE = f"http://localhost:3001/api/reel-lab/projects/{s['project_id']}"
def save_state(): ST.write_text(json.dumps(s, indent=2))

# clip, voice, camera, first 24-fps frame, length in 30-fps frames, subtitles (clip seconds)
SHOTS = [
    ("w1_open_hd", "w1_open", "A", 0, 240, [(2.8, 5.0, "Hello aur welcome to The Doctor Is In,"), (5.1, 6.5, "a podcast by Prometrix."), (6.81, 7.55, "Main hoon Piyush.")]),
    ("p_show_hd", "p_show", "C", 12, 255, [(0.8, 3.1, "Is show mein hum doctors se woh sawaal poochte hain,"), (3.2, 5.1, "jo aap aksar Google pe search karte hain."),
                                         (5.9, 7.18, "Aur aaj hamare saath hain,"), (7.44, 8.69, "Dr. Aditya Pradhan.")]),
    ("p_welcome_hd", "p_welcome", "C", 17, 110, [(1.05, 3.95, "Doctor, Prometrix mein aapka welcome hai!")]),
    ("d_thanks_hd", "d_thanks", "B", 0, 150, [(0.59, 1.85, "Thank you, Piyush."), (2.73, 4.1, "Achha laga yahaan aake.")]),
    # sample 2 (25 to 50 s): topic 1, blood in urine
    ("p_q1_hd", "p_q1", "C", 12, 225, [(1.03, 4.08, "Doctor, log peshaab ki dikkat ko aksar taal dete hain."), (4.64, 7.41, "Aisa kaun sa sign hai, jise kabhi ignore nahi karna chahiye?")]),
    ("d_blood1_hd", "d_blood1", "B", 12, 220, [(0.9, 1.73, "Peshaab mein khoon."), (2.26, 3.36, "Chahe ek hi baar dikhe,"), (3.87, 4.82, "ya dard na ho,"), (5.4, 7.33, "tab bhi der mat kijiye, jaanch karwaiye.")]),
    ("p_listen1_hd", None, "C", 24, 45, []),
    ("d_blood2_hd", "d_blood2", "B", 12, 270, [(0.77, 4.35, "Zyadatar baar wajah chhoti hoti hai, jaise infection ya pathri."), (5.2, 6.03, "Par kabhi kabhi yeh bladder"), (6.41, 9.05, "ya kidney ki gaanth ka sign hota hai.")]),
]


def text(i, txt, a, b, x, y, em, **kw):
    d = {"id": f"t_{i}", "text": txt, "start": round(a, 2), "end": round(b, 2), "x": x, "y": y, "w": 0.5, "em": em, "font": "times", "align": "center",
         "text_align": "left", "color": "#FFFFFF", "italic": False, "shadow": True, "stroke": 0.0, "stroke_color": "#000000", "background": False,
         "bg_color": "#000000", "bg_opacity": 0.1, "track": 0}
    d.update(kw); return d


def build():
    video, aud, txt, at, t = [], [], [], [], 0.0
    for k, (pic, voice, cam, f0, n, subs) in enumerate(SHOTS):
        assert n % 5 == 0; ti = int(f0 / 24 * 1000) / 1000; e = t + n / 30; at.append(t); a = f0 / 24
        video.append({"id": f"v{k:02d}_{pic}", "clip_id": s["clips_up"][pic], "trim_in": ti, "trim_out": round(ti + round(e, 3) - round(t, 3), 3), "volume": 0.0, "muted": True,
                      "transition": {"type": "cut", "duration": 0}})
        if voice: aud.append({"id": f"a{k:02d}_{voice}", "asset_id": s["audio"][voice], "start": round(t, 3), "trim_in": round(a, 3), "trim_out": round(a + n / 30, 3), "volume": 0.96, "fade_in": 0.02, "fade_out": 0.06})
        for j, (x, y, w) in enumerate(subs):
            txt.append(text(f"sub{k:02d}{j}", w, t + x - a, t + y - a, 0.5, 0.965, 0.06, w=0.84, align="bottom", text_align="center", stroke=0.002, track=1))
        if k >= 4: txt.append(text(f"topic{k:02d}", "Topic: Blood in urine", t, e, 0.262 if cam == "B" else 0.738, 0.075, 0.03, font="poppins", text_align="left" if cam == "B" else "right", color="#4DDCF0", track=2))
        left = cam != "B"
        txt.append(text(f"ai{k:02d}", "AI-generated video", t, e, 0.262 if left else 0.70, 0.022, 0.022, font="poppins", text_align="left" if left else "right", track=4))
        t = e
    h0, h1 = 2.9, at[1]                                                  # Piyush's name while he says his, off at the cut
    d0, d1 = at[3] + 0.45, at[4]                                             # Dr Pradhan's name once he starts to speak
    txt += [text("host", "Piyush", h0, h1, 0.79, 0.79, 0.066, w=0.4, track=2), text("host2", "Host, The Doctor Is In", h0, h1, 0.79, 0.85, 0.031, w=0.4, font="poppins", track=3),
            text("doc", "Dr Aditya Pradhan", d0, d1, 0.333, 0.79, 0.066, track=2),
            text("doc2", "MBBS, MS, DNB (Urology)", d0, d1, 0.333, 0.85, 0.028, font="poppins", track=3)]
    bar = [{"id": f"o_{n}", "asset_id": s["assets"]["name_bar"], "full": False, "start": round(a, 2), "end": round(b, 2), "x": x, "y": 0.815, "w": 0.03, "opacity": 1.0, "track": 5}
           for n, a, b, x in (("host", h0, h1, 0.582), ("doc", d0, d1, 0.075))]
    bar.append({"id": "o_shade", "asset_id": s["assets"]["subtitle_shade"], "full": False, "start": 2.8, "end": round(t, 2), "x": 0.5, "y": 0.5, "w": 1.0, "opacity": 1.0, "track": 0})
    bar.append({"id": "o_prometrix_wm", "asset_id": s["assets"]["prometrix_P_badge"], "full": False, "start": 0.0, "end": round(t, 2), "x": 0.957, "y": 0.932, "w": 0.032, "opacity": 0.92, "track": 6})
    for n, (key, a, b, v, fi, fo) in enumerate((("open_music", 0.0, 6.0, 0.55, 0, 0.5), ("theme8", 2.2, min(t, 2.2 + 24.3), 0.20, 0.3, 1.0), ("room60", 0.0, min(t, 60.0), 1.0, 0, 0))):
        aud.append({"id": f"a_{key}_{n}", "asset_id": s["audio"][key], "start": round(a, 3), "trim_in": 0.0, "trim_out": round(b - a, 3), "volume": v, "fade_in": fi, "fade_out": fo})
    print("shots start at", [round(x, 2) for x in at], "end", round(t, 3), "frames", round(t * 30))
    return {"version": 2, "video": video, "text": txt, "audio": aud, "overlay": bar, "captions": {"enabled": False}}


if __name__ == "__main__":
    c = sys.argv[1]
    s.setdefault("clips_up", {}); s.setdefault("audio", {})
    with httpx.Client(timeout=900) as h:
        if c == "up":
            for k in dict.fromkeys(x[0] for x in SHOTS):
                if k not in s["clips_up"]: d = h.post(f"{BASE}/clips/upload", files={"file": (f"{k}.mp4", (OUT / f"{k}.mp4").read_bytes(), "video/mp4")}).json()["data"]; s["clips_up"][k] = d["id"]; save_state(); print("clip", k, d["id"])
            for k in [x[1] for x in SHOTS if x[1]] + ["open_music", "theme8", "room60"]:
                if k not in s["audio"]: d = h.post(f"{BASE}/assets/audio", files={"file": (f"{k}.wav", (OUT / "lvl" / f"{k}.wav").read_bytes(), "audio/wav")}).json()["data"]; s["audio"][k] = d["id"]; save_state(); print("audio", k, d["id"])
            for k in ("name_bar", "subtitle_shade", "prometrix_P_badge"):
                if k not in s["assets"]: d = h.post(f"{BASE}/assets", files={"file": (f"{k}.png", (HERE / f"frames_src/{k}.png").read_bytes(), "image/png")}).json()["data"]; s["assets"][k] = d["id"]; save_state(); print("image", k, d["id"])
        elif c == "save":
            r = h.put(f"{BASE}/timeline", json={"timeline": build()}); print(r.status_code, r.json()["data"].get("duration_seconds") if r.status_code == 200 else r.text[:700])
        elif c == "render":
            print(h.post(f"{BASE}/render", json={"quality": "1080p"}).status_code); t0 = time.time()
            while time.time() - t0 < 560:
                time.sleep(5); d = h.get(f"{BASE}/render").json()["data"]
                if d.get("status") in ("done", "failed"):
                    print(int(time.time() - t0), d["status"], d.get("duration_seconds"), d.get("error"))
                    if d.get("final_video_url"): (OUT / f"{sys.argv[2]}.mp4").write_bytes(httpx.get(d["final_video_url"], timeout=300).content)
                    break
