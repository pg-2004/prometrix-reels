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
    ("p_q1s_hd", "p_q1s", "C", 13, 220, [(1.0, 3.79, "Doctor, log peshaab ki dikkat ko aksar taal dete hain."), (4.57, 7.44, "Aisa kaun sa sign hai, jise kabhi ignore nahi karna chahiye?")]),
    ("d_blood1_hd", "d_blood1", "B", 12, 220, [(0.9, 1.73, "Peshaab mein khoon."), (2.26, 3.36, "Chahe ek hi baar dikhe,"), (3.87, 4.82, "ya dard na ho,"), (5.4, 7.33, "tab bhi der mat kijiye, jaanch karwaiye.")]),
    ("p_listen1s_hd", None, "C", 40, 45, []),
    ("d_blood2_hd", "d_blood2", "B", 12, 270, [(0.77, 4.35, "Zyadatar baar wajah chhoti hoti hai, jaise infection ya pathri."), (5.2, 6.03, "Par kabhi kabhi yeh bladder"), (6.41, 9.05, "ya kidney ki gaanth ka sign hota hai.")]),
    # sample 3 (50 to 112 s): end of topic 1, start of topic 2 (PSA). 7th item = where the voice starts in the clip (a cutaway keeps the doctor's voice)
    ("p_q2s_hd", "p_q2s", "C", 7, 130, [(0.7, 1.78, "Aur agar dard na ho,"), (2.32, 4.11, "tab toh log aur bhi lapravah ho jaate honge?")]),
    ("d_smoke_hd", "d_smoke", "B", 19, 230, [(1.2, 3.76, "Aksar shuru mein koi aur takleef hoti hi nahi."), (4.78, 6.55, "Aur smoking bladder ke cancer ka"), (6.55, 7.93, "sabse bada risk factor hai.")]),
    ("p_q3s_hd", "p_q3s", "C", 12, 55, [(0.9, 1.83, "Toh karna kya chahiye?")]),
    ("d_tests_hd", "d_tests", "B", 13, 75, [(0.99, 2.85, "Pehle urine ki jaanch aur ultrasound.")]),
    ("p_listen2s_hd", "d_tests", "C", 0, 150, [(3.52, 5.79, "Phir zaroorat ho toh CT ya cystoscopy."), (6.35, 7.64, "Pehle jaanch, phir ilaaj.")], 3.04),
    ("p_psas_hd", "p_psas", "C", 5, 170, [(0.65, 3.02, "Doctor, PSA ka naam bahut sunte hain."), (3.58, 5.58, "Yeh hota kya hai, aur kise karwana chahiye?")]),
    ("d_psa1_hd", "d_psa1", "B", 8, 200, [(0.8, 2.99, "PSA ek simple blood test hai,"), (3.8, 6.61, "jo prostate se banne wale ek protein ko naapta hai.")]),
    ("d_psa2_hd", "d_psa2", "B", 12, 270, [(0.95, 3.65, "Aam taur par 45 se 50 saal ke beech"), (3.7, 5.81, "iske baare mein doctor se baat karni chahiye."), (6.63, 9.14, "Parivaar mein prostate cancer ho, toh aur pehle.")]),
    ("p_psa2s_hd", "p_psa2s", "C", 11, 105, [(0.9, 2.28, "Aur agar PSA zyada aaye,"), (2.8, 3.55, "toh matlab cancer?")]),
    ("d_psa3_hd", "d_psa3", "B", 4, 255, [(0.7, 2.05, "Nahi, zaroori nahi."), (2.12, 5.51, "Prostate ka badhna ya infection bhi PSA badha sakte hain."), (6.01, 8.24, "Isliye sirf ek number se kuch tay nahi hota.")]),
    ("d_psa4_hd", "d_psa4", "B", 10, 225, [(0.85, 2.98, "Phir examination aur MRI hota hai."), (3.89, 5.95, "Aur kuch mareezon mein MRI ke baad"), (6.0, 7.6, "biopsy ki zaroorat hi nahi padti.")]),
    # sample 4 (112 s on): end of PSA, enlarged prostate (BPH), start of kidney stones. Piyush is serious in every health shot (owner, 28 Dec).
    ("p_prev_hd", "p_prev", "C", 18, 80, [(1.2, 3.03, "Matlab pehle darna nahi, pehle jaanch?")]),
    ("d_prev_hd", "d_prev", "B", 22, 80, [(1.38, 3.13, "Pehle jaanch, phir faisla.")]),
    ("p_bph2_hd", "p_bph2", "C", 16, 225, [(1.1, 4.14, "Doctor, kai logon ko raat mein do-teen baar uthna padta hai,"), (4.42, 6.02, "aur peshaab ki dhaar patli ho jaati hai."), (6.5, 7.65, "Kya yeh prostate cancer hota hai?")]),
    ("d_bph1_hd", "d_bph1", "B", 8, 280, [(0.75, 2.9, "Zyadatar baar yeh BPH hota hai,"), (2.95, 5.03, "yaani umar ke saath prostate ka badhna."), (5.85, 6.89, "Yeh cancer nahi hai,"), (7.35, 9.21, "aur isse cancer ka khatra bhi nahi badhta.")]),
    ("d_bph2_hd", "d_bph2", "B", 17, 185, [(1.15, 2.97, "Par lakshan ek jaise ho sakte hain,"), (3.88, 6.48, "isliye ek baar doctor ko dikhana zaroori hai.")]),
    ("p_ilaaj_hd", "p_ilaaj", "C", 15, 60, [(1.1, 2.1, "Toh ilaaj kya hota hai?")]),
    ("d_bph3a_hd", "d_bph3a", "B", 20, 110, [(1.3, 4.0, "Zyadatar mareezon mein dawai se kaam chal jaata hai.")]),
    ("d_bph3b_hd", "d_bph3b", "B", 5, 95, [(0.65, 3.26, "Operation tab, jab dawai se faayda na ho,")]),
    ("p_listen3_hd", "d_bph3b", "C", 0, 165, [(3.71, 6.58, "ya peshaab rukne lage, baar-baar infection ho,"), (6.84, 8.42, "ya bladder mein pathri ban jaaye.")], 3.375),
    ("p_stone_hd", "p_stone", "C", 8, 140, [(0.8, 2.71, "Doctor, ab baat gurde ki pathri ki."), (3.39, 4.65, "Iska ilaaj kaise tay hota hai?")]),
    ("d_stone1_hd", "d_stone1", "B", 16, 250, [(1.1, 4.15, "Chhoti pathri kai baar paani aur dawai se nikal jaati hai."), (5.3, 8.55, "Par ilaaj pathri ke size aur jagah par tay hota hai.")]),
    # sample 5 (168 s on): end of kidney stones, robotic surgery, close, end card. *_vis clips carry the HTML cards (visual_ep2.py).
    ("d_stone2_vis", "d_stone2", "B", 10, 275, [(0.89, 2.84, "Kabhi shock wave se pathri todi jaati hai,"), (3.40, 5.40, "kabhi patli doorbeen se nikaali jaati hai,"), (6.11, 7.32, "aur badi pathri ke liye"), (7.68, 9.19, "peeth mein ek chhota cheera lagta hai.")]),
    ("p_dobara_hd", "p_dobara", "C", 5, 135, [(0.57, 3.03, "Aur pathri dobara na ho,"), (3.42, 4.22, "uske liye kya karein?")]),
    ("d_stone3_vis", "d_stone3", "B", 3, 295, [(0.54, 2.25, "Roz zyada paani piyiye,"), (2.30, 4.54, "itna ki peshaab halka peela ya saaf rahe."), (5.14, 6.07, "Namak kam khaiye."), (6.57, 8.45, "Garmi mein, ya paseena zyada aaye,"), (8.5, 9.65, "toh paani aur badhaiye.")]),
    ("p_rob_hd", "p_rob", "C", 15, 155, [(0.95, 2.33, "Aur jab surgery zaroori ho,"), (2.93, 5.44, "toh robotic aur open surgery mein kya farak hota hai?")]),
    ("d_rob1_vis", "d_rob1", "B", 16, 180, [(1.0, 2.45, "Open surgery ke muqable"), (2.45, 4.40, "robotic mein khoon kam beh sakta hai,"), (4.98, 6.23, "aur cheere chhote hote hain.")]),
    ("d_rob2_vis", "d_rob2", "B", 15, 235, [(0.91, 2.52, "Hospital mein kam rukna padta hai,"), (2.96, 4.82, "aur aam kaam par jaldi laut sakte hain."), (5.67, 8.07, "Recovery har mareez ke hisaab se alag hoti hai.")]),
    ("p_close_vis", "p_close", "C", 8, 290, [(0.59, 1.67, "Toh teen baatein yaad rakhiye."), (1.97, 3.60, "Peshaab mein khoon ko kabhi taliye mat."), (4.22, 6.32, "PSA ka sirf ek number poori kahani nahi hai."), (6.90, 9.78, "Aur pathri ho ya prostate, pehle jaanch, phir ilaaj.")]),
    ("p_thanks_hd", "p_thanks", "C", 9, 75, [(0.73, 1.32, "Dr Pradhan,"), (1.85, 2.48, "bahut shukriya.")]),
    ("d_bye_hd", "d_bye", "B", 15, 95, [(1.0, 1.72, "Thank you, Piyush."), (2.35, 3.29, "Apna khayal rakhiye.")]),
    ("endcard_ep2", None, "E", 0, 270, []),
]

