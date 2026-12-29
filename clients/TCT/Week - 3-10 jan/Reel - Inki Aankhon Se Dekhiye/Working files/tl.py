"""CAST timeline for the TCT "Inki aankhon se dekhiye" reel (project in state.json). On the picture: the TCT logo on a white chip
(top-left, it doesn't read on the dark background), English subtitles in white serif italic, the Prometrix P, the narrator lines
and the pad. SAMPLE=1 for the opening sample.
  python tl.py upload | save [--dry]
Export: cd <CAST backend>; venv python <here>/cast_export.py <project_id> <out.mp4>"""
import json, subprocess, sys
from pathlib import Path
import httpx
from cast_paths import FFMPEG
import build as B

HERE = Path(__file__).parent; ST = HERE / "state.json"; OUT = HERE / "out"; CAST = OUT / "cast"; REPO = HERE.parents[4]
s = json.loads(ST.read_text()); BASE = f"http://localhost:3001/api/reel-lab/projects/{s['project_id']}"
def save_state(): ST.write_text(json.dumps(s, indent=2))
END = round(B.TOTAL / B.FPS, 3)
PIC_KEY, BED_KEY = ("pic_sample", "bed_sample") if B.SAMPLE else ("pic_full", "bed")
VOICES = {f"v_{k}": t for k, t in B.LINE_AT.items()}
SUBS = [  # (line, first word, last word, English)
    ("l1", 0, 6, "An ordinary evening… the way you see it."),
    ("l2", 0, 3, "With a cataract… everything is hazy,"),
    ("l2", 4, 9, "colours fade, and light starts to glare."),
    ("l3", 0, 5, "Glaucoma creeps in quietly…"),
    ("l3", 6, 12, "vision closes in from the edges,"),
    ("l3", 13, 17, "and you don't even notice."),
    ("l4", 0, 5, "With diabetes, the retina can be affected…"),
    ("l4", 6, 10, "dark spots and blur in the middle."),
    ("l5", 0, 4, "If any of this feels familiar…"),
    ("l5", 5, 9, "or you're past forty…"),
    ("l5", 10, 13, "get your eyes checked."),
]
DISCLOSURE = "Scene made with AI; vision effects are an illustration.\nVoice: Dr. Neeraj\u2019s AI voice clone. Health awareness only."
SUBS = [x for x in SUBS if x[0] in B.LINE_AT]


def sub_times():
    out = []
    for n, (ln, a, b, en) in enumerate(SUBS):
        ra = B.word(ln, a) - 0.15; rb = B.LINE_AT[ln] + B.WORDS[ln][b][2] + 0.45
        if n + 1 < len(SUBS): rb = min(rb, B.word(SUBS[n + 1][0], SUBS[n + 1][1]) - 0.15)
        out.append((max(0, ra), min(END, rb), en))
    return out


def text(i, txt, a, b, y, em, **kw):
    d = {"id": f"t_{i}", "text": txt, "start": round(a, 3), "end": round(b, 3), "x": 0.5, "y": y, "w": 1.0, "em": em, "font": "times",
         "align": "bottom", "text_align": "center", "color": "#FFFFFF", "italic": True, "shadow": True, "stroke": 0.0,
         "stroke_color": "#000000", "background": False, "bg_color": "#000000", "bg_opacity": 0.1, "track": 1}
    d.update(kw); return d


