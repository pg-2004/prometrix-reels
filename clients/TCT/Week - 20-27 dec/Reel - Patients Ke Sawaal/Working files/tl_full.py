"""CAST timeline for the full TCT "Patients ke sawaal, Dr. Tara ke jawaab" reel (project in state.json).
Picture out/pic_full.mp4 (build.py pic). On top, as CAST items: the TCT logo, Hinglish + English subtitles, the
"animated character" label, the welcome line, the disclosure, one voice item per section and the music bed.
  python tl_full.py upload        -> uploads the picture, the voices and the bed (once each)
  python tl_full.py save [--dry]  -> writes the timeline (out/timeline_full.json too)
Export: cd <CAST backend>; venv python <here>/cast_export.py <project_id> <out.mp4>"""
import json, subprocess, sys
from pathlib import Path
import httpx
from cast_paths import FFMPEG
import build as B

HERE = Path(__file__).parent; ST = HERE / "state.json"; OUT = HERE / "out"; CAST = OUT / "cast"
s = json.loads(ST.read_text()); BASE = f"http://localhost:3001/api/reel-lab/projects/{s['project_id']}"
def save_state(): ST.write_text(json.dumps(s, indent=2))
INK, TEAL, GREY = "#1A1A18", "#17857E", "#8A867C"
END = round(B.TOTAL / B.FPS, 3)
T = {k: B.BY[k]["t0"] for k in B.BY}
VOICES = {"v_hook_bholu": 0.0, **{f"v_{k}": T[k] for k in B.CLINIC}, "v_welcome": T["welcome"]}
DISCLOSURE = ["[Dr. Neeraj — qualifications · registration no.]", "[Dr. Payal — qualifications · registration no.]",
              "Dr. Tara is an animated character.", "Health awareness only, not a diagnosis. Animation made with AI."]

# hook subtitles in reel time (same as the sample)
HOOK_SUBS = [
    (0.55, 2.45, "Daanton aur aankhon ke kuch sawaal…", "Some questions about teeth and eyes…"),
    (2.45, 3.95, "…jo sab poochhte hain.", "…that everyone asks."),
    (3.95, 6.08, "Chalo, The Caring Touch Clinic mein…", "Come, at The Caring Touch Clinic…"),
    (6.08, 8.0, "…Dr. Tara se jawaab lete hain.", "…let's get answers from Dr. Tara."),
]
# clinic subtitles: (section, first word, last word, Hinglish, English); times come from the word timings
SUBS = [
    ("q1a", 0, 6, "Brush karte waqt masoodon se khoon aaye…", "If your gums bleed when you brush…"),
    ("q1a", 7, 9, "…toh kya karein?", "…what should you do?"),
    ("q1a", 10, 14, "Brush karna band mat kijiye.", "Don't stop brushing."),
    ("q1a", 15, 20, "Naram brush se, halke haath se…", "With a soft brush, a gentle hand…"),
    ("q1a", 21, 24, "…din mein do baar.", "…twice a day."),
    ("q1b", 0, 4, "Khoon aksar masoodon ki sujan ka", "Bleeding is often the first sign"),
    ("q1b", 5, 9, "pehla nishaan hota hai…", "of swollen gums…"),
    ("q1b", 10, 14, "…isliye dentist ko zaroor dikhaiye.", "…so do see a dentist."),
    ("q2a", 0, 4, "Bachchon ki aankhein pehli baar…", "A child's eyes, for the first time…"),
    ("q2a", 5, 7, "…kab check karwaayein?", "…when should they be checked?"),
    ("q2a", 8, 14, "Teen se paanch saal ki umar mein,", "Between the ages of three and five,"),
    ("q2a", 15, 19, "school shuru hone se pehle…", "before school starts…"),
    ("q2a", 20, 22, "…ek baar zaroor.", "…at least once."),
    ("q2b", 0, 2, "Aur agar bachcha…", "And if a child…"),
    ("q2b", 3, 8, "TV ke bahut paas baithta hai,", "sits very close to the TV,"),
    ("q2b", 9, 12, "ya aankhein sikodta hai…", "or squints…"),
    ("q2b", 13, 16, "…toh pehle hi dikhaiye.", "…get them checked sooner."),
    ("q3a", 0, 4, "Daant ka check-up aur safaai…", "A dental check-up and cleaning…"),
    ("q3a", 5, 7, "…kitni baar karwaayein?", "…how often?"),
    ("q3a", 8, 14, "Sabke liye ek hi niyam nahi hai.", "There's no single rule for everyone."),
    ("q3a", 15, 19, "Kisi ko teen mahine mein,", "Some need it every three months,"),
    ("q3a", 20, 25, "kisi ko saal-do saal mein.", "some every year or two."),
    ("q3b", 0, 4, "Aapke daant aur masoode dekh kar…", "After looking at your teeth and gums…"),
    ("q3b", 5, 11, "…dentist batayenge ki aapko kab aana hai.", "…your dentist will tell you when to come."),
    ("close", 0, 4, "Aapka bhi koi sawaal ho…", "If you have a question too…"),
    ("close", 5, 9, "…toh clinic aakar zaroor poochiye.", "…come to the clinic and ask."),
]


