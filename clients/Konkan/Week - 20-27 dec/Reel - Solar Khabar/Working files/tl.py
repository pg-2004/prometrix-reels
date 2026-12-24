"""Builds the Konkan "Solar Khabar" timeline in CAST: the locally built picture (pic.py), the music bed, the logo pill and
every word as an editable CAST text. Run ONE at a time (state.json).
  python tl.py upload-pic <mp4> <key>      -> uploads a rendered picture as a clip (clips_up[key])
  python tl.py upload-bed <wav> <key>      -> uploads a bed (audio[key])
  python tl.py save sample|full
Export with: python cast_export.py <project_id> <abs path>.mp4   (CAST's export code run locally; CAST's Export button fails on ffmpeg 9)"""
import json, subprocess, sys
from pathlib import Path
import httpx
from cast_paths import FFMPEG as FF
sys.path.insert(0, str(Path(__file__).parent)); import pic       # noqa: E402  (the cut lives in pic.SEGS)
HERE = Path(__file__).parent; ST = HERE / "state.json"
s = json.loads(ST.read_text()); BASE = f"http://localhost:3001/api/reel-lab/projects/{s['project_id']}"
def save_state(): ST.write_text(json.dumps(s, indent=2))

YELLOW = "#FFD400"
SAMPLE_END = 9.63
BED_VOL = 0.22
HEAD_Y, SUB_Y = 0.758, 0.862


def dur(p):
    out = subprocess.run([FF, "-i", str(p)], capture_output=True, text=True).stderr
    h, m, sec = out.split("Duration: ")[1].split(",")[0].split(":"); return round(int(h) * 3600 + int(m) * 60 + float(sec), 3)


def text(i, txt, a, b, y, em, **kw):
    d = {"id": f"t_{i}", "text": txt, "start": round(a, 2), "end": round(b, 2), "x": 0.5, "y": y, "w": 0.9, "em": em, "font": "times",
         "align": "center", "text_align": "center", "color": "#FFFFFF", "italic": False, "shadow": True, "stroke": 0.003,
         "stroke_color": "#0A0F1A", "background": False, "bg_color": "#000000", "bg_opacity": 0.0, "track": 1}
    d.update(kw); return d


def head(i, txt, a, b):            # the headline in the green bar: heavy sans, white
    return text(f"h_{i}", txt, a, b, HEAD_Y, 0.046, font="biryani", shadow=False, stroke=0.0)


def sub(i, txt, a, b, em=0.060):   # English subtitle of her Hindi: yellow serif, in the dark band
    return text(f"s_{i}", txt, a, b, SUB_Y, em, color=YELLOW, shadow=False, stroke=0.0)


def R(src, t):                     # source time in a take -> reel time, via pic.SEGS
    acc = 0.0
    for k, a, b, _ in pic.SEGS:
        if k == src and a - 0.01 <= t <= b + 0.01: return round(acc + (t - a), 2)
        acc += b - a
    raise ValueError((src, t))


def full_texts(end):
    E = lambda t: R("ext2", t); C = lambda t: R("clipC", t); B = [b[0] for b in pic.BOX]; EI = pic.END_IN
    fine = dict(font="poppins", color="#E9E2D0", shadow=False, stroke=0.0)
    plain = dict(shadow=False, stroke=0.0)
    return [head("1", "Bijli bill se pareshan?", 0.45, B[1]), head("2", "Har mahine mehenga bill", B[1] + 0.07, B[2]),
            head("3", "Rooftop solar · Konkan GreenCo", B[2] + 0.07, B[3]), head("4", "Apni bijli, kam bill", B[3] + 0.07, B[4]),
            head("5", "Solar water heater · no geyser bill", B[4] + 0.07, B[5]), head("6", "Panel cleaning & service", B[5] + 0.07, B[6]),
            head("7", "50% govt subsidy* for homes", B[6] + 0.07, B[7]), head("8", "EMI from ₹999/month*", B[7] + 0.07, B[8]),
            head("9", "Call +91 77092 63457", B[8] + 0.07, EI),
            sub("1", "Hello Goa! Fed up with\nyour electricity bill?", E(0.66), E(4.0)),
            sub("2", "Fan, fridge, geyser…\nand that costly bill every month!", E(4.29), E(7.35)),
            sub("3", "So, Konkan GreenCo\ninstalls rooftop solar!", E(7.54), E(10.10)),
            sub("4", "Your roof, your power…\nthe more it makes, the less you pay!", E(10.28), E(13.55), em=0.054),
            sub("5", "Got a solar water heater?\nThen the geyser bill is gone too!", E(13.80), E(17.0)),
            sub("6", "And cleaning and service too…\nfrom Konkan!", E(17.29), E(20.15)),
            sub("7", "Subsidy for homes too…\nand Konkan does the paperwork!", E(20.42), E(24.90)),
            sub("8", "And easy EMIs too!", E(25.19), E(27.80)),
            sub("9", "So why wait?", C(0.70), C(2.30)),
            sub("10", "Get solar on your roof today!", C(2.46), EI - 0.02),
            text("fine_sub", "*Of the govt benchmark cost; eligibility and amount as per scheme.", B[6] + 0.1, B[7], 0.921, 0.024, **fine),
            text("fine_emi", "*As low as, 6% p.a. Subject to finance approval.", B[7] + 0.1, B[8], 0.921, 0.024, **fine),
            # end card
            text("e_name", "Rooftop Solar", EI + 0.30, end, 0.575, 0.100, font="times_bold", color="#0E3B2E", **plain),
            text("e_facts", "Govt subsidy*  ·  EMI from ₹999*  ·  Service", EI + 0.45, end, 0.627, 0.036, font="poppins", color="#33463E", **plain),
            text("e_geda", "GEDA-empanelled rooftop solar vendor · Goa", EI + 0.55, end, 0.664, 0.042, color="#33463E", italic=True, **plain),
            text("e_ask", "Aapka bijli bill kitna aata hai?\nComment mein batayein.", EI + 0.6, end, 0.728, 0.040, font="poppins", color="#C0522F", **plain),
            text("e_btn", "Get a solar quote\n+91 77092 63457", pic.BTN_AT + 0.05, end, 0.83, 0.048, font="poppins", color="#F5F0E4", w=0.8, **plain),
            text("e_addr", "Konkan GreenCo · Panelim, Tiswadi, Goa", pic.BTN_AT + 0.3, end, 0.905, 0.030, font="poppins", color="#4E5F57", **plain),
            text("e_fine", "*Subsidy as per scheme · EMI as low as, subject to approval\nSome scenes made with AI", EI + 0.6, end, 0.952, 0.022,
                 font="poppins", color="#7A867F", **plain)]


