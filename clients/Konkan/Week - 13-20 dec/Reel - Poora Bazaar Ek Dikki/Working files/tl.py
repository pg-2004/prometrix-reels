"""Builds the Konkan NDuro 2.0 reel's timeline in CAST. Run ONE at a time (state.json). Adapted from the E-Metro restaurant reel's tl.py.
  python tl.py upload-audio <voice>        -> uploads that voice's picked takes (PICKS) once
  python tl.py upload-pic <mp4> <key>      -> uploads a rendered picture as a clip
  python tl.py upload-bed <wav> <key>
  python tl.py save sample|full <voice>
Export with: python cast_export.py <project_id> out/<name>.mp4   (CAST's own export code, run locally; CAST's Export button fails on ffmpeg 9)"""
import json, subprocess, sys
from pathlib import Path
import httpx
from cast_paths import FFMPEG as FF
HERE = Path(__file__).parent; ST = HERE / "state.json"; OUT = HERE / "out"
s = json.loads(ST.read_text()); BASE = f"http://localhost:3001/api/reel-lab/projects/{s['project_id']}"
def save_state(): ST.write_text(json.dumps(s, indent=2))

sys.path.insert(0, str(HERE)); import pic                      # noqa: E402  (the cut lives in pic.SHOTS)
# v1 (bunty_v_name_le_2 + bunty_v_boot_2, "[excited]", stability 0) sounded forced. v2: calm lines, stability 0.5, a sample per voice.
PICKS = {"bunty": {"v_a": "bunty_v_a_1.mp3", "v_b": "bunty_v_b_2.mp3"}, "jeevan": {"v_a": "jeevan_v_a_1.mp3", "v_b": "jeevan_v_b_2.mp3"},
         "nivaan": {"v_a": "nivaan_v_a_1.mp3", "v_b": "nivaan_v_b_1.mp3"},
         # Kanika picked by the teammate (17 Dec). v_g_2 rejected: heard "प्री टेस्ट राइड".
         "kanika": {"v_a": "kanika_v_a_1.mp3", "v_b": "kanika_v_b_1.mp3", "v_c": "kanika_v_c_1.mp3", "v_d": "kanika_v_d_1.mp3",
                    "v_e": "kanika_v_e_1.mp3", "v_f": "kanika_v_f_1.mp3", "v_g": "kanika_v_g_1.mp3"}}
AT = {"v_a": pic.V_NAME, "v_b": pic.V_BOOT, "v_c": pic.V_C, "v_d": pic.V_D, "v_e": pic.V_E, "v_f": pic.V_F, "v_g": pic.V_G}
YELLOW = "#FFD400"
SAMPLE_END = pic.SAMPLE_END
BED_VOL = 0.30
HOOK_LINE = (0.90, 3.90)                                       # the seller's line, seconds into cHook (from its sound)


def dur(p):
    out = subprocess.run([FF, "-i", str(p)], capture_output=True, text=True).stderr
    h, m, sec = out.split("Duration: ")[1].split(",")[0].split(":"); return round(int(h) * 3600 + int(m) * 60 + float(sec), 3)


def text(i, txt, a, b, y, em, **kw):
    d = {"id": f"t_{i}", "text": txt, "start": round(a, 2), "end": round(b, 2), "x": 0.5, "y": y, "w": 0.9, "em": em, "font": "times",
         "align": "center", "text_align": "center", "color": "#FFFFFF", "italic": False, "shadow": True, "stroke": 0.003,
         "stroke_color": "#0A0F1A", "background": False, "bg_color": "#000000", "bg_opacity": 0.0, "track": 1}
    d.update(kw); return d


def sub(i, txt, a, b, y=0.915, em=0.068):           # English subtitle of a Hindi line: yellow serif, no box
    return text(i, txt, a, b, y, em, color=YELLOW)