def sub_times():
    out = []
    for n, (sec, a, b, hi, en) in enumerate(SUBS):
        lo, hi_t = T[sec], B.sec_end(sec)
        ra = max(lo, B.word(sec, a) - 0.15)
        rb = min(hi_t, B.word_end(sec, b) + 0.35)
        if n + 1 < len(SUBS):
            nsec, na = SUBS[n + 1][0], SUBS[n + 1][1]
            rb = min(rb, max(T[nsec], B.word(nsec, na) - 0.15))
        out.append((ra, rb, hi, en))
    return out


def text(i, txt, a, b, y, em, **kw):
    d = {"id": f"t_{i}", "text": txt, "start": round(a, 3), "end": round(b, 3), "x": 0.5, "y": y, "w": 0.92, "em": em, "font": "times",
         "align": "bottom", "text_align": "center", "color": INK, "italic": False, "shadow": False, "stroke": 0.0,
         "stroke_color": "#000000", "background": False, "bg_color": "#000000", "bg_opacity": 0.0, "track": 0}
    d.update(kw); return d


def build():
    video = [{"id": "v_pic", "clip_id": s["clips_up"]["pic_full"], "trim_in": 0.0, "trim_out": round(END + 0.001, 3),
              "volume": 1.0, "muted": True, "transition": {"type": "cut", "duration": 0}}]
    txt = []
    for n, (a, b, hi, en) in enumerate([(a, b, h, e) for a, b, h, e in HOOK_SUBS] + sub_times()):
        txt.append(text(f"s{n:02d}", hi, a, b, 0.912, 0.05, track=0))
        txt.append(text(f"e{n:02d}", en, a, b, 0.952, 0.036, color=TEAL, italic=True, track=1))
    tw = T["welcome"]; ww = B.WORDS["welcome"]
    txt.append(text("welcome", "Welcome to The Caring Touch!", tw + ww[0][1] - 0.1, T["end"], 0.93, 0.06, track=0))
    txt.append(text("animated", "Animated character", T["q1a"], T["welcome"], 0.022, 0.028, color=GREY,
                    italic=True, track=2, align="top", text_align="left"))
    txt.append(text("disclosure", "\n".join(DISCLOSURE), T["end"] + 1.0, END, 0.955, 0.024, font="poppins", color=GREY, w=0.94, track=0))
    overlay = [
        {"id": "o_logo", "asset_id": s["assets"]["logo"], "start": 0.0, "end": round(T["welcome"], 3), "full": False,
         "x": 0.5, "y": 0.062, "w": 0.25, "opacity": 1.0, "track": 3},
        {"id": "o_logo_welcome", "asset_id": s["assets"]["logo"], "start": round(T["welcome"], 3), "end": round(T["end"], 3), "full": False,
         "x": 0.5, "y": 0.135, "w": 0.4, "opacity": 1.0, "track": 3},
        {"id": "o_logo_end", "asset_id": s["assets"]["logo"], "start": round(T["end"], 3), "end": END, "full": False,
         "x": 0.5, "y": 0.27, "w": 0.52, "opacity": 1.0, "track": 3},
    ]
    aud = [{"id": f"a_{k}", "asset_id": s["audio"][k], "start": round(t0, 3), "trim_in": 0.0, "trim_out": s["audio_dur"][k],
            "volume": 1.0, "fade_in": 0.0, "fade_out": 0.0} for k, t0 in VOICES.items()]
    aud.append({"id": "a_bed", "asset_id": s["audio"]["bed"], "start": 0.0, "trim_in": 0.0, "trim_out": s["audio_dur"]["bed"],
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
            for k in list(VOICES) + ["bed"]:
                if k == "v_hook_bholu": continue                      # uploaded with the sample
                up_audio(h, CAST / f"{k}.wav", k)
            p = OUT / "pic_full.mp4"
            d = h.post(f"{BASE}/clips/upload", files={"file": (p.name, p.read_bytes(), "video/mp4")}, timeout=900).json()["data"]
            s.setdefault("clips_up", {})["pic_full"] = d["id"]; save_state(); print("clip", d["id"], d.get("duration_seconds"))
        elif c == "save":
            t = build(); (OUT / "timeline_full.json").write_text(json.dumps(t, indent=1, ensure_ascii=False), encoding="utf-8")
            print(len(t["text"]), "texts", len(t["audio"]), "audio", len(t["overlay"]), "overlays, end", END)
            if "--dry" not in sys.argv:
                r = h.put(f"{BASE}/timeline", json={"timeline": t})
                print(r.status_code, r.json()["data"].get("duration_seconds") if r.status_code == 200 else r.text[:400])
