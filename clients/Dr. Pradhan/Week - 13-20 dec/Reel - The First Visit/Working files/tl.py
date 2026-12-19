"""Builds the Dr Pradhan "The First Visit" timeline in CAST and exports it. Run ONE at a time (state.json).
  python tl.py upload-audio            -> uploads the picked voice takes (PICK) once
  python tl.py upload-bed <wav> <key>
  python tl.py upload-pic <mp4> <key>
  python tl.py save sample|full
  python tl.py render <name>
WARNING (19 Dec): the live CAST timeline has edits made in the CAST editor on 18 Dec (Hinglish lines removed, English
subtitles bigger, end card changed) plus the watermark overlay. 'save full' would overwrite them. The edited timeline is
saved in timeline_edited_live.json; build from that, or re-make the edits, and re-run tools/add_watermark.py."""
import json, subprocess, sys, time
from pathlib import Path
import httpx
HERE = Path(__file__).parent; ST = HERE / "state.json"; OUT = HERE / "out"
FF = "C:/Users/ryash/OneDrive/Documents/GitHub/CAST/backend/venv/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v9.0.2.exe"
s = json.loads(ST.read_text()); BASE = f"http://localhost:3001/api/reel-lab/projects/{s['project_id']}"
def save_state(): ST.write_text(json.dumps(s, indent=2))

# son and father: the hook clip's own speech turned into Nivaan / Danish Khan by speech-to-speech (lips stay in sync)
# turn (v2): Dr Pradhan speaking on camera (Omni from his real photo); its speech turned into his clone (take 2, pauses muted)
PICK = {"son": "son_1.mp3", "father": "father_1.mp3", "speaks": "speaks_2_gated.mp3", "proof": "pradhan_proof_2.mp3",
        "car_father": "car_father_2_gated.mp3", "cancer": "pradhan_cancer_2.mp3", "cta": "pradhan_cta_1.mp3",
        "father_l": "father_1_loud.mp3", "car_father_l": "car_father_2_gated_loud.mp3"}      # _l: +6 dB (CAST caps volume at 2.0)
# each voice lands near -15 LUFS on the reel (measured per file, 18 Dec)
VOL = {"son": 2.0, "father_l": 1.31, "speaks": 2.0, "proof": 1.68, "car_father_l": 1.45, "cta": 0.91}     # v2: +1 dB (CAST max 2.0)
NAVY, WHITE, YELLOW, INK, TEAL = "#122C40", "#FFFFFF", "#FFD400", "#1A1A18", "#0F6E6A"

# the sample: the sofa hook, then him speaking (both Omni, 24 fps: 7.0 s = 210 frames, a multiple of 5)
HOOK = 7.0
TURN = 7.0
AT = {"son": 0.0, "father": 3.0}                          # the start of the clip span each was cut from
SPEAKS_VOL = 1.7                                           # the gated take is ~4.4 dB under the other voices
TURN_AUR = 5.0                                             # 'और' in the speaking clip (its speech: 0.52-1.60, 2.34-4.18, 5.05-6.54 s)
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
    end = round(HOOK + TURN, 3)
    video = [{"id": "v_hook", "clip_id": s["clips"]["hook"], "trim_in": 0.0, "trim_out": round(HOOK + 0.001, 3), "volume": 0.0, "muted": True,
              "transition": {"type": "cut", "duration": 0}},
             {"id": "v_turn", "clip_id": s["clips"]["doc_speaks"], "trim_in": 0.0, "trim_out": round(TURN + 0.001, 3), "volume": 0.0, "muted": True,
              "transition": {"type": "cut", "duration": 0}}]
    aud = [{"id": f"a_{k}", "asset_id": s["audio"][k], "start": t0, "trim_in": 0.0, "trim_out": min(s["audio_dur"][k], round(HOOK - t0, 3)) if t0 < HOOK else s["audio_dur"][k], "volume": 1.0,
            "fade_in": 0.0, "fade_out": 0.0} for k, t0 in AT.items()]
    aud.append({"id": "a_speaks", "asset_id": s["audio"]["speaks"], "start": HOOK, "trim_in": 0.0, "trim_out": TURN, "volume": SPEAKS_VOL,
                "fade_in": 0.0, "fade_out": 0.0})
    aud.append({"id": "a_bed", "asset_id": s["audio"]["bed_sample"], "start": 0.0, "trim_in": 0.0, "trim_out": end, "volume": BED_VOL,
                "fade_in": 0.0, "fade_out": 0.0})
    tu = HOOK; br = chr(10)
    txt = (say("son", "Papa, appointment le loon?", "Papa, should I book the appointment?", 0.8, 3.6)
           + say("fa", "Wahan jaate hi…" + br + "operation bol denge.", "The moment we go," + br + "they'll say operation.", 3.9, HOOK)
           + say("t1", "Pehli mulaqat mein… hum aapki" + br + "saari reports dekhte hain,", "At the first visit, we go through" + br + "all your reports,", tu + 0.45, tu + TURN_AUR)
           + say("t2", "aur aapko sab samjhaate hain.", "and explain everything to you.", tu + TURN_AUR, end))
    # who he is, small, top left on the wall (clear of his face through the push-in)
    txt.append(text("name", "Dr Aditya Pradhan", HOOK + 0.3, end, 0.045, 0.06, align="top", text_align="left", x=0.5, w=0.9,
                    color=NAVY, shadow=False, stroke=0.0, track=2))
    txt.append(text("role", "Robotic Uro-Oncologist", HOOK + 0.5, end, 0.088, 0.03, align="top", text_align="left", x=0.5,
                    w=0.9, color=NAVY, shadow=False, stroke=0.0, font="poppins", track=2))
    return {"version": 2, "video": video, "text": txt, "audio": aud, "overlay": [], "captions": {"enabled": False}}