def build(kind):
    end = SAMPLE_END if kind == "sample" else pic.REEL_END
    video = [{"id": "v_pic", "clip_id": s["clips_up"][f"pic_{kind}"], "trim_in": 0.0, "trim_out": round(end + 0.001, 3),
              "volume": 1.0, "muted": False, "transition": {"type": "cut", "duration": 0}}]
    aud = [{"id": "a_bed", "asset_id": s["audio"][f"bed_{kind}"], "start": 0.0, "trim_in": 0.0, "trim_out": end,
            "volume": BED_VOL, "fade_in": 0.0, "fade_out": 0.0}]
    # speech in reel time: L1 0.26-3.30, L2 3.89-6.66, L3 7.14-9.40 (clip1 from 0.40 s)
    if kind == "full": txt = full_texts(end)
    else: txt = [head("1", "Bijli bill se pareshan?", 0.45, 3.55),
           head("2", "Har mahine mehenga bill", 3.62, 6.85),
           head("3", "Rooftop solar · Konkan GreenCo", 6.92, end),
           sub("1", "Hello Goa! Fed up with\nyour electricity bill?", 0.26, 3.6),
           sub("2", "Fan, fridge, geyser…\nand that costly bill every month!", 3.89, 6.95),
           sub("3", "So, Konkan GreenCo\ninstalls rooftop solar!", 7.14, end)]
    overlay = [{"id": "o_logo", "asset_id": s["assets"]["logo_pill"], "start": 0.0, "end": pic.END_IN if kind == "full" else end, "full": False,
                "x": 0.775, "y": 0.062, "w": 0.41, "opacity": 1.0, "track": 2}]
    return {"version": 2, "video": video, "text": txt, "audio": aud, "overlay": overlay, "captions": {"enabled": False}}


def up_audio(h, path, key):
    p = Path(path); mime = "audio/wav" if p.suffix == ".wav" else "audio/mpeg"
    a = h.post(f"{BASE}/assets/audio", files={"file": (p.name, p.read_bytes(), mime)}).json()["data"]
    s.setdefault("audio", {})[key] = a["id"]; s.setdefault("audio_dur", {})[key] = dur(p); save_state()
    print(key, a["id"], s["audio_dur"][key])


if __name__ == "__main__":
    c = sys.argv[1]
    with httpx.Client(timeout=300) as h:
        if c == "upload-bed": up_audio(h, sys.argv[2], sys.argv[3])
        elif c == "upload-pic":
            p = Path(sys.argv[2]); d = h.post(f"{BASE}/clips/upload", files={"file": (p.name, p.read_bytes(), "video/mp4")}, timeout=900).json()["data"]
            s.setdefault("clips_up", {})[sys.argv[3]] = d["id"]; save_state(); print("clip", d["id"], d.get("duration_seconds"))
        elif c == "save":
            r = h.put(f"{BASE}/timeline", json={"timeline": build(sys.argv[2])})
            print(r.status_code, r.json()["data"].get("duration_seconds") if r.status_code == 200 else r.text[:400])