def build():
    video = [{"id": "v_pic", "clip_id": s["clips_up"][PIC_KEY], "trim_in": 0.0, "trim_out": round(END + 0.001, 3),
              "volume": 1.0, "muted": True, "transition": {"type": "cut", "duration": 0.1}}]
    txt = [text(f"e{n:02d}", en, a, b, 0.92, 0.0559) for n, (a, b, en) in enumerate(sub_times())]
    TE = B.END_AT / B.FPS if getattr(B, 'END_N', 0) else END
    if getattr(B, 'END_N', 0):
        txt.append(text("disclosure", DISCLOSURE, TE + 1.0, END, 0.9796, 0.024, font="poppins", color="#C9D6D4", italic=False,
                        shadow=False, w=0.94, track=0))
    overlay = [o for o in [
        {"id": "o_logo", "asset_id": s["assets"]["logo_chip"], "start": 0.0, "end": round(TE, 3), "full": False,
         "x": 0.14, "y": 0.066, "w": 0.22, "opacity": 1.0, "track": 2},
        {"id": "o_logo_end", "asset_id": s["assets"]["logo_chip"], "start": round(TE, 3), "end": END, "full": False,
         "x": 0.5, "y": 0.27, "w": 0.5, "opacity": 1.0, "track": 2},
        {"id": "o_prometrix_wm", "asset_id": s["assets"]["prometrix_p_chip"], "start": 0.0, "end": round(TE, 3), "full": False,
         "x": 0.92, "y": 0.958, "w": 0.068, "opacity": 0.9, "track": 3},   # the colour P on a white chip: it vanishes on the dark background
        {"id": "o_prometrix_wm_end", "asset_id": s["assets"]["prometrix_p_chip"], "start": round(TE, 3), "end": END, "full": False,
         "x": 0.92, "y": 0.9, "w": 0.068, "opacity": 0.9, "track": 3},
    ] if o["end"] > o["start"]]
    aud = [{"id": f"a_{k}", "asset_id": s["audio"][k], "start": round(t0, 3), "trim_in": 0.0, "trim_out": s["audio_dur"][k],
            "volume": 1.0, "fade_in": 0.0, "fade_out": 0.0} for k, t0 in VOICES.items()]
    aud.append({"id": "a_bed", "asset_id": s["audio"][BED_KEY], "start": 0.0, "trim_in": 0.0, "trim_out": s["audio_dur"][BED_KEY],
                "volume": 1.0, "fade_in": 0.0, "fade_out": 0.0})
    return {"version": 2, "video": video, "text": txt, "audio": aud, "overlay": overlay, "captions": {"enabled": False}}


def dur(p):
    out = subprocess.run([FFMPEG, "-i", str(p)], capture_output=True, text=True).stderr
    h, m, sec = out.split("Duration: ")[1].split(",")[0].split(":"); return round(int(h) * 3600 + int(m) * 60 + float(sec), 3)


def up_audio(h, path, key):
    a = h.post(f"{BASE}/assets/audio", files={"file": (path.name, path.read_bytes(), "audio/wav")}, timeout=300).json()["data"]
    s.setdefault("audio", {})[key] = a["id"]; s.setdefault("audio_dur", {})[key] = dur(path); save_state(); print(key, a["id"], s["audio_dur"][key])


def up_img(h, path, key):
    d = h.post(f"{BASE}/assets", files={"file": (path.name, path.read_bytes(), "image/png")}).json()["data"]
    s["assets"][key] = d["id"]; save_state(); print(key, d["id"])


if __name__ == "__main__":
    c = sys.argv[1]
    with httpx.Client(timeout=300) as h:
        if c == "upload":
            for k in list(VOICES) + [BED_KEY]: up_audio(h, CAST / f"{k}.wav", k)
            if "prometrix_p_chip" not in s["assets"]: up_img(h, HERE / "brand" / "prometrix_P_chip.png", "prometrix_p_chip")
            if "logo_chip" not in s["assets"]: up_img(h, HERE / "brand" / "logo_chip.png", "logo_chip")
            p = OUT / f"{PIC_KEY}.mp4"
            d = h.post(f"{BASE}/clips/upload", files={"file": (p.name, p.read_bytes(), "video/mp4")}, timeout=900).json()["data"]
            s.setdefault("clips_up", {})[PIC_KEY] = d["id"]; save_state(); print("clip", d["id"], d.get("duration_seconds"))
        elif c == "save":
            t = build(); (OUT / "timeline.json").write_text(json.dumps(t, indent=1, ensure_ascii=False), encoding="utf-8")
            for x in t["text"]: print(f"  {x['start']:6.2f}-{x['end']:6.2f} {x['text']}")
            if "--dry" not in sys.argv:
                r = h.put(f"{BASE}/timeline", json={"timeline": t})
                print(r.status_code, r.json()["data"].get("duration_seconds") if r.status_code == 200 else r.text[:400])
