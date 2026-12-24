"""Builds the Dr Pradhan "Prostate Or Cancer" timeline in CAST. Run ONE at a time (state.json).
  python tl.py upload-audio            -> uploads the levelled voice files (PICK) once
  python tl.py upload-bed <wav> <key>
  python tl.py save sample
Export with cast_export.py (CAST's own export fails on this machine's ffmpeg 9)."""
import json, subprocess, sys
from pathlib import Path
import httpx
HERE = Path(__file__).parent; ST = HERE / "state.json"; OUT = HERE / "out"
FF = "C:/Users/ryash/OneDrive/Documents/GitHub/CAST/backend/venv/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v9.0.2.exe"
s = json.loads(ST.read_text()); BASE = f"http://localhost:3001/api/reel-lab/projects/{s['project_id']}"
def save_state(): ST.write_text(json.dumps(s, indent=2))

# hook_vo: the bedroom clip's own speech turned into Kanika (wife) + Danish Khan Calm (husband) by speech-to-speech, then mixed
# speaks_vo: Dr Pradhan's Omni clip speech turned into his clone (take 1), pauses muted. Both levelled to about -15 LUFS here.
PICK = {"hook_vo": "hook_vo.wav", "speaks_vo": "speaks_vo.wav"}
NAVY, YELLOW, INK = "#122C40", "#FFD400", "#1A1A18"
BED_VOL = 0.16

# Omni clips are 24 fps: each length is N/30 s with N a multiple of 5 (trim_out = trim_in + length + 0.001)
HOOK = 5.0                     # bedroom: wife 0.54-1.08 s, husband 2.48-4.25 s; he starts to stand after
TURN_IN, TURN = 0.3, 6.5       # doctor clip: speech 0.70-6.42 s; 'aur' at 5.02 s


def dur(p):
    out = subprocess.run([FF, "-i", str(p)], capture_output=True, text=True).stderr
    h, m, sec = out.split("Duration: ")[1].split(",")[0].split(":"); return round(int(h) * 3600 + int(m) * 60 + float(sec), 3)


def text(i, txt, a, b, y, em, **kw):
    d = {"id": f"t_{i}", "text": txt, "start": round(a, 2), "end": round(b, 2), "x": 0.5, "y": y, "w": 1.0, "em": em, "font": "times",
         "align": "center", "text_align": "center", "color": YELLOW, "italic": False, "shadow": True, "stroke": 0.004,
         "stroke_color": "#000000", "background": False, "bg_color": "#000000", "bg_opacity": 0.0, "track": 1}
    d.update(kw); return d


def sub(i, en, a, b, light_bg=False):
    """English only (the 18 Dec editor edits on The First Visit), yellow serif at the bottom.
    On the doctor's white background: ink-black, no outline (yellow can't be read on white)."""
    kw = {"color": INK, "shadow": False, "stroke": 0.005, "stroke_color": "#FFFFFF"} if light_bg else {}   # a thin white outline: reads on the white coat, the blue scrubs and the badge
    return text(i, en, a, b, 0.9, 0.06, **kw)


