"""CAST timeline for the TCT "Delhi ki hawa aur aankhein" reel (project in state.json), in the user's v2 style
(Patients Ke Sawaal, their own CAST edit): English-only subtitles in black serif (white over the dark sweets table),
TCT logo small top-left, the colour Prometrix P bottom-right, the short disclosure on the end card.
  python tl.py upload        -> uploads the picture, the voices, the bed and the P (once each)
  python tl.py save [--dry]  -> writes the timeline (out/timeline.json too)
Export: cd <CAST backend>; venv python <here>/cast_export.py <project_id> <out.mp4>"""
import json, subprocess, sys
from pathlib import Path
import httpx
from cast_paths import FFMPEG
import build as B

HERE = Path(__file__).parent; ST = HERE / "state.json"; OUT = HERE / "out"; CAST = OUT / "cast"
REPO = HERE.parents[4]
s = json.loads(ST.read_text()); BASE = f"http://localhost:3001/api/reel-lab/projects/{s['project_id']}"
def save_state(): ST.write_text(json.dumps(s, indent=2))
INK, GREY = "#000000", "#8A867C"
END = round(B.TOTAL / B.FPS, 3)
T = {k: B.BY[k]["t0"] for k in B.BY}
VOICES = {"v_smog": B.VO_AT, **{f"v_{k}": T[k] for k in B.CLINIC}}
DISCLOSURE = "Dr. Tara is an animated character.\nHealth awareness only, not a diagnosis. Animation made with AI."

SUBS = [  # (section, first word, last word, English)
    ("sweets", 0, 4, "Delhi's air in winter…"),
    ("sweets", 5, 9, "burning, watering, red eyes?"),
    ("intro", 0, 5, "In air like this, for your eyes…"),
    ("intro", 6, 10, "…just remember three things."),
    ("t1", 0, 0, "One…"),
    ("t1", 1, 3, "don't rub your eyes."),
    ("t1", 4, 10, "Wash them gently with clean, cool water."),
    ("t2", 0, 0, "Two…"),
    ("t2", 1, 3, "when you step outside,"),
    ("t2", 4, 7, "wear glasses or sunglasses."),
    ("t3", 0, 0, "Three…"),
    ("t3", 1, 5, "without a doctor's advice,"),
    ("t3", 6, 11, "don't put in any eye drops."),
    ("close", 0, 2, "If the redness or burning…"),
    ("close", 3, 8, "…doesn't settle in a few days,"),
    ("close", 9, 14, "get your eyes checked."),
]
SUBS = [x for x in SUBS if x[0] == "sweets" or x[0] in B.CLINIC]
PIC_KEY, BED_KEY = ("pic_sample", "bed_sample") if B.SAMPLE else ("pic_full", "bed")


def sec_lo(sec): return 0.0 if sec == "sweets" else T[sec]


def sub_times():
    out = []
    for n, (sec, a, b, en) in enumerate(SUBS):
        ra = max(sec_lo(sec), B.word(sec, a) - 0.15)
        rb = min(B.sec_end(sec), B.word_end(sec, b) + 0.35)
        if n + 1 < len(SUBS):
            nsec, na = SUBS[n + 1][0], SUBS[n + 1][1]
            rb = min(rb, max(sec_lo(nsec), B.word(nsec, na) - 0.15))
        out.append((sec, ra, rb, en))
    return out


def text(i, txt, a, b, y, em, **kw):
    d = {"id": f"t_{i}", "text": txt, "start": round(a, 3), "end": round(b, 3), "x": 0.5, "y": y, "w": 1.0, "em": em, "font": "times",
         "align": "bottom", "text_align": "center", "color": INK, "italic": True, "shadow": False, "stroke": 0.0,
         "stroke_color": "#000000", "background": False, "bg_color": "#000000", "bg_opacity": 0.1, "track": 1}
    d.update(kw); return d


def build():
    video = [{"id": "v_pic", "clip_id": s["clips_up"][PIC_KEY], "trim_in": 0.0, "trim_out": round(END + 0.001, 3),
              "volume": 1.0, "muted": True, "transition": {"type": "cut", "duration": 0.1}}]
    txt = []
    for n, (sec, a, b, en) in enumerate(sub_times()):
        kw = {}
        txt.append(text(f"e{n:02d}", en, a, b, 0.952, 0.0559, **kw))
    if "end" in T: txt.append(text("disclosure", DISCLOSURE, T["end"] + 1.0, END, 0.9796, 0.024, font="poppins", color=GREY, w=0.94,
                    italic=False, track=0))
    lg, wm = s["assets"]["logo"], s["assets"]["prometrix_p"]
    TE = T.get("end", END)
    overlay = [
        {"id": "o_logo", "asset_id": lg, "start": 0.0, "end": round(TE, 3), "full": False,
         "x": 0.1252, "y": 0.0592, "w": 0.1845, "opacity": 1.0, "track": 2},
        {"id": "o_logo_end", "asset_id": lg, "start": round(TE, 3), "end": END, "full": False,
         "x": 0.5, "y": 0.27, "w": 0.52, "opacity": 1.0, "track": 2},
        {"id": "o_prometrix_wm", "asset_id": wm, "start": 0.0, "end": round(TE, 3), "full": False,
         "x": 0.923, "y": 0.9635, "w": 0.06, "opacity": 0.8, "track": 3},
        {"id": "o_prometrix_wm_end", "asset_id": wm, "start": round(TE, 3), "end": END, "full": False,
         "x": 0.923, "y": 0.905, "w": 0.06, "opacity": 0.8, "track": 3},
    ]
    overlay = [o for o in overlay if o["end"] > o["start"]]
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


if __name__ == "__main__":
    c = sys.argv[1]
    with httpx.Client(timeout=300) as h:
        if c == "upload":
            for k in list(VOICES) + [BED_KEY]: up_audio(h, CAST / f"{k}.wav", k)
            if "prometrix_p" not in s["assets"]:
                p = REPO / "brand" / "prometrix_P_color.png"
                d = h.post(f"{BASE}/assets", files={"file": (p.name, p.read_bytes(), "image/png")}).json()["data"]
                s["assets"]["prometrix_p"] = d["id"]; save_state(); print("P", d["id"])
            p = OUT / f"{PIC_KEY}.mp4"
            d = h.post(f"{BASE}/clips/upload", files={"file": (p.name, p.read_bytes(), "video/mp4")}, timeout=900).json()["data"]
            s.setdefault("clips_up", {})[PIC_KEY] = d["id"]; save_state(); print("clip", d["id"], d.get("duration_seconds"))
        elif c == "save":
            t = build(); (OUT / "timeline.json").write_text(json.dumps(t, indent=1, ensure_ascii=False), encoding="utf-8")
            print(len(t["text"]), "texts", len(t["audio"]), "audio", len(t["overlay"]), "overlays, end", END)
            for x in t["text"]: print(f"  {x['start']:6.2f}-{x['end']:6.2f} {x['text'][:50]!r}")
            if "--dry" not in sys.argv:
                r = h.put(f"{BASE}/timeline", json={"timeline": t})
                print(r.status_code, r.json()["data"].get("duration_seconds") if r.status_code == 200 else r.text[:400])
