"""Builds the Dr Pradhan "Kidney Stone" timeline in CAST. Run ONE at a time (state.json).
  python tl.py upload-audio            -> uploads the levelled voice files (PICK) once
  python tl.py upload-bed <wav> <key>
  python tl.py upload-pic <mp4> <key>   -> a locally rendered shot (the end card)
  python tl.py save sample | full
Export with cast_export.py <project_id> <ABSOLUTE out.mp4> (CAST's own export fails on this machine's ffmpeg 9)."""
import json, subprocess, sys
from pathlib import Path
import httpx
HERE = Path(__file__).parent; ST = HERE / "state.json"; OUT = HERE / "out"
FF = "C:/Users/ryash/OneDrive/Documents/GitHub/CAST/backend/venv/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v9.0.2.exe"
s = json.loads(ST.read_text()); BASE = f"http://localhost:3001/api/reel-lab/projects/{s['project_id']}"
def save_state(): ST.write_text(json.dumps(s, indent=2))

# hook_vo: his clone (eleven_v3, take 1), off screen over the 3D body. speaks_vo: his Omni clip's speech turned into the clone
# by speech-to-speech (take 2), pauses muted. Both levelled to about -15 LUFS.
PICK = {"hook_vo": "hook_vo.wav", "speaks_vo": "speaks_vo.wav"}
YELLOW, WHITE = "#FFD400", "#FFFFFF"
BED_VOL = 0.16

# Omni clips are 24 fps: each length is N/30 s with N a multiple of 5 (trim_out = trim_in + length + 0.001)
HOOK = 5.0                     # 3D glide in to the kidney; the stone pulses at about 1.2 s and 3.6 s
HOOK_VO_AT = 0.6               # his line runs about 2.5 s
TURN_IN, TURN = 0.4, 6.0       # doctor clip: speech 0.76-5.48 s; 'dard' at about 2.8 s

# full-reel clip timings (set after checking each clip)
PASS_IN, ESWL_IN, URS_IN, PCNL_IN = 1.0, 0.5, 1.0, 0.5    # stone moving 1-7 s; pulses then sand; scope up then sparks; beam, break, clear
AFTER_IN, AFTER_LEN, AFTER_SPLIT = 0.3, 8.5, (0.6, 3.65)   # speech 0.62-8.61 s; pause after "jaanch hoti hai" 3.41-3.93


def dur(p):
    out = subprocess.run([FF, "-i", str(p)], capture_output=True, text=True).stderr
    h, m, sec = out.split("Duration: ")[1].split(",")[0].split(":"); return round(int(h) * 3600 + int(m) * 60 + float(sec), 3)


def text(i, txt, a, b, y, em, **kw):
    d = {"id": f"t_{i}", "text": txt, "start": round(a, 2), "end": round(b, 2), "x": 0.5, "y": y, "w": 1.0, "em": em, "font": "times",
         "align": "center", "text_align": "center", "color": YELLOW, "italic": False, "shadow": True, "stroke": 0.007,
         "stroke_color": "#000000", "background": False, "bg_color": "#000000", "bg_opacity": 0.0, "track": 1}
    d.update(kw); return d


def sub(i, en, a, b):
    """English only (the 18 Dec editor look), yellow serif at the bottom; a heavier black outline so it reads where it
    crosses his white coat as well as on the navy studio and the 3D body."""
    return text(i, en, a, b, 0.9, 0.06)


def label(i, txt, a, b):
    """A small white label, top left, on the 3D shots."""
    return text(i, txt, a, b, 0.04, 0.032, align="top", text_align="left", w=0.9, color=WHITE, font="poppins",
                shadow=True, stroke=0.0, track=2)