# ---- the full reel ------------------------------------------------------------------------------------
# Omni clips are 24 fps: each length is N/30 s with N a multiple of 5 (trim_out = length + 0.001). Stills: (N + 0.75)/30.
# v2 (18 Dec): the black "Cancer nikalna hai. Zindagi nahin." card is gone (a one-time campaign slogan, not for every reel);
# consult, car and end card run longer to keep the reel at 40 s
SHOTS = [("hook", "clip", 7.0), ("doc_speaks", "clip", 7.0), ("consult", "clip", 9.0), ("car", "clip", 8.0), ("endcard", "up", 9.5)]
XF = {"endcard": 0.5}                                   # crossfade from the car into the end card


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
        item = {"id": f"v_{key}", "trim_in": 0.0, "trim_out": round(d + 0.001, 3) if kind != "img" else d, "volume": 0.0, "muted": True,
                "transition": tr}
        if kind == "img": item["asset_id"] = s["assets"][key]; item.pop("volume"); item.pop("muted")
        else: item["clip_id"] = s["clips"][key] if kind == "clip" else s["clips_up"][key]
        video.append(item)

    def a(k, t0, vol=1.0, trim_out=None):
        return {"id": f"a_{k}", "asset_id": s["audio"][k], "start": round(t0, 3), "trim_in": 0.0,
                "trim_out": trim_out or s["audio_dur"][k], "volume": vol, "fade_in": 0.0, "fade_out": 0.0}
    V = {"son": at["hook"], "father": at["hook"] + 3.0, "speaks": at["doc_speaks"], "proof": at["consult"] + 0.8,
         "car_father": at["car"], "cta": at["endcard"] + 1.0}
    aud = [a("son", V["son"], VOL["son"]), a("father_l", V["father"], VOL["father_l"], 4.0), a("speaks", V["speaks"], VOL["speaks"], 7.0),
           a("proof", V["proof"], VOL["proof"]), a("car_father_l", V["car_father"], VOL["car_father_l"], 4.3),
           a("cta", V["cta"], VOL["cta"]),
           a("bed_full", 0.0, BED_VOL, end)]

    br = chr(10); sp, co, ca, e = at["doc_speaks"], at["consult"], at["car"], at["endcard"]
    txt = (say("son", "Papa, appointment le loon?", "Papa, should I book the appointment?", 0.8, 3.6)
           + say("fa", "Wahan jaate hi…" + br + "operation bol denge.", "The moment we go," + br + "they'll say operation.", 3.9, sp)
           + say("t1", "Pehli mulaqat mein… hum aapki" + br + "saari reports dekhte hain,", "At the first visit, we go through" + br + "all your reports,", sp + 0.45, sp + TURN_AUR)
           + say("t2", "aur aapko sab samjhaate hain.", "and explain everything to you.", sp + TURN_AUR, co)
           + say("cf", "Chalo… ab samajh aaya.", "Okay… now I understand.", ca + 1.75, ca + 4.6))
    # the consult: the hand and the paper are the action at the bottom, so the line sits on the plain grey wall at the top
    pr = [dict(it) for it in
          say("pr", "Kya hai, kitna hai, aur aage" + br + "kya-kya raaste hain… sab baith kar.",
              "What it is, how far it's gone," + br + "the way ahead. All of it, sitting down.", V["proof"] + 0.05, ca, paper=True)]
    pr[0]["y"] = 0.09; pr[1]["y"] = 0.098; pr[1]["em"] = 0.042      # the English stays above their heads (from y ~0.16)
    txt += pr
    # the end card
    txt.append(text("e_name", "Dr Aditya Pradhan", e + 0.3, end, 0.035, 0.105, align="top", shadow=False, stroke=0.0, track=2))
    txt.append(text("e_role", "Robotic Uro-Oncologist" + br + "Shalby International Hospital, Gurugram", e + 0.5, end, 0.112, 0.042,
                    align="top", shadow=False, stroke=0.0, track=2))
    ct = V["cta"]
    cta = say("e", "Reports lekar aaiye…" + br + "baith kar samjhenge.", "Bring your reports." + br + "We'll sit and go through them.", ct + 0.05, end)
    for it in cta: it["y"] = round(it["y"] - 0.085, 3)
    txt += cta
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
