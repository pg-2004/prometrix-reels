"""Builds the Dr Pradhan "Who Holds The Controls" timeline in CAST and exports it. Run ONE at a time (state.json).
  python tl.py upload-audio            -> uploads the picked voice takes (PICK) once
  python tl.py upload-bed <wav> <key>
  python tl.py upload-pic <mp4> <key>
  python tl.py save sample|full
  python tl.py render <name>"""
import json, subprocess, sys, time
from pathlib import Path
import httpx
HERE = Path(__file__).parent; ST = HERE / "state.json"; OUT = HERE / "out"
FF = "d:/My Agent/CAST/backend/venv/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v7.1.exe"
s = json.loads(ST.read_text()); BASE = f"http://localhost:3001/api/reel-lab/projects/{s['project_id']}"
def save_state(): ST.write_text(json.dumps(s, indent=2))

PICK = {"father": "bill_father_2.mp3", "no_robot": "pradhan_no_robot_2.mp3", "view3d": "pradhan_view3d_2.mp3",
        "father3": "danish_calm_father3_2.mp3", "openings": "pradhan_openings_1.mp3", "promise": "pradhan_promise_2.mp3",
        "cancer": "pradhan_cancer_1.mp3", "cta": "pradhan_cta_1.mp3"}
NAVY, WHITE, YELLOW, INK, TEAL = "#122C40", "#FFFFFF", "#FFD400", "#1A1A18", "#0F6E6A"

# the sample: hook clip, then Dr Pradhan's real photo brought to life at the console
HOOK = 5.0                      # hook clip length used
DOC = 10.0                      # doctor clip length used
GLIDE = HOOK + 6.0              # where the camera starts moving in to his hands
AT = {"father": 0.85, "no_robot": round(GLIDE - 3.41 - 0.2, 2)}       # 'हर हरकत' starts just before the glide
SAMPLE_END = HOOK + DOC
BED_VOL = 0.16


def dur(p):
    out = subprocess.run([FF, "-i", str(p)], capture_output=True, text=True).stderr
    h, m, sec = out.split("Duration: ")[1].split(",")[0].split(":"); return round(int(h) * 3600 + int(m) * 60 + float(sec), 3)


def text(i, txt, a, b, y, em, **kw):
    d = {"id": f"t_{i}", "text": txt, "start": round(a, 2), "end": round(b, 2), "x": 0.5, "y": y, "w": 0.9, "em": em, "font": "times",
         "align": "center", "text_align": "center", "color": WHITE, "italic": False, "shadow": True, "stroke": 0.004,
         "stroke_color": "#000000", "background": False, "bg_color": "#000000", "bg_opacity": 0.0, "track": 1}
    d.update(kw); return d


def say(i, hi, en, a, b, paper=False):
    """A spoken line: the Hindi (in Latin letters) in white serif, the English in yellow under it.
    On the white-paper shots: ink-black Hindi and brand-teal English, no outline or shadow (white/yellow can't be read there)."""
    # the Hindi grows up from y 0.872 and the English down from 0.882, so a wrapped line can never run into the other
    ink = {"shadow": False, "stroke": 0.0} if paper else {}
    return [text(f"{i}_hi", hi, a, b, 0.872, 0.06, w=0.94, align="bottom", **({"color": INK} if paper else {}), **ink),
            text(f"{i}_en", en, a, b, 0.882, 0.05, w=0.94, align="top", color=TEAL if paper else YELLOW, **ink)]


def build(kind):
    end = SAMPLE_END
    video = [{"id": "v_hook", "clip_id": s["clips"]["hook"], "trim_in": 0.0, "trim_out": HOOK, "volume": 0.9, "muted": False,
              "transition": {"type": "cut", "duration": 0}},
             {"id": "v_doc", "clip_id": s["clips"]["doc_console"], "trim_in": 0.0, "trim_out": round(DOC + 0.001, 3), "volume": 0.7, "muted": False,
              "transition": {"type": "cut", "duration": 0}}]
    aud = [{"id": f"a_{k}", "asset_id": s["audio"][k], "start": t0, "trim_in": 0.0, "trim_out": s["audio_dur"][k], "volume": 1.0,
            "fade_in": 0.0, "fade_out": 0.0} for k, t0 in AT.items()]
    aud.append({"id": "a_bed", "asset_id": s["audio"]["bed_sample"], "start": 0.0, "trim_in": 0.0, "trim_out": end, "volume": BED_VOL,
                "fade_in": 0.0, "fade_out": 0.0})
    nr = AT["no_robot"]
    txt = (say("q", "Robot… operation karega?", "A robot will operate on me?", AT["father"] + 0.1, HOOK)
           + say("n1", "Nahin. Robot apne aap" + chr(10) + "kuch nahin karta…", "No. The robot does nothing on its own…", nr + 0.1, nr + 3.38)
           + say("n2", "Har harkat," + chr(10) + "surgeon ke haath se hoti hai.", "Every move comes from the surgeon's hands.", nr + 3.38, end))
    # who he is, top right on the empty wall (clear of him through the whole push-in)
    txt.append(text("name", "Dr Aditya Pradhan", HOOK + 0.4, HOOK + 5.6, 0.07, 0.072, align="top", text_align="right",
                    w=0.88, color=NAVY, shadow=False, stroke=0.0, track=2))
    txt.append(text("role", "Robotic Uro-Oncologist", HOOK + 0.6, HOOK + 5.6, 0.122, 0.04, align="top", text_align="right",
                    w=0.88, color=NAVY, shadow=False, stroke=0.0, font="poppins", track=2))
    return {"version": 2, "video": video, "text": txt, "audio": aud, "overlay": [], "captions": {"enabled": False}}