def build_sample():
    end = round(HOOK + TURN, 3); tu = HOOK; br = chr(10)
    video = [{"id": "v_hook", "clip_id": s["clips"]["hook"], "trim_in": 0.0, "trim_out": round(HOOK + 0.001, 3), "volume": 0.0, "muted": True,
              "transition": {"type": "cut", "duration": 0}},
             {"id": "v_turn", "clip_id": s["clips"]["doc_speaks"], "trim_in": TURN_IN, "trim_out": round(TURN_IN + TURN + 0.001, 3), "volume": 0.0,
              "muted": True, "transition": {"type": "cut", "duration": 0}}]
    aud = [{"id": "a_hook", "asset_id": s["audio"]["hook_vo"], "start": HOOK_VO_AT, "trim_in": 0.0, "trim_out": s["audio_dur"]["hook_vo"],
            "volume": 1.0, "fade_in": 0.0, "fade_out": 0.0},
           {"id": "a_speaks", "asset_id": s["audio"]["speaks_vo"], "start": tu, "trim_in": TURN_IN, "trim_out": round(TURN_IN + TURN, 3), "volume": 1.0,
            "fade_in": 0.0, "fade_out": 0.0},
           {"id": "a_bed", "asset_id": s["audio"]["bed_sample"], "start": 0.0, "trim_in": 0.0, "trim_out": end, "volume": BED_VOL, "fade_in": 0.0, "fade_out": 0.0}]
    dard = tu + 2.75 - TURN_IN
    txt = [label("lab_k", "KIDNEY STONE", 0.8, HOOK),
           sub("h1", "A kidney stone…" + br + "but no pain?", HOOK_VO_AT + 0.05, HOOK),
           sub("t1", "With a kidney stone,", tu + 0.4, dard),
           sub("t2", "pain or no pain," + br + "treatment is needed.", dard, end),
           # who he is: small, top right over the dark hologram, clear of his head
           text("name", "Dr Aditya Pradhan", tu + 0.3, end, 0.025, 0.045, align="top", text_align="right", w=0.92,
                color=WHITE, shadow=True, stroke=0.0, track=2),
           text("role", "Robotic Uro-Oncologist", tu + 0.5, end, 0.058, 0.026, align="top", text_align="right", w=0.92,
                color="#D7DEE5", shadow=True, stroke=0.0, font="poppins", track=2)]
    return {"version": 2, "video": video, "text": txt, "audio": aud, "overlay": [], "captions": {"enabled": False}}


# ---- the full reel (about 61 s) --------------------------------------------------------------------------
# (key, kind, trim_in, length): 3D and doctor shots alternate. Doctor: straight stance + hand gestures (30 Dec ask).
SHOTS = [("hook", "clip", 0.0, 5.0), ("docw_speaks", "clip", 0.4, 5.5),
         ("grow", "clip", 0.0, 5.5), ("docc_size", "clip", 0.8, 4.0),
         ("pass", "clip", PASS_IN, 6.0), ("eswl", "clip", ESWL_IN, 6.5),
         ("urs", "clip", URS_IN, 6.0), ("pcnl", "clip", PCNL_IN, 6.0),
         ("docw_after", "clip", AFTER_IN, AFTER_LEN), ("endcard", "up", 0.0, 9.0)]
XF = {"endcard": 0.5}
PICK_FULL = {"speaksw_vo": "speaksw_vo.wav", "size_vo": "size_vo.wav", "grow_vo": "grow_vo.wav", "pass_vo": "pass_vo.wav",
             "eswl_vo": "eswl_vo.wav", "urs_vo": "urs_vo.wav", "pcnl_vo": "pcnl_vo.wav", "after_vo": "after_vo.wav", "cta_vo": "cta_vo.wav"}
VO_LEAD = 0.4          # off-screen lines start this long after their 3D shot cuts in


def starts():
    at, t = {}, 0.0
    for key, _, _, d in SHOTS:
        t -= XF.get(key, 0.0); at[key] = round(t, 3); t += d
    return at, round(t, 3)


