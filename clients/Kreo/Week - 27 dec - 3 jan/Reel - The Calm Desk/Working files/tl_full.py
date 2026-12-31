"""Full timeline for "The Calm Desk" (57.4 s). The opening (0-18.1 s) is the approved sample's cut; then Rohan's appointment, Anjali's bill +
prescription + reminder (each spoken task -> its real KreoPMS screen), the visitor's question, the reveal and the end card.
Each Omni segment carries its own Kanika/Saira speech-to-speech take at the same trim, so the lips stay in sync.
  python tl_full.py    (uploads anything not yet in state.json, then replaces the project timeline)"""
import json
from pathlib import Path
import httpx

HERE = Path(__file__).parent; ST = HERE / "state.json"; OUT = HERE / "out"; VO = OUT / "vo"
s = json.loads(ST.read_text()); BASE = f"http://localhost:3001/api/reel-lab/projects/{s['project_id']}"
c = httpx.Client(timeout=900)
PAD, ROOM, YEL = 0.35, 0.3, "#FFD400"


def up(path, key, kind):
    box = {"clip": "clips_up", "audio": "audio"}[kind]
    if key in s.get(box, {}): return s[box][key]
    url, mime = {"clip": ("clips/upload", "video/mp4"), "audio": ("assets/audio", "audio/wav" if path.suffix == ".wav" else "audio/mpeg")}[kind]
    d = c.post(f"{BASE}/{url}", files={"file": (path.name, path.read_bytes(), mime)}).json()["data"]
    s.setdefault(box, {})[key] = d["id"]; ST.write_text(json.dumps(s, indent=2)); print("up", key, d["id"]); return d["id"]


ins = {n: up(OUT / f"ins_{n}.mp4", f"ins_{n}", "clip") for n in ("reg", "bill", "rx", "rem", "end")}
vo = {"c2": up(VO / "r1_1.mp3", "vo_r1_1", "audio")} | {k: up(VO / f"r_{k}_1.mp3", f"vo_r_{k}_1", "audio") for k in ("c3", "c4", "c6", "c7", "c8")}
room = up(OUT / "room_c1.wav", "room_c1", "audio"); pad = up(OUT / "pad_full.wav", "pad_full", "audio")

# (key, source, trim_in, trim_out, room-tone volume or None). Source: an Omni clip key, or "ins:<name>".
SEG = [("A", "c1", 0.0, 5.0, None), ("B", "c2", 0.3, 3.7, ROOM), ("C", "ins:reg", 0.0, 8.1, None), ("D", "c2", 8.35, 9.95, ROOM),
       ("E", "c3", 0.6, 5.4, ROOM), ("F", "c4", 0.5, 4.3, ROOM), ("G", "ins:bill", 0.0, 2.7, None), ("H", "c4", 5.0, 6.8, ROOM),
       ("I", "ins:rx", 0.0, 2.5, None), ("J", "c6", 1.0, 7.4, ROOM), ("K", "ins:rem", 0.0, 2.5, None), ("L", "c7", 0.5, 5.4, 0.45),
       ("M", "c8", 1.0, 5.9, ROOM), ("N", "ins:end", 0.0, 5.0, None)]
VO_TAIL = {"B": 9.0, "F": 4.5}          # these voices run on over the following insert (J-cut): her sentence ends on the screen
at, video, audio, starts = 0.0, [], [], {}
for i, (k, src, a, b, room_v) in enumerate(SEG):
    clip = ins[src[4:]] if src.startswith("ins:") else s["clips"][src]
    video.append({"id": f"v_{k}", "clip_id": clip, "trim_in": a, "trim_out": b, "volume": 0.0, "muted": True, "transition": {"type": "cut", "duration": 0}})
    starts[k] = at
    if src in vo and k != "D":                # D is her silent nod (the take was cut at 9.3 s)
        audio.append({"id": f"a_vo_{k}", "asset_id": vo[src], "start": round(at, 3), "trim_in": a, "trim_out": VO_TAIL.get(k, b), "volume": 1.0, "fade_in": 0.02, "fade_out": 0.08})
    if room_v and src != "c1":
        ln = min(b - a, 5.9); off = (i * 0.37) % max(0.01, 6.0 - ln)
        audio.append({"id": f"a_room_{k}", "asset_id": room, "start": round(at, 3), "trim_in": round(off, 3), "trim_out": round(off + ln, 3), "volume": room_v, "fade_in": 0.15, "fade_out": 0.3})
    at += b - a