# ---- the full reel ------------------------------------------------------------------------------------
# shot starts (s): hook, doctor at the console, magnified view, rice, small openings, Dr Pradhan speaking, black, end card
# (v2: Dr Pradhan speaking on camera replaced the 'home' chai clip; his voice there is the clip's own speech turned into
#  his clone by speech-to-speech, so it is placed with the same trim as the picture and the lips stay in sync)
SHOTS = [("hook", "clip", 5.0), ("doc_console", "clip", 10.0), ("magnify", "clip", 4.0), ("rice", "clip", 3.5),
         ("dots", "up", 5.4), ("doc_speaks", "clip", 9.1), ("black", "img", 5.0), ("endcard", "up", 7.0)]
TRIM_IN = {"doc_speaks": 0.4}
XF = {"black": 0.5, "endcard": 0.5}                     # crossfades into the black card and the end card
VOL = {"hook": 0.9, "doc_console": 0.7, "magnify": 0.6, "rice": 0.7}


def starts():
    at, t = {}, 0.0
    for key, _, d in SHOTS:
        t -= XF.get(key, 0.0); at[key] = round(t, 3); t += d
    return at, round(t, 3)


def build_full():
    at, end = starts()
    video = []
    for key, kind, d in SHOTS:
        tr = {"type": "crossfade", "duration": XF[key]} if key in XF else {"type": "cut", "duration": 0}
        ti = TRIM_IN.get(key, 0.0)
        item = {"id": f"v_{key}", "trim_in": ti, "trim_out": round(ti + d + 0.001, 3), "volume": VOL.get(key, 1.0), "muted": key not in VOL,
                "transition": tr}
        if kind == "img": item["asset_id"] = s["assets"][key]; item.pop("volume"); item.pop("muted")
        else: item["clip_id"] = s["clips"][key] if kind == "clip" else s["clips_up"][key]
        video.append(item)
    V = {"father_nb": at["hook"] + 0.9, "no_robot": at["doc_console"] + 6.0 - 3.61, "view3d": at["magnify"] + 0.3,
         "openings": at["dots"] + 0.35, "cancer": at["black"] + 1.7, "cta": at["endcard"] + 0.8}
    aud = [{"id": f"a_{k}", "asset_id": s["audio"][k], "start": round(t0, 3), "trim_in": 0.0, "trim_out": s["audio_dur"][k], "volume": 1.0,
            "fade_in": 0.0, "fade_out": 0.0} for k, t0 in V.items()]
    sp = at["doc_speaks"]; ti = TRIM_IN["doc_speaks"]                  # his speech, frame-locked to the speaking clip
    aud.append({"id": "a_speaks", "asset_id": s["audio"]["speaks"], "start": sp, "trim_in": ti, "trim_out": round(ti + 9.1, 3), "volume": 1.7,
                "fade_in": 0.0, "fade_out": 0.0})
    V["promise"] = sp - ti                                               # clip time 0 on the reel (phrase times below are clip times)
    aud.append({"id": "a_bed", "asset_id": s["audio"]["bed_full"], "start": 0.0, "trim_in": 0.0, "trim_out": end, "volume": BED_VOL,
                "fade_in": 0.0, "fade_out": 0.0})
    nr, v3, op, pr, ca, ct = V["no_robot"], V["view3d"], V["openings"], V["promise"], V["cancer"], V["cta"]
    br = chr(10)
    txt = (say("q", "Yeh operation" + br + "robot karega kya?", "Will a robot do this operation?", V["father_nb"] + 0.05, at["doc_console"])
           + say("n1", "Nahin. Robot apne aap" + br + "kuch nahin karta…", "No. The robot does nothing on its own…", nr + 0.1, nr + 3.38)
           + say("n2", "Har harkat," + br + "surgeon ke haath se hoti hai.", "Every move comes from the surgeon's hands.", nr + 3.38, at["magnify"])
           + say("v1", "Andar ka nazaara… bada," + br + "aur 3D mein dikhta hai.", "Inside, the view is magnified, and in 3D.", v3 + 0.05, v3 + 4.66, paper=True)
           + say("v2", "Baareek se baareek kaam…" + br + "aaraam se.", "The finest work, done calmly.", v3 + 4.66, at["dots"], paper=True)
           + [dict(it, x=0.36, w=0.66) for it in say("o1", "Bada cheera nahin…", "Not one big cut…", op + 0.1, op + 1.82, paper=True)
              + say("o2", "bas kuch chhote-" + br + "chhote raaste.", "just a few small openings.", op + 1.82, at["doc_speaks"], paper=True)]   # clear of the hand
           + say("p1", "Kam khoon… jaldi ghar," + br + "jaldi apne kaam par.", "Less blood loss." + br + "Home and back to work sooner.", pr + 0.8, pr + 3.6)
           + say("p2", "Aur un nason ko bachaane" + br + "ki poori koshish…", "And every effort to save the nerves…", pr + 3.6, pr + 6.6)
           + say("p3", "jin par aage ki" + br + "zindagi tiki hai.", "that the life ahead depends on.", pr + 6.6, pr + 9.1))
    txt.append(text("qual", "Recovery varies by patient and stage.", at["doc_speaks"] + 0.3, at["black"] + 0.3, 0.035, 0.03, font="poppins",
                    align="top", text_align="left", w=0.88, stroke=0.0, track=2))
    # the campaign line on black
    txt.append(text("c_hi", "Cancer nikalna hai." + br + "Zindagi nahin.", ca, at["endcard"] + 0.3, 0.5, 0.1, align="bottom", shadow=False, stroke=0.0))
    txt.append(text("c_en", "Remove the cancer. Not the life.", ca + 0.2, at["endcard"] + 0.3, 0.53, 0.05, align="top", color=YELLOW,
                    shadow=False, stroke=0.0))
    # the end card
    e = at["endcard"]
    txt.append(text("e_name", "Dr Aditya Pradhan", e + 0.3, end, 0.035, 0.105, align="top", shadow=False, stroke=0.0, track=2))
    txt.append(text("e_role", "Robotic Uro-Oncologist" + br + "Shalby International Hospital, Gurugram", e + 0.5, end, 0.112, 0.042,
                    align="top", shadow=False, stroke=0.0, track=2))
    txt += say("e", "Sawaal hain? OPD mein aaiye…" + br + "baith kar samjhenge.", "Questions? Come to the OPD." + br + "We'll talk it through.", ct + 0.1, end)
    for it in txt[-2:]: it["y"] = round(it["y"] - 0.085, 3)
    txt.append(text("e_cta", "Book an OPD consult", e + 1.6, end, 0.9, 0.052, align="center", w=0.62, color="#111111", font="poppins",
                    shadow=False, stroke=0.0, background=True, bg_color="#FFFFFF", bg_opacity=1.0, track=3))
    txt.append(text("e_disc", "MBBS · MS · DNB (Urology)  ·  Some scenes made with AI", e + 0.5, end, 0.982, 0.022,
                    align="bottom", font="poppins", shadow=False, stroke=0.0, color="#D7DEE5", w=0.96, track=2))
    return {"version": 2, "video": video, "text": txt, "audio": aud, "overlay": [], "captions": {"enabled": False}}


