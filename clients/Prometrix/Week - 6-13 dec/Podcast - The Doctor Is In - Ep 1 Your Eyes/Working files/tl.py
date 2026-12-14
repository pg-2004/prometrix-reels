"""Builds The Doctor Is In (part 1: 0 to 52 s, part 2: 52 to 112 s, part 3: 112 to 174.5 s, part 4: 174.5 to 244.5 s, the end) in CAST's editor (every clip, voice, text and music item is separate there) and exports it.
Run ONE at a time (state.json).   Order: up -> save -> render <name>
  python tl.py up             -> uploads the clips, voices, music and images that aren't in the project yet
  python tl.py save | render <name>"""
import json, sys, time
from pathlib import Path
import httpx
HERE = Path(__file__).parent; ST = HERE / "state.json"; OUT = HERE / "out"
s = json.loads(ST.read_text()); BASE = f"http://localhost:3001/api/reel-lab/projects/{s['project_id']}"
def save_state(): ST.write_text(json.dumps(s, indent=2))

# picture, voice, camera, first 24 fps frame, length in 30 fps frames (a multiple of 5: playbook/reel-export-trim-bug.md),
# the voice's own in and out when it runs past the cut, and the subtitles (source seconds)
SHOTS = [
    ("w1_open_v2", "w1_open", "A", 0, 285, None, [(2.96, 5.35, "Hello and welcome to The Doctor Is In,"), (5.4, 6.75, "a podcast by Prometrix."), (6.95, 8.5, "Main hoon Piyush.")]),
    ("p_show_hd", "p_show", "C", 12, 200, (0.5, 8.667), [(0.7, 3.0, "Is show mein hum doctors se woh sawaal poochenge,"), (3.1, 5.35, "jo aap aksar Google pe search karte hain."), (5.6, 7.1, "Aur hamare aaj ke guest hain,"), (7.2, 8.66, "Dr. Neeraj Manchanda,")]),
    ("d_thanks8_hd", None, "B", 58, 45, None, []),
    ("p_guest_hd", "p_guest", "C", 6, 190, None, [(0.4, 1.6, "The Caring Touch se,"), (1.72, 3.35, "jo ek eye specialist hain."), (3.55, 5.15, "Doctor, welcome to Prometrix,"), (5.2, 6.5, "and welcome to the show!")]),
    ("d_thanks8_hd", "d_thanks8", "B", 101, 110, None, [(4.4, 5.4, "Thank you, Piyush."), (5.7, 7.6, "Achha laga Prometrix mein aake.")]),
    ("p_joke_hd", "p_joke", "C", 17, 175, None, [(1.0, 3.0, "Doctor, ek baat bataiye."), (3.45, 4.83, "Aap mujhse baat kar rahe hain,"), (4.88, 6.45, "ya meri aankhein check kar rahe hain?")]),
    ("d_dono_hd", "d_dono", "B", 0, 135, None, [(1.68, 2.45, "Dono!"), (2.82, 4.35, "Aadat hai, kya karein.")]),
    ("p_blink_hd", "p_blink", "C", 6, 60, (0.25, 2.36), [(0.6, 2.2, "Toh main theek se blink karun?")]),
    ("d_blink_hd", "d_blink", "B", 0, 165, None, [(0.55, 1.4, "Karte rahiye."), (1.5, 5.4, "Screen dekhte waqt log blink karna hi bhool jaate hain.")]),
    ("p_blink_hd", "p_blink", "C", 77, 140, None, [(3.33, 4.05, "Dekha?"), (4.2, 5.75, "Show abhi shuru hua hai,"), (5.95, 7.8, "aur pehli advice mil bhi gayi!")]),
    ("w_end", None, "A", 0, 55, None, []),
    # part 2: from "Waise sach hai" to the next question. The doctor's listening shot sits over Piyush's line, so that voice runs on through three cuts.
    ("p_sach_c", "p_sach", "C", 6, 170, (0.25, 11.583), [(0.8, 3.35, "Waise sach hai, poora din screen pe hi nikal jaata hai."), (3.95, 5.9, "Aur aankhon ke baare mein hum tab sochte hain,"), (5.98, 7.3, "jab kuch gadbad ho jaaye."), (8.1, 11.3, "Aapke paas log sabse zyada kya problem leke aate hain?")]),
    ("d_common_c", None, "B", 2, 45, None, []),
    ("p_sach_c", None, "C", 178, 125, None, []),
    ("d_common_c", "d_common", "B", 38, 230, None, [(1.75, 3.9, "Sabse common complaint hai, dhundhla dikhna."), (4.55, 6.8, "Kabhi wajah sirf chashme ka number hoti hai,"), (6.85, 7.85, "kabhi dry eyes,"), (8.12, 9.15, "aur kabhi cataract.")]),
    ("w_wahin_hd", ("w_wahin_d", "w_wahin_p"), "A", 22, 145, None, [(1.1, 3.8, "Isliye pehle asli wajah jaanna zaroori hai."), (4.05, 5.74, "Hmm. Toh wahin se shuru karte hain.")]),
    ("beat1_c", None, "C", 0, 25, None, []),
    ("p_number_c", "p_number", "C", 20, 170, None, [(1.05, 3.0, "Chashme ka number baar-baar badalna…"), (3.4, 6.4, "yeh normal hai, ya cataract ka sign ho sakta hai?")]),
    ("d_cat1_vis2", "d_cat1", "B", 6, 285, None, [(0.75, 2.72, "Cataract ka sign ho sakta hai."), (2.85, 4.0, "Cataract, yaani motiyabind."), (4.4, 6.85, "Aankh ke andar ek natural lens hota hai,"), (7.28, 9.45, "aur umar ke saath woh dhundhla hone lagta hai.")]),
    ("signs", "d_cat2", "V", 0, 230, (0.5, 12.0), [(0.7, 1.45, "Iske signs hain:")] + [(a, b, "*" + w) for a, b, w in ((1.5, 2.5, "Dhundhla dikhna"), (2.56, 3.66, "Tez light chubhna"), (3.7, 4.76, "Raat ko kam dikhna"), (4.84, 6.12, "Colours feeke lagna"), (6.3, 8.12, "Number baar-baar badalna"))]),
    ("d_cat2_c", None, "B", 196, 115, None, [(8.75, 9.8, "Aisa kuch lage,"), (10.1, 11.75, "toh aankhon ki jaanch karwaiye.")]),
    ("p_pakne_c", "p_pakne", "C", 6, 260, None, [(0.75, 1.45, "Achha."), (2.15, 4.82, "Har ghar mein bolte hain, motiyabind ko pehle pakne do,"), (4.9, 6.05, "phir operation karwao."), (6.38, 8.75, "Doctor, yeh sach hai ya myth?")]),
    # part 3: the voices are in LINES below, because several of them start before or after their own picture
    ("d_myth_vis", None, "B", 10, 145, None, []),
    ("p_lasik_hd", None, "C", 0, 55, None, []),                    # Piyush nods: covers "Aaj kal operation tab karte hain,", which the long take skipped
    ("d_myth_vis", None, "B", 132, 200, None, []),
    ("w_decide2_ed", None, "A", 0, 260, None, []),
    ("beat2", None, "C", 0, 25, None, []),
    ("p_lasik_hd", None, "C", 41, 150, None, []),
    ("d_lasik1_in", None, "B", 12, 50, None, []),
    ("d_list1_vis", None, "B", 0, 215, None, []),
    ("p_femto_hd", None, "C", 0, 25, None, []),
    ("d_lasik2_vis", None, "B", 12, 220, None, []),
    ("p_femto_hd", None, "C", 26, 115, None, []),
    ("femto", None, "V", 0, 415, None, []),
    # part 4: retina, the close and the end card
    ("d_kaunsa_hd", None, "B", 14, 125, None, []),
    ("beat3", None, "C", 0, 25, None, []),
    ("p_retina_hd", None, "C", 24, 265, None, []),
    ("d_retina1_vis", None, "B", 10, 185, None, []),               # the retina drawing beside him, then it fills the screen
    ("retina_full", None, "V", 0, 250, None, []),
    ("d_retina2_vis", None, "B", 14, 190, None, []),
    ("w_tabbhi_hd", None, "A", 18, 130, None, []),
    ("d_symptoms_vis", None, "B", 14, 280, None, []),
    ("p_close_vis", None, "C", 0, 265, None, []),
    ("w_thanks_hd", None, "A", 12, 130, None, []),
    ("endcard5", None, "V", 0, 255, None, []),                   # no "Reg. No."; big Prometrix logo; The Caring Touch logo (owner, 14 Dec)
]
P3 = 22                                                             # the first shot of part 3
# shot (counted from P3), seconds after that shot starts, voice, its in and out, subtitles (voice seconds)
LINES = [
    (0, 0, "d_myth", 10 / 24, 5.0, [(0.83, 2.95, "Motiyabind ko pakne dena, yeh ek myth hai."), (3.55, 4.95, "Purane zamane ki baat hai.")]),
    (1, -0.15, "d_aajkal", 1.15, 3.1, [(1.22, 3.08, "Aaj kal operation tab karte hain,")]),
    (2, 0, "d_myth", 5.5, 12.12, [(5.64, 8.05, "jab dhundhlapan roz ke kaam mein dikkat dene lage,"), (8.13, 10.35, "jaise padhna, gaadi chalana,"), (10.9, 12.12, "ya raat ko dikhna.")]),
    (3, 0.25 + 0.05, "w_decide2_d", 0.05, 5.12, [(0.1, 1.2, "Kab karna hai,"), (1.3, 5.0, "yeh jaanch ke baad doctor aur patient milke decide karte hain.")]),
    (3, 0.25 + 5.18, "w_decide2_p", 5.18, 8.41, [(5.22, 6.92, "Hmm. Ab ek aur sawaal,"), (7.02, 8.4, "jo bahut log poochhte hain.")]),
    (5, 0, "p_lasik", 41 / 24, 6.7, [(1.96, 3.0, "Chashma hatana hai."), (3.4, 6.25, "Toh kya LASIK koi bhi karwa sakta hai?")]),
    (6, 0, "d_lasik1_a", 0.5, 2.16, [(0.76, 2.15, "LASIK sabke liye nahi hai.")]),
    (7, 0, "d_umar", 17 / 24, 3.45, [(1.12, 3.4, "Umar kam se kam atharah saal honi chahiye.")]),
    (7, 68 / 24 + 4.005 - 97 / 24, "d_lasik1_b2", 4.005, 8.3, [(4.005, 6.0,                 # b2: the "na" of "number" put back from the take (fix_number.py)
                                                                      "Number kam se kam ek saal se stable ho."), (6.3, 8.3, "Pregnancy ya breastfeeding mein nahi karte.")]),
    (8, 25 / 30 - 0.5, "d_lasik2", 0.0, 7.78, [(0.06, 2.85, "Cornea patla ho, toh doosre options dekhte hain."), (3.42, 6.2, "Aur LASIK ke baad dry eyes ek common problem hai,"), (6.24, 7.78, "yeh pehle se pata hona chahiye.")]),
    (10, 0, "p_femto", 26 / 24, 4.9, [(1.2, 2.5, "Okay, yeh important hai."), (2.74, 4.85, "LASIK aur Femto LASIK mein farak kya hai?")]),
    (11, 0.3, "d_vis3", 0.0, 13.2, [(0.0, 2.05, "LASIK mein laser se cornea,"), (2.1, 3.9, "yaani aankh ki saamne wali layer,"), (3.93, 5.45, "ko naya shape dete hain,"), (5.54, 7.4, "taaki light sahi jagah focus ho."),
                                    (7.54, 10.1, "Uske pehle step mein blade use ho sakta hai."), (10.25, 13.2, "Femto LASIK mein woh step bhi laser se hota hai.")]),
    # part 4 (shots 12 to 22 counted from P3)
    (12, 0, "d_kaunsa", 14 / 24, 4.75, [(0.83, 2.3, "Kaunsa aapke liye sahi hai,"), (2.79, 4.52, "yeh jaanch ke baad hi pata chalta hai.")]),
    (13, 0.9 - 4 / 24, "p_retina", 0.9, 9.833, [(0.95, 2.1, "Ab retina pe aate hain,"), (2.2, 4.21, "jiske baare mein log kam baat karte hain."), (4.94, 6.27, "Agar kisi ko diabetes hai,"),
                                               (6.84, 8.92, "toh uski aankhon pe kya asar pad sakta hai?")]),
    (15, 0, "d_retina1", 10 / 24, 6.583, [(0.56, 2.35, "Retina, yaani aankh ka parda."), (3.14, 6.22, "Diabetes is parde ki blood vessels ko damage kar sakti hai.")]),
    (16, 0.3, "d_vis4", 0.0, 7.5, [(0.0, 2.24, "Isko diabetic retinopathy kehte hain."), (2.38, 3.25, "*Dhundhla dikhna,"), (3.3, 4.47, "*andhera sa lagna,"), (4.5, 5.75, "*ya kaale dhabbe"),
                                   (5.8, 7.45, "*aur lines tairti hui dikhna…")]),
    (17, 0, "d_retina2", 14 / 24, 6.917, [(0.72, 2.22, "Toh der mat kijiye, dikhaiye."), (2.74, 4.86, "Sugar aur blood pressure control mein rakhiye,"), (5.33, 6.62, "aur smoking se door rahiye.")]),
    (18, 0, "w_tabbhi_p", 18 / 24, 3.74, [(0.88, 3.62, "Aur agar abhi sab theek dikh raha ho, tab bhi?")]),
    (18, 3.76 - 18 / 24, "w_tabbhi_d", 3.76, 5.083, [(3.87, 4.54, "Haan, tab bhi.")]),
    (19, 0, "d_symptoms", 14 / 24, 9.917, [(0.75, 2.45, "Shuru mein diabetic retinopathy ke"), (2.45, 4.06, "aksar koi symptoms nahi hote."), (4.81, 5.97, "Isliye diabetes hai,"),
                                         (6.29, 7.95, "toh saal mein kam se kam ek baar"), (7.95, 9.5, "aankhon ki poori jaanch karwaiye.")]),
    (20, 0, "p_close", 0.0, 8.833, [(0.48, 1.35, "Toh yaad rakhiye."), (1.58, 3.94, "Number baar-baar badle, toh jaanch karwaiye."), (4.34, 5.97, "LASIK se pehle, poori jaanch."),
                                    (6.31, 8.55, "Aur diabetes hai, toh aankhon ko mat bhooliye.")]),
    (21, 0, "w_thanks_p", 0.5, 2.74, [(0.75, 2.6, "Dr. Neeraj, thank you so much for coming.")]),
    (21, 2.76 - 0.5, "w_thanks_d", 2.76, 4.833, [(2.92, 3.69, "Thank you, Piyush.")]),
    (22, 0.8, "p_bye", 0.0, 5.36, []),                                 # over the end card, which shows the line "Milte hain agle episode mein…"
]
SRC0 = {"signs": 0.5}                                              # the visual's first frame belongs to this second of the voice take