def build_sample():
    end = round(HOOK + TURN, 3); tu = HOOK; br = chr(10)
    video = [{"id": "v_hook", "clip_id": s["clips"]["hook"], "trim_in": 0.0, "trim_out": round(HOOK + 0.001, 3), "volume": 0.0, "muted": True,
              "transition": {"type": "cut", "duration": 0}},
             {"id": "v_turn", "clip_id": s["clips"]["doc_speaks"], "trim_in": TURN_IN, "trim_out": round(TURN_IN + TURN + 0.001, 3), "volume": 0.0,
              "muted": True, "transition": {"type": "cut", "duration": 0}}]
    aud = [{"id": "a_hook", "asset_id": s["audio"]["hook_vo"], "start": 0.0, "trim_in": 0.0, "trim_out": HOOK, "volume": 1.0, "fade_in": 0.0, "fade_out": 0.0},
           {"id": "a_speaks", "asset_id": s["audio"]["speaks_vo"], "start": tu, "trim_in": TURN_IN, "trim_out": round(TURN_IN + TURN, 3), "volume": 1.0,
            "fade_in": 0.0, "fade_out": 0.0},
           {"id": "a_bed", "asset_id": s["audio"]["bed_sample"], "start": 0.0, "trim_in": 0.0, "trim_out": end, "volume": BED_VOL, "fade_in": 0.0, "fade_out": 0.0}]
    aur = tu + 5.02 - TURN_IN
    txt = [sub("wife", "Up again?", 0.45, 1.9),
           sub("hus", "Yes… third time tonight.", 2.35, HOOK),
           sub("t1", "Frequent urination happens" + br + "with an enlarged prostate,", tu + 0.35, aur, light_bg=True),
           sub("t2", "and with prostate cancer too.", aur, end, light_bg=True),
           # who he is, small, top left on the white wall, clear of his head
           text("name", "Dr Aditya Pradhan", tu + 0.3, end, 0.04, 0.05, align="top", text_align="left", w=0.9,
                color=NAVY, shadow=False, stroke=0.0, track=2),
           text("role", "Robotic Uro-Oncologist", tu + 0.5, end, 0.078, 0.028, align="top", text_align="left", w=0.9,
                color=NAVY, shadow=False, stroke=0.0, font="poppins", track=2)]
    return {"version": 2, "video": video, "text": txt, "audio": aud, "overlay": [], "captions": {"enabled": False}}


# ---- the full reel (59 s) ------------------------------------------------------------------------------
# (key, kind, trim_in, length). Wide/close alternate on his shots so no two doctor shots of one framing touch.
SHOTS = [("hook", "clip", 0.0, 5.0), ("doc_speaks", "clip", 0.3, 6.5),       # bed / wide
         ("sym", "clip", 0.4, 7.5), ("step", "clip", 0.4, 7.5),              # close / wide
         ("opd", "clip", 0.0, 8.0), ("stage", "clip", 0.6, 6.5),             # couple at the consult / close
         ("exit", "clip", 0.0, 8.0), ("endcard", "up", 0.0, 10.5)]           # couple walking out / end card
XF = {"endcard": 0.5}
PICK_FULL = {"sym_vo": "sym_vo.wav", "step_vo": "step_vo.wav", "stage_vo": "stage_vo.wav", "meds_vo": "meds_vo.wav", "cta_vo": "cta_vo.wav"}


def starts():
    at, t = {}, 0.0
    for key, _, _, d in SHOTS:
        t -= XF.get(key, 0.0); at[key] = round(t, 3); t += d
    return at, round(t, 3)