END = round(at, 3)
audio += [{"id": "a_room_A", "asset_id": room, "start": 0.0, "trim_in": 0.0, "trim_out": 5.0, "volume": 0.8, "fade_in": 0.3, "fade_out": 0.3},
          {"id": "a_pad", "asset_id": pad, "start": 0.0, "trim_in": 0.0, "trim_out": END, "volume": PAD, "fade_in": 0.0, "fade_out": 0.6}]


def T(i, txt, a, b, y=0.90, em=0.07, color="#FFFFFF"):
    return {"id": f"t_{i}", "text": txt, "start": round(a, 3), "end": round(b, 3), "x": 0.5, "y": y, "w": 0.9, "em": em, "font": "times", "align": "center",
            "text_align": "center", "color": color, "italic": False, "shadow": True, "stroke": 0.003, "stroke_color": "#0A0F1A", "background": False,
            "bg_color": "#000000", "bg_opacity": 0.0, "track": 1}


def sh(k, seg_trim_in): return starts[k] - seg_trim_in     # clip time -> reel time for segment k
B, E, F, H, J, L, M = sh("B", 0.3), sh("E", 0.6), sh("F", 0.5), sh("H", 5.0), sh("J", 1.0), sh("L", 0.5), sh("M", 1.0)
text = [T("hook1", "11 AM. Monday.", 0.4, 2.5, em=0.085), T("hook2", "Rush hour.", 2.7, 5.0, em=0.085),
        T("s1", "Rohan Khanna, 41, male.", B + 0.88, B + 3.5), T("s2", "Fever and cough, three days.", B + 3.94, B + 5.6),
        T("s3", "Book him today, 12:15,", B + 6.13, B + 7.55), T("s4", "with Dr. Neha.", B + 7.55, B + 8.6),
        T("e1", "Your appointment is at 12:15.", E + 1.0, E + 2.95, color=YEL), T("e2", "Please wait a little.", E + 3.6, E + 4.75, color=YEL),
        T("f1", "Consultation done.", F + 1.1, F + 2.15), T("f2", "Send her bill on WhatsApp.", F + 2.6, F + 4.3),
        T("h1", "And send her prescription too.", H + 5.15, H + 6.65),
        T("j1", "Your bill and prescription", J + 1.4, J + 2.75, color=YEL), T("j2", "are on your WhatsApp.", J + 2.75, J + 3.95, color=YEL),
        T("j3", "You'll get a reminder", J + 4.4, J + 5.3, color=YEL), T("j4", "for your next check-up.", J + 5.3, J + 6.45, color=YEL),
        T("l1", "This crowd…", L + 0.9, L + 2.2, color=YEL), T("l2", "and you're this relaxed?", L + 2.35, L + 3.85, color=YEL),
        T("l3", "How?", L + 3.95, L + 4.9, color=YEL),
        T("m1", "I just say it.", M + 1.45, M + 2.8, color=YEL), T("m2", "KreoHealth does the rest.", M + 2.95, M + 4.9, color=YEL)]
tl = {"version": 2, "video": video, "text": text, "audio": audio, "overlay": [], "captions": {"enabled": False, "asset_id": None, "style": "clean", "font": "poppins"}}
r = c.put(f"{BASE}/timeline", json={"timeline": tl}); r.raise_for_status()
print("duration", r.json()["data"]["duration_seconds"], "end", END, {k: round(v, 2) for k, v in starts.items()})