def text(i, txt, a, b, x, y, em, **kw):
    d = {"id": f"t_{i}", "text": txt, "start": round(a, 2), "end": round(b, 2), "x": x, "y": y, "w": 0.5, "em": em, "font": "times", "align": "center",
         "text_align": "left", "color": "#FFFFFF", "italic": False, "shadow": True, "stroke": 0.0, "stroke_color": "#000000", "background": False,
         "bg_color": "#000000", "bg_opacity": 0.1, "track": 0}
    d.update(kw); return d


def build():
    video, aud, txt, at, t = [], [], [], [], 0.0
    for k, (pic, voice, cam, f0, n, span, subs) in enumerate(SHOTS):
        assert n % 5 == 0; ti = int(f0 / 24 * 1000) / 1000; e = t + n / 30; at.append(t); s0 = SRC0.get(pic, f0 / 24)
        video.append({"id": f"v{k:02d}_{pic}", "clip_id": s["clips_up"][pic], "trim_in": ti, "trim_out": round(ti + round(e, 3) - round(t, 3), 3), "volume": 0.0, "muted": True, "transition": {"type": "cut", "duration": 0}})
        for v in ((voice,) if isinstance(voice, str) else voice or ()):
            a, b = span or (s0, s0 + n / 30)
            aud.append({"id": f"a{k:02d}_{v}", "asset_id": s["audio"][v], "start": round(t, 3), "trim_in": round(a, 3), "trim_out": round(b, 3), "volume": 0.96, "fade_in": 0.02, "fade_out": 0.06})
        for j, (a, b, w) in enumerate(subs):                       # a * marks a sign on the full-screen visual: bigger
            txt.append(text(f"sub{k:02d}{j}", w.lstrip("*"), t + a - s0, t + b - s0, 0.5, 0.95 if w[0] == "*" else 0.965, 0.1 if w[0] == "*" else 0.06, w=0.84, align="bottom", text_align="center", stroke=0.002, track=1))
        left = cam != "B" and pic not in ("p_close_vis", "endcard5")                 # on the doctor's camera the lamp is top left, so the label goes right; so does it over the left checklist
        txt.append(text(f"ai{k:02d}", "AI-generated video", t, e, 0.262 if left else 0.738, 0.022, 0.022, font="poppins", text_align="left" if left else "right", track=4))
        t = e
    for k, (i, off, v, a, b, subs) in enumerate(LINES):
        t0 = at[P3 + i] + off
        aud.append({"id": f"a3_{k:02d}_{v}", "asset_id": s["audio"][v], "start": round(t0, 3), "trim_in": round(a, 3), "trim_out": round(b, 3), "volume": 0.96, "fade_in": 0.02, "fade_out": 0.06})
        for j, (x, y, w) in enumerate(subs):                   # a * marks a big line on a full-screen visual
            txt.append(text(f"sub3_{k:02d}{j}", w.lstrip("*"), t0 + x - a, t0 + y - a, 0.5, 0.95 if w[0] == "*" else 0.965, 0.1 if w[0] == "*" else 0.06, w=0.84, align="bottom", text_align="center", stroke=0.002, track=1))
    h, he, d = 7.2, 215 / 24, at[4] + 0.25                          # the names: Piyush as he says his (off before the wide), the doctor when he first speaks
    txt += [text("host", "Piyush", h, he, 0.79, 0.79, 0.066, w=0.4, track=2), text("host2", "Host, The Doctor Is In", h, he, 0.79, 0.85, 0.031, w=0.4, font="poppins", track=3),
            text("doc", "Dr. Neeraj Manchanda", d, at[5], 0.333, 0.79, 0.066, track=2), text("doc2", "MBBS, DO, DNB (Ophthalmology)", d, at[5], 0.333, 0.85, 0.031, font="poppins", track=3)]
    bar = [{"id": f"o_{n}", "asset_id": s["assets"]["name_bar"], "full": False, "start": round(a, 2), "end": round(b, 2), "x": x, "y": 0.815, "w": 0.03, "opacity": 1.0, "track": 5} for n, a, b, x in (("host", h, he, 0.582), ("doc", d, at[5], 0.075))]
    bar.append({"id": "o_shade", "asset_id": s["assets"]["subtitle_shade"], "full": False, "start": 2.92, "end": round(at[10], 2), "x": 0.5, "y": 0.5, "w": 1.0, "opacity": 1.0, "track": 0})     # a soft shade so the subtitles read
    end, p1, p3, p4, ec = at[10], at[11], at[P3], at[P3 + 12], at[P3 + 22]                                      # the last chord of part 1 lands on its closing wide shot, which ends at p1
    q = {x[0]: at[k] for k, x in enumerate(SHOTS)}                  # where part 2's shots start
    bar.append({"id": "o_prometrix_wm", "asset_id": s["assets"]["prometrix_P_badge"], "full": False, "start": 0.0, "end": round(ec, 2),     # the house colour P (playbook/prometrix-watermark-client-reels.md) on a white badge, so it reads on the dark studio,
                "x": 0.957, "y": 0.932, "w": 0.032, "opacity": 0.92, "track": 6})                                                        # up to the end card, which carries the big logo
    bar.append({"id": "o_shade2", "asset_id": s["assets"]["subtitle_shade"], "full": False, "start": round(p1, 2), "end": round(ec, 2), "x": 0.5, "y": 0.5, "w": 1.0, "opacity": 1.0, "track": 0})
    txt.append(text("topic", "Topic: Cataract", q["p_number_c"], q["d_cat1_vis2"], 0.738, 0.034, 0.032, font="poppins", text_align="right", color="#4DDCF0", track=2))
    txt.append(text("topic3", "Topic: Retina", at[P3 + 14], at[P3 + 15], 0.738, 0.034, 0.032, font="poppins", text_align="right", color="#4DDCF0", track=2))
    txt.append(text("topic2", "Topic: LASIK", at[P3 + 5], at[P3 + 6], 0.738, 0.034, 0.032, font="poppins", text_align="right", color="#4DDCF0", track=2))
    chord = q["d_cat2_c"] + 0.1                                    # the soft bed under the visual resolves as the doctor is back
    for n, (key, a, b, v, fi, fo) in enumerate((("open_music", 0.0, 6.0, 0.55, 0, 0.5), ("theme8", 2.2, 2.2 + 24.3, 0.20, 0.3, 1.0), ("outro2", end - 5.454, p1, 0.22, 0.8, 0.5), ("room60", 0.0, p1, 1.0, 0, 0),
                                 ("room60", p1, p3, 1.0, 0, 0), ("room63", p3, p4, 1.0, 0, 0), ("room72", p4, t, 1.0, 0, 0), ("beat", q["beat1_c"], q["beat1_c"] + 1.5, 0.35, 0, 0.2), ("bed5", chord - 13.636, chord + 2.3, 0.13, 0.8, 0.8),
                                 ("beat", q["beat2"], q["beat2"] + 1.5, 0.35, 0, 0.2), ("bed5", p4 - 1.5 - 13.636, p4, 0.13, 0.8, 0.6),       # the second bed sits under the LASIK drawing and resolves with it
                                 ("beat", q["beat3"], q["beat3"] + 1.5, 0.35, 0, 0.2), ("bed5", q["d_retina2_vis"] + 0.1 - 13.636, q["d_retina2_vis"] + 2.4, 0.13, 0.8, 0.8),
                                 ("outro4", ec + 6.2 - 10.909, t, 0.2, 1.0, 1.2))):    # the closing theme: its last chord lands as he finishes "…ek naye doctor ke saath"
        aud.append({"id": f"a_{key}_{n}", "asset_id": s["audio"][key], "start": round(a, 3), "trim_in": 0.0, "trim_out": round(b - a, 3), "volume": v, "fade_in": fi, "fade_out": fo})
    print("shots start at", [round(x, 2) for x in at], "end", round(t, 3), "frames", round(t * 30))
    return {"version": 2, "video": video, "text": txt, "audio": aud, "overlay": bar, "captions": {"enabled": False}}


if __name__ == "__main__":
    c = sys.argv[1]
    with httpx.Client(timeout=900) as h:
        if c == "up":
            for k in dict.fromkeys(x[0] for x in SHOTS):
                if k not in s["clips_up"]: d = h.post(f"{BASE}/clips/upload", files={"file": (f"{k}.mp4", (OUT / f"{k}.mp4").read_bytes(), "video/mp4")}).json()["data"]; s["clips_up"][k] = d["id"]; save_state(); print("clip", k, d["id"], d.get("duration_seconds"))
            for k in [v for x in SHOTS if x[1] for v in ((x[1],) if isinstance(x[1], str) else x[1])] + [x[2] for x in LINES] + ["open_music", "theme8", "outro2", "outro4", "room60", "room63", "room72", "beat", "bed5"]:
                if k not in s["audio"]: d = h.post(f"{BASE}/assets/audio", files={"file": (f"{k}.wav", (OUT / "lvl" / f"{k}.wav").read_bytes(), "audio/wav")}).json()["data"]; s["audio"][k] = d["id"]; save_state(); print("audio", k, d["id"])
            for k in ("name_bar", "subtitle_shade", "prometrix_P_color", "prometrix_P_badge"):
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