def build_full():
    at, end = starts(); br = chr(10)
    video = []
    for key, kind, ti, d in SHOTS:
        tr = {"type": "crossfade", "duration": XF[key]} if key in XF else {"type": "cut", "duration": 0}
        it = {"id": f"v_{key}", "trim_in": ti, "trim_out": round(ti + d + 0.001, 3), "volume": 0.0, "muted": True, "transition": tr}
        it["clip_id"] = s["clips"][key] if kind == "clip" else s["clips_up"][key]
        video.append(it)

    def a(k, t0, ti=0.0, length=None):
        return {"id": f"a_{k}", "asset_id": s["audio"][k], "start": round(t0, 3), "trim_in": ti,
                "trim_out": round(ti + length, 3) if length else s["audio_dur"][k], "volume": 1.0, "fade_in": 0.0, "fade_out": 0.0}
    MEDS_AT, CTA_AT = at["opd"] + 0.6, at["exit"] + 2.6
    aud = [a("hook_vo", 0.0, 0.0, 5.0), a("speaks_vo", at["doc_speaks"], 0.3, 6.5),
           a("sym_vo", at["sym"], 0.4, 7.5), a("step_vo", at["step"], 0.4, 7.5),
           a("meds_vo", MEDS_AT), a("stage_vo", at["stage"], 0.6, 6.5), a("cta_vo", CTA_AT),
           {"id": "a_bed", "asset_id": s["audio"]["bed_full"], "start": 0.0, "trim_in": 0.0, "trim_out": end, "volume": BED_VOL, "fade_in": 0.0, "fade_out": 0.0}]

    tu = at["doc_speaks"]; aur = tu + 5.02 - 0.3
    sy = at["sym"] - 0.4; stp = at["step"] - 0.4; stg = at["stage"] - 0.6     # clip time 0 on the reel
    txt = [sub("wife", "Up again?", 0.45, 1.9),
           sub("hus", "Yes… third time tonight.", 2.35, at["doc_speaks"]),
           sub("t1", "Frequent urination happens" + br + "with an enlarged prostate,", tu + 0.35, aur, light_bg=True),
           sub("t2", "and with prostate cancer too.", aur, at["sym"], light_bg=True),
           text("name", "Dr Aditya Pradhan", tu + 0.3, at["sym"], 0.04, 0.05, align="top", text_align="left", w=0.9,
                color=NAVY, shadow=False, stroke=0.0, track=2),
           text("role", "Robotic Uro-Oncologist", tu + 0.5, at["sym"], 0.078, 0.028, align="top", text_align="left", w=0.9,
                color=NAVY, shadow=False, stroke=0.0, font="poppins", track=2),
           # symptoms: a heading line at the bottom, the four signs stack up above it as he says each one (clip times)
           sub("sy", "The symptoms are the same in both:", sy + 0.7, at["step"], light_bg=True)]
    for k, (lab, t0) in enumerate([("Frequent urination", 2.87), ("Weak stream", 4.28), ("Straining", 5.36), ("Waking at night", 6.56)]):
        txt.append(text(f"sy{k}", lab, sy + t0, at["step"], 0.6 + 0.065 * k, 0.058, color=NAVY, shadow=False, stroke=0.007, stroke_color="#FFFFFF",
                        font="poppins", track=2))
    txt += [sub("st1", "So the first step: see a urologist.", stp + 0.65, stp + 4.0, light_bg=True),
            sub("st2", "Tests show what it really is.", stp + 4.6, at["opd"], light_bg=True),
            sub("md1", "Most enlarged prostates" + br + "are managed with medicines.", MEDS_AT + 0.1, MEDS_AT + 4.55, light_bg=True),
            sub("md2", "Surgery is needed" + br + "only in a few cases.", MEDS_AT + 4.6, at["stage"], light_bg=True),
            sub("sg1", "If it is cancer," + br + "its stage is checked first,", stg + 0.9, stg + 5.0, light_bg=True),
            sub("sg2", "then the treatment is decided.", stg + 5.6, at["exit"], light_bg=True),
            sub("ct", "Have these symptoms?" + br + "Don't put it off. Get it checked.", CTA_AT + 0.15, at["endcard"] + 0.3)]
    # the end card: as the CAST editor left The First Visit's on 18 Dec
    e = at["endcard"]
    txt.append(text("e_name", "Dr Aditya Pradhan", e + 0.3, end, 0.035, 0.105, align="top", color="#FFFFFF", shadow=False, stroke=0.0, w=0.9, track=2))
    txt.append(text("e_role", "Robotic Uro-Oncologist" + br + "Shalby International Hospital, Gurugram", e + 0.5, end, 0.112, 0.055,
                    align="top", color="#FFFFFF", shadow=False, stroke=0.0, w=0.9, track=2))
    txt.append(text("e_cta", "Book an OPD consult", e + 1.2, end, 0.8568, 0.052, align="center", w=0.62, color="#111111", font="poppins",
                    shadow=False, stroke=0.0, background=True, bg_color="#FFFFFF", bg_opacity=1.0, track=3))
    txt.append(text("e_disc", "MBBS · MS · DNB (Urology)" + br + "Some scenes made with AI", e + 0.5, end, 1.0, 0.04,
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
            for k, f in {**PICK, **PICK_FULL}.items():
                if k not in s.get("audio", {}): up_audio(OUT / "vo" / f, k)
        elif c == "upload-bed": up_audio(sys.argv[2], sys.argv[3])
        elif c == "upload-pic":
            p = Path(sys.argv[2]); d = h.post(f"{BASE}/clips/upload", files={"file": (p.name, p.read_bytes(), "video/mp4")}, timeout=900).json()["data"]
            s.setdefault("clips_up", {})[sys.argv[3]] = d["id"]; save_state(); print("clip", d["id"], d.get("duration_seconds"))
        elif c == "save":
            r = h.put(f"{BASE}/timeline", json={"timeline": build_full() if sys.argv[2] == "full" else build_sample()})
            print(r.status_code, r.json()["data"].get("duration_seconds") if r.status_code == 200 else r.text[:600])
