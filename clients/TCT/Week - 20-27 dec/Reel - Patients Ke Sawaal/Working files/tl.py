"""CAST timeline for the TCT "Patients ke sawaal" opening sample (project in state.json).
Picture out/pic_sample.mp4 (sample.py pic); on top as CAST items: the TCT logo, Hinglish + English subtitles,
the "animated character" label, one voice item per section and the music bed.
  python tl.py upload <smiley>    -> uploads the picture (once), the bed (once) and that Smiley version's voices
  python tl.py save <smiley>      -> writes the timeline using that Smiley version
Export: cd <CAST backend>; venv python <here>/cast_export.py <project_id> <out.mp4>"""
import json, subprocess, sys
from pathlib import Path
import httpx
from cast_paths import FFMPEG
import sample as S

HERE = Path(__file__).parent; ST = HERE / "state.json"; OUT = HERE / "out"; CAST = OUT / "cast"
s = json.loads(ST.read_text()); BASE = f"http://localhost:3001/api/reel-lab/projects/{s['project_id']}"
def save_state(): ST.write_text(json.dumps(s, indent=2))
INK, TEAL, GREY = "#1A1A18", "#17857E", "#8A867C"
END = round(S.TOTAL / S.FPS, 3)

# subtitles: (section, start, end in the section's own clip time, Hinglish, English)
SUBS = [
    ("hook", 0.55, 2.45, "Daanton aur aankhon ke kuch sawaal…", "Some questions about teeth and eyes…"),
    ("hook", 2.45, 3.95, "…jo sab poochhte hain.", "…that everyone asks."),
    ("hook", 3.95, 6.08, "Chalo, The Caring Touch Clinic mein…", "Come, at The Caring Touch Clinic…"),
    ("hook", 6.08, 8.0, "…Dr. Tara se jawaab lete hain.", "…let's get answers from Dr. Tara."),
    ("q1a", 0.5, 2.4, "Brush karte waqt masoodon se khoon aaye…", "If your gums bleed when you brush…"),
    ("q1a", 2.4, 4.4, "…toh kya karein?", "…what should you do?"),
    ("q1a", 4.95, 6.667, "Brush karna band mat kijiye.", "Don't stop brushing."),
]


def text(i, txt, a, b, y, em, **kw):
    d = {"id": f"t_{i}", "text": txt, "start": round(a, 3), "end": round(b, 3), "x": 0.5, "y": y, "w": 0.92, "em": em, "font": "times",
         "align": "bottom", "text_align": "center", "color": INK, "italic": False, "shadow": False, "stroke": 0.0,
         "stroke_color": "#000000", "background": False, "bg_color": "#000000", "bg_opacity": 0.0, "track": 0}
    d.update(kw); return d


def build(smiley):
    video = [{"id": "v_pic", "clip_id": s["clips_up"]["pic_sample"], "trim_in": 0.0, "trim_out": round(END + 0.001, 3),
              "volume": 1.0, "muted": True, "transition": {"type": "cut", "duration": 0}}]
    txt = []
    for n, (sec, a, b, hi, en) in enumerate(SUBS):
        ra, rb = S.at(sec, max(a, S.BY[sec]["off"])), min(S.at(sec, b), END)
        txt.append(text(f"s{n:02d}", hi, ra, rb, 0.912, 0.05, track=0))
        txt.append(text(f"e{n:02d}", en, ra, rb, 0.952, 0.036, color=TEAL, italic=True, track=1))
    txt.append(text("animated", "Animated character", S.BY["q1a"]["t0"], END, 0.022, 0.028, color=GREY,
                    italic=True, track=2, align="top", text_align="left"))
    overlay = [{"id": "o_logo", "asset_id": s["assets"]["logo"], "start": 0.0, "end": END, "full": False,
                "x": 0.5, "y": 0.062, "w": 0.25, "opacity": 1.0, "track": 3}]
    aud = []
    for k in ("hook", "q1a"):
        key = f"v_{k}_{smiley}"
        aud.append({"id": f"a_{k}", "asset_id": s["audio"][key], "start": round(S.BY[k]["t0"], 3), "trim_in": 0.0,
                    "trim_out": s["audio_dur"][key], "volume": 1.0, "fade_in": 0.0, "fade_out": 0.12 if k == "q1a" else 0.0})
    aud.append({"id": "a_bed", "asset_id": s["audio"]["bed_sample"], "start": 0.0, "trim_in": 0.0, "trim_out": s["audio_dur"]["bed_sample"],
                "volume": 1.0, "fade_in": 0.0, "fade_out": 0.0})
    return {"version": 2, "video": video, "text": txt, "audio": aud, "overlay": overlay, "captions": {"enabled": False}}


def dur(p):
    out = subprocess.run([FFMPEG, "-i", str(p)], capture_output=True, text=True).stderr
    h, m, sec = out.split("Duration: ")[1].split(",")[0].split(":"); return round(int(h) * 3600 + int(m) * 60 + float(sec), 3)


def up_audio(h, path, key):
    a = h.post(f"{BASE}/assets/audio", files={"file": (path.name, path.read_bytes(), "audio/wav")}, timeout=300).json()["data"]
    s.setdefault("audio", {})[key] = a["id"]; s.setdefault("audio_dur", {})[key] = dur(path); save_state(); print(key, a["id"], s["audio_dur"][key])


if __name__ == "__main__":
    c, smiley = sys.argv[1], sys.argv[2]
    with httpx.Client(timeout=300) as h:
        if c == "upload":
            if "pic_sample" not in s.get("clips_up", {}):
                p = OUT / "pic_sample.mp4"
                d = h.post(f"{BASE}/clips/upload", files={"file": (p.name, p.read_bytes(), "video/mp4")}, timeout=900).json()["data"]
                s.setdefault("clips_up", {})["pic_sample"] = d["id"]; save_state(); print("clip", d["id"], d.get("duration_seconds"))
            if "bed_sample" not in s.get("audio", {}): up_audio(h, CAST / "bed_sample.wav", "bed_sample")
            for k in ("hook", "q1a"):
                key = f"v_{k}_{smiley}"
                if key not in s.get("audio", {}): up_audio(h, CAST / f"{key}.wav", key)
        elif c == "save":
            t = build(smiley); (OUT / "timeline.json").write_text(json.dumps(t, indent=1, ensure_ascii=False), encoding="utf-8")
            r = h.put(f"{BASE}/timeline", json={"timeline": t})
            print(r.status_code, r.json()["data"].get("duration_seconds") if r.status_code == 200 else r.text[:400])