def up_audio(path, key):
    p = Path(path); mime = "audio/wav" if p.suffix == ".wav" else "audio/mpeg"
    a = httpx.post(f"{BASE}/assets/audio", files={"file": (p.name, p.read_bytes(), mime)}, timeout=300).json()["data"]
    s.setdefault("audio", {})[key] = a["id"]; s.setdefault("audio_dur", {})[key] = dur(p); save_state()
    print(key, a["id"], s["audio_dur"][key])


if __name__ == "__main__":
    c = sys.argv[1]
    with httpx.Client(timeout=300) as h:
        if c == "upload-audio":
            for k, f in PICK.items():
                if k not in s.get("audio", {}): up_audio(OUT / "vo" / f, k)
        elif c == "upload-bed": up_audio(sys.argv[2], sys.argv[3])
        elif c == "upload-pic":
            p = Path(sys.argv[2]); d = h.post(f"{BASE}/clips/upload", files={"file": (p.name, p.read_bytes(), "video/mp4")}, timeout=900).json()["data"]
            s.setdefault("clips_up", {})[sys.argv[3]] = d["id"]; save_state(); print("clip", d["id"], d.get("duration_seconds"))
        elif c == "save":
            r = h.put(f"{BASE}/timeline", json={"timeline": build_full() if sys.argv[2] == "full" else build(sys.argv[2])})
            print(r.status_code, r.json()["data"].get("duration_seconds") if r.status_code == 200 else r.text[:600])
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