CARDS = {"p_listen2s_hd": ("Jaanch ke steps", [("1   Urine ki jaanch", 0.30, 0.768, 0.3), ("2   Ultrasound", 0.5, 0.768, 0.55), ("3   CT / cystoscopy", 0.70, 0.768, 0.9)], [("zaroorat ho toh", 0.70, 0.822, 0.9)]),
         "p_listen3_hd": ("Operation kab zaroori hota hai", [("1   Dawai se faayda nahi", 0.31, 0.762, 0.3), ("2   Peshaab rukna", 0.69, 0.762, 0.5), ("3   Baar-baar infection", 0.31, 0.815, 2.0), ("4   Bladder mein pathri", 0.69, 0.815, 3.6)], [])}


def topic_of(pic):
    if pic.startswith(("p_psa", "d_psa", "p_prev", "d_prev")): return "PSA test"
    if pic.startswith(("p_bph", "d_bph", "p_ilaaj", "p_listen3")): return "Prostate growth (BPH)"
    if pic.startswith(("p_stone", "d_stone", "p_dobara")): return "Kidney stones"
    if pic.startswith(("p_rob", "d_rob")): return "Robotic surgery"
    if pic.startswith("p_close"): return "Recap"
    if pic.startswith(("p_thanks", "d_bye", "endcard")): return None
    return "Blood in urine"