def build_full():
    at, end = starts(); br = chr(10); ti_of = {k: ti for k, _, ti, _ in SHOTS}; len_of = {k: d for k, _, _, d in SHOTS}
    video = []
    for key, kind, ti, d in SHOTS:
        tr = {"type": "crossfade", "duration": XF[key]} if key in XF else {"type": "cut", "duration": 0}
        it = {"id": f"v_{key}", "trim_in": ti, "trim_out": round(ti + d + 0.001, 3), "volume": 0.0, "muted": True, "transition": tr}
        it["clip_id"] = s["clips"][key] if kind == "clip" else s["clips_up"][key]
        video.append(it)

    def a(k, t0, ti=0.0, length=None):
        return {"id": f"a_{k}", "asset_id": s["audio"][k], "start": round(t0, 3), "trim_in": ti,
                "trim_out": round(ti + length, 3) if length else s["audio_dur"][k], "volume": 1.0, "fade_in": 0.0, "fade_out": 0.0}
    V = {k: at[k] + VO_LEAD for k in ("grow", "pass", "eswl", "urs", "pcnl")}
    CTA_AT = at["endcard"] + 1.0
    aud = [a("hook_vo", HOOK_VO_AT),
           a("speaksw_vo", at["docw_speaks"], 0.4, 5.5), a("size_vo", at["docc_size"], 0.8, 4.0),
           a("grow_vo", V["grow"]), a("pass_vo", V["pass"]), a("eswl_vo", V["eswl"]), a("urs_vo", V["urs"]), a("pcnl_vo", V["pcnl"]),
           a("after_vo", at["docw_after"], AFTER_IN, AFTER_LEN), a("cta_vo", CTA_AT),
           {"id": "a_bed", "asset_id": s["audio"]["bed_full"], "start": 0.0, "trim_in": 0.0, "trim_out": end, "volume": BED_VOL, "fade_in": 0.0, "fade_out": 0.0}]

    sp = at["docw_speaks"] - 0.4; sz = at["docc_size"] - 0.8; af = at["docw_after"] - AFTER_IN     # clip time 0 on the reel
    nxt = lambda k: at[SHOTS[[x[0] for x in SHOTS].index(k) + 1][0]]
    txt = [label("l_hook", "KIDNEY STONE", 0.8, at["docw_speaks"]),
           sub("h1", "A kidney stone…" + br + "but no pain?", HOOK_VO_AT + 0.05, at["docw_speaks"]),
           sub("s1", "With a kidney stone,", sp + 0.55, sp + 2.5),
           sub("s2", "pain or no pain," + br + "treatment is needed.", sp + 2.5, at["grow"]),
           text("name", "Dr Aditya Pradhan", at["docw_speaks"] + 0.3, at["grow"], 0.025, 0.045, align="top", text_align="right", w=0.92,
                color=WHITE, shadow=True, stroke=0.0, track=2),
           text("role", "Robotic Uro-Oncologist", at["docw_speaks"] + 0.5, at["grow"], 0.058, 0.026, align="top", text_align="right", w=0.92,
                color="#D7DEE5", shadow=True, stroke=0.0, font="poppins", track=2),
           label("l_grow", "NO PAIN, STILL GROWING", at["grow"] + 0.3, at["docc_size"]),
           sub("g1", "Even without pain," + br + "it can grow and damage the kidney.", V["grow"] + 0.1, at["docc_size"]),
           sub("z1", "The treatment depends" + br + "on the stone's size.", sz + 1.1, at["pass"]),
           label("l_pass", "SMALL STONE", at["pass"] + 0.3, at["eswl"]),
           sub("p1", "A small stone can pass" + br + "with plenty of water and medicines.", V["pass"] + 0.1, at["eswl"]),
           label("l_eswl", "BIGGER STONE · ESWL", at["eswl"] + 0.3, at["urs"]),
           sub("e1", "A bigger stone can be broken" + br + "by shock waves from outside,", V["eswl"] + 0.05, V["eswl"] + 3.75),
           sub("e2", "in the OPD," + br + "without anaesthesia.", V["eswl"] + 3.75, at["urs"]),
           label("l_urs", "URETEROSCOPY · LASER", at["urs"] + 0.3, at["pcnl"]),
           sub("u1", "Or with a thin scope and laser" + br + "through the urinary passage,", V["urs"] + 0.1, V["urs"] + 4.1),
           sub("u2", "with no cut.", V["urs"] + 4.1, at["pcnl"]),
           label("l_pcnl", "PCNL", at["pcnl"] + 0.3, at["docw_after"]),
           sub("c1", "Or through a small hole in the back,", V["pcnl"] + 0.05, V["pcnl"] + 3.05),
           sub("c2", "the stone is broken" + br + "and taken out.", V["pcnl"] + 3.05, at["docw_after"]),
           sub("a1", "After it comes out," + br + "the stone is tested,", af + AFTER_SPLIT[0], af + AFTER_SPLIT[1]),
           sub("a2", "so the right diet and medicines" + br + "can help stop it coming back.", af + AFTER_SPLIT[1], at["endcard"] + 0.3),
           # on the end card the CTA line sits above the button, clear of the qualifications line at the bottom
           text("ct", "Bring your reports." + br + "We'll sit and go through them.", CTA_AT + 0.15, end, 0.765, 0.06)]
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