def build(kind, voice):
    full = kind == "full"; end = pic.REEL_END if full else SAMPLE_END
    video = [{"id": "v_pic", "clip_id": s["clips_up"][f"pic_{kind}"], "trim_in": 0.0, "trim_out": round(end + 0.001, 3),
              "volume": 1.0, "muted": False, "transition": {"type": "cut", "duration": 0}}]
    aud = [{"id": f"a_{k}", "asset_id": s["audio"][f"{voice}_{k}"], "start": round(t0, 3), "trim_in": 0.0, "trim_out": s["audio_dur"][f"{voice}_{k}"],
            "volume": 1.0, "fade_in": 0.0, "fade_out": 0.0} for k, t0 in AT.items() if t0 < end and f"{voice}_{k}" in s["audio"]]
    aud.append({"id": "a_bed", "asset_id": s["audio"][f"bed_{kind}"], "start": 0.0, "trim_in": 0.0, "trim_out": end,
                "volume": BED_VOL, "fade_in": 0.0, "fade_out": 0.0})
    h0 = -pic.HOOK_OFF
    txt = [sub("hook", "All this… on a scooter?", h0 + HOOK_LINE[0], min(h0 + HOOK_LINE[1] + 0.2, pic.BOOT_IN - 0.05)),
           sub("v_a", "Everything fits\nin the NDuro 2.0's boot.", AT["v_a"] + 0.05, min(AT["v_a"] + s["audio_dur"][f"{voice}_v_a"] + 0.4, pic.CARD_IN - 0.4))]
    if full:
        r = lambda k, d, cap: (round(AT[k] + 0.05, 2), round(min(AT[k] + s["audio_dur"][f"{voice}_{k}"] + d, cap), 2))
        plain = dict(shadow=False, stroke=0.0); fine = dict(font="poppins", color="#E9E2D0", shadow=True, stroke=0.0)
        txt += [sub("v_c", "Fully loaded…\nand still an easy climb.", *r("v_c", 0.3, pic.JUNC_IN - 0.1)),
                sub("v_d", "Starting from a stop?\nOff in a flash.", *r("v_d", 0.4, pic.CHG_IN - 0.1)),
                sub("v_e", "Charge it at home at night…\n99 km on one charge.", *r("v_e", 0.3, pic.RIDE_IN - 0.1), y=0.885),
                text("fn_range", "*IDC range as per Lectrix. Real-world range varies.", pic.CHG_IN + 0.5, pic.RIDE_IN - 0.1, 0.958, 0.028, **fine),
                text("promise", "Poora bazaar,\nek dikki mein.", AT["v_f"], pic.END_IN - 0.05, 0.815, 0.085),
                sub("promise_en", "The whole market, in one boot.", AT["v_f"] + 0.25, pic.END_IN - 0.05, y=0.935, em=0.052),
                text("name", "Lectrix NDuro 2.0", pic.END_IN + 0.35, end, 0.625, 0.092, color="#0E3B2E", **plain),
                text("specs", "99 km*  ·  65 km/h  ·  42 L boot", pic.END_IN + 0.60, end, 0.684, 0.040, font="poppins", color="#33463E", **plain),
                text("dealer", "Authorised Lectrix dealer · Goa", pic.END_IN + 0.90, end, 0.728, 0.044, color="#33463E", italic=True, **plain),
                text("btn", "Book a free test ride\n+91 77092 63457", pic.BTN_AT + 0.05, end, 0.815, 0.046, font="poppins", color="#F5F0E4", w=0.8, **plain),
                text("addr", "Konkan GreenCo · Panelim, Tiswadi, Goa", pic.BTN_AT + 0.4, end, 0.888, 0.030, font="poppins", color="#4E5F57", **plain),
                text("fine_end", "*IDC range as per Lectrix  ·  Some scenes made with AI", pic.END_IN + 0.9, end, 0.958, 0.024, font="poppins", color="#7A867F", **plain)]
    overlay = [{"id": "o_logo", "asset_id": s["assets"]["logo_pill"], "start": pic.BOOT_IN, "end": pic.END_IN if full else end, "full": False,
                "x": 0.775, "y": 0.062, "w": 0.41, "opacity": 1.0, "track": 2}]
    return {"version": 2, "video": video, "text": txt, "audio": aud, "overlay": overlay, "captions": {"enabled": False}}


def up_audio(h, path, key):
    p = Path(path); mime = "audio/wav" if p.suffix == ".wav" else "audio/mpeg"
    a = h.post(f"{BASE}/assets/audio", files={"file": (p.name, p.read_bytes(), mime)}).json()["data"]
    s.setdefault("audio", {})[key] = a["id"]; s.setdefault("audio_dur", {})[key] = dur(p); save_state()
    print(key, a["id"], a.get("duration_seconds"), s["audio_dur"][key])


if __name__ == "__main__":
    c = sys.argv[1]
    with httpx.Client(timeout=300) as h:
        if c == "upload-audio":                 # python tl.py upload-audio <voice>
            v = sys.argv[2]
            for k, f in PICKS[v].items():
                if f"{v}_{k}" not in s.get("audio", {}): up_audio(h, OUT / "vo" / f, f"{v}_{k}")
        elif c == "upload-bed": up_audio(h, sys.argv[2], sys.argv[3])
        elif c == "upload-pic":
            p = Path(sys.argv[2]); d = h.post(f"{BASE}/clips/upload", files={"file": (p.name, p.read_bytes(), "video/mp4")}, timeout=900).json()["data"]
            s.setdefault("clips_up", {})[sys.argv[3]] = d["id"]; save_state(); print("clip", d["id"], d.get("duration_seconds"))
        elif c == "save":
            r = h.put(f"{BASE}/timeline", json={"timeline": build(sys.argv[2], sys.argv[3])})
            print(r.status_code, r.json()["data"].get("duration_seconds") if r.status_code == 200 else r.text[:400])