def text(i, txt, a, b, x, y, em, **kw):
    d = {"id": f"t_{i}", "text": txt, "start": round(a, 2), "end": round(b, 2), "x": x, "y": y, "w": 0.5, "em": em, "font": "times", "align": "center",
         "text_align": "left", "color": "#FFFFFF", "italic": False, "shadow": True, "stroke": 0.0, "stroke_color": "#000000", "background": False,
         "bg_color": "#000000", "bg_opacity": 0.1, "track": 0}
    d.update(kw); return d


def build():
    video, aud, txt, at, t = [], [], [], [], 0.0
    for k, sh in enumerate(SHOTS):
        pic, voice, cam, f0, n, subs = sh[:6]; aoff = sh[6] if len(sh) > 6 else None
        assert n % 5 == 0; ti = int(f0 / 24 * 1000) / 1000; e = t + n / 30; at.append(t); a = aoff if aoff is not None else f0 / 24
        video.append({"id": f"v{k:02d}_{pic}", "clip_id": s["clips_up"][pic], "trim_in": ti, "trim_out": round(ti + round(e, 3) - round(t, 3), 3), "volume": 0.0, "muted": True,
                      "transition": {"type": "cut", "duration": 0}})
        if voice: aud.append({"id": f"a{k:02d}_{voice}", "asset_id": s["audio"][voice], "start": round(t, 3), "trim_in": round(a, 3), "trim_out": round(a + n / 30, 3), "volume": 0.96, "fade_in": 0.02, "fade_out": 0.06})
        for j, (x, y, w) in enumerate(subs):
            txt.append(text(f"sub{k:02d}{j}", w, t + x - a, t + y - a, 0.5, 0.965, 0.06, w=0.84, align="bottom", text_align="center", stroke=0.002, track=1))
        topic = topic_of(pic)
        left = cam != "B"
        tl = not left                                                  # normally the topic label sits opposite the AI label
        if pic.endswith("_vis"): left = tl = (cam == "B")              # the HTML card is on the doctor's right / Piyush's left: both labels go to the other side
        if k >= 4 and topic: txt.append(text(f"topic{k:02d}", "Topic: " + topic, t, e, 0.262 if tl else 0.738, 0.075, 0.03, font="poppins", text_align="left" if tl else "right", color="#4DDCF0", track=2))
        if cam != "E": txt.append(text(f"ai{k:02d}", "AI-generated video", t, e, 0.262 if left else 0.70, 0.022, 0.022, font="poppins", text_align="left" if left else "right", track=4))
        t = e
    h0, h1 = 2.9, at[1]                                                  # Piyush's name while he says his, off at the cut
    d0, d1 = at[3] + 0.45, at[4]                                             # Dr Pradhan's name once he starts to speak
    txt += [text("host", "Piyush", h0, h1, 0.79, 0.79, 0.066, w=0.4, track=2), text("host2", "Host, The Doctor Is In", h0, h1, 0.79, 0.85, 0.031, w=0.4, font="poppins", track=3),
            text("doc", "Dr Aditya Pradhan", d0, d1, 0.333, 0.79, 0.066, track=2),
            text("doc2", "MBBS, MS, DNB (Urology)", d0, d1, 0.333, 0.85, 0.028, font="poppins", track=3)]
    bar = [{"id": f"o_{n}", "asset_id": s["assets"]["name_bar"], "full": False, "start": round(a, 2), "end": round(b, 2), "x": x, "y": 0.815, "w": 0.03, "opacity": 1.0, "track": 5}
           for n, a, b, x in (("host", h0, h1, 0.582), ("doc", d0, d1, 0.075))]
    for ci, (cname, (ctitle, citems, csubs)) in enumerate(CARDS.items()):
        kc = next(i for i, x in enumerate(SHOTS) if x[0] == cname); c0 = at[kc]; c1 = at[kc + 1] if kc + 1 < len(at) else t if False else at[kc] + SHOTS[kc][4] / 30
        bar.append({"id": f"o_card{ci}", "asset_id": s["assets"]["card_bg2"], "full": False, "start": round(c0 + 0.15, 2), "end": round(c1, 2), "x": 0.5, "y": 0.76, "w": 0.70, "opacity": 1.0, "track": 5})
        rows = [(ctitle, 0.5, 0.706, 0.2, 0.030, "#4DDCF0")] + [(ln, cx, cy, ts, 0.034, "#FFFFFF") for ln, cx, cy, ts in citems] + [(ln, cx, cy, ts, 0.026, "#B8C7D6") for ln, cx, cy, ts in csubs]
        for j, (ln, cx, cy, ts, em, col) in enumerate(rows):
            txt.append(text(f"card{ci}_{j}", ln, c0 + ts, c1, cx, cy, em, w=0.30, font="poppins", text_align="center", color=col, track=7 + j))
    bar.append({"id": "o_shade", "asset_id": s["assets"]["subtitle_shade"], "full": False, "start": 2.8, "end": round(at[-1], 2), "x": 0.5, "y": 0.5, "w": 1.0, "opacity": 1.0, "track": 0})
    bar.append({"id": "o_prometrix_wm", "asset_id": s["assets"]["prometrix_P_badge"], "full": False, "start": 0.0, "end": round(t, 2), "x": 0.957, "y": 0.932, "w": 0.032, "opacity": 0.92, "track": 6})
    for n, (key, a, b, v, fi, fo) in enumerate([x for x in (("open_music", 0.0, 6.0, 0.55, 0, 0.5), ("theme8", 2.2, min(t, 2.2 + 24.3), 0.20, 0.3, 1.0), *[("room60", 59.7 * i, min(t, 59.7 * i + 60.0), 1.0, 0.3 if i else 0, 0.3) for i in range(8)]) if x[1] < t]):
        aud.append({"id": f"a_{key}_{n}", "asset_id": s["audio"][key], "start": round(a, 3), "trim_in": 0.0, "trim_out": round(b - a, 3), "volume": v, "fade_in": fi, "fade_out": fo})
    aud.append({"id": "a_endline", "asset_id": s["audio"]["p_endline"], "start": round(at[-1] + 1.2, 3), "trim_in": 0.0, "trim_out": 4.4, "volume": 0.96, "fade_in": 0.02, "fade_out": 0.1})
    print("shots start at", [round(x, 2) for x in at], "end", round(t, 3), "frames", round(t * 30))
    return {"version": 2, "video": video, "text": txt, "audio": aud, "overlay": bar, "captions": {"enabled": False}}


if __name__ == "__main__":
    c = sys.argv[1]
    s.setdefault("clips_up", {}); s.setdefault("audio", {})
    with httpx.Client(timeout=900) as h:
        if c == "up":
            for k in dict.fromkeys(x[0] for x in SHOTS):
                if k not in s["clips_up"]: d = h.post(f"{BASE}/clips/upload", files={"file": (f"{k}.mp4", (OUT / f"{k}.mp4").read_bytes(), "video/mp4")}).json()["data"]; s["clips_up"][k] = d["id"]; save_state(); print("clip", k, d["id"])
            for k in [x[1] for x in SHOTS if x[1]] + ["open_music", "theme8", "room60", "p_endline"]:
                if k not in s["audio"]: d = h.post(f"{BASE}/assets/audio", files={"file": (f"{k}.wav", (OUT / "lvl" / f"{k}.wav").read_bytes(), "audio/wav")}).json()["data"]; s["audio"][k] = d["id"]; save_state(); print("audio", k, d["id"])
            for k in ("name_bar", "subtitle_shade", "prometrix_P_badge", "card_bg2"):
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
