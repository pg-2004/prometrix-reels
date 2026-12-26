"""Timeline for the Creative Hands Gold Foil teaser (9.4 s): gold-foil montage + typed note card + poster last frame + music. python tl.py"""
import json
from pathlib import Path
import httpx
HERE = Path(__file__).parent; ST = HERE / "state.json"; G = HERE / "graphics"
s = json.loads(ST.read_text()); BASE = f"http://localhost:3001/api/reel-lab/projects/{s['project_id']}"
c = httpx.Client(timeout=180)


def up(path, key, kind):
    if key in s["assets"]: return s["assets"][key]
    mime = {"img": "image/png", "mp3": "audio/mpeg"}[kind]
    r = c.post(f"{BASE}/assets" if kind == "img" else f"{BASE}/assets/audio", files={"file": (path.name, path.read_bytes(), mime)}); r.raise_for_status()
    s["assets"][key] = r.json()["data"]["id"]; ST.write_text(json.dumps(s, indent=2)); print("up", key); return s["assets"][key]


SEG = [("g1", 2.0, 3.1), ("D", 1.5, 2.6), ("g2", 3.5, 4.6), ("E", 2.6, 3.7), ("D", 4.5, 5.6), ("F", 1.4, 2.5)]   # 6 x 1.1 s of gold-foil work
MONT = round(sum(o - i for _, i, o in SEG), 3)            # 6.6
END_LEN = 2.8; END_AT = MONT; TOTAL = round(END_AT + END_LEN, 3)   # poster from 6.6, total 9.4
NOTE_T = [0.30, 0.75, 1.20, 1.60, 2.20, 2.80, 3.60, 4.40, 5.20]      # word steps (cumulative text on a transparent layer)
OVER = 0.12; COVER_END = round(MONT + 0.1, 3)                          # layers outlive the cut by 0.1 s; the poster overlay covers them

ids = {f"word_{i+1}": up(G / f"word_{i+1}.png", f"word_{i+1}", "img") for i in range(len(NOTE_T))}
ids["card_base"] = up(G / "card_base.png", "card_base", "img")
ids["logo_box"] = up(G / "logo_box.png", "logo_box", "img"); ids["end_frame"] = up(G / "end_frame.png", "end_frame", "img")
music = up(HERE / "out" / "music_trim.mp3", "music", "mp3")

tr = {"type": "cut", "duration": 0.1}
video = [{"id": f"v{i}_{k}", "clip_id": s["clips"][k], "trim_in": ti, "trim_out": to, "volume": 0.0, "muted": True, "transition": tr} for i, (k, ti, to) in enumerate(SEG)]
video.append({"id": "v_end", "asset_id": ids["end_frame"], "trim_in": 0, "trim_out": END_LEN, "transition": tr})
overlay = [{"id": "o_logo", "track": 0, "asset_id": ids["logo_box"], "full": False, "start": 0.0, "end": COVER_END, "x": 0.16, "y": 0.10, "w": 0.257, "opacity": 1.0},
           {"id": "o_card", "track": 1, "asset_id": ids["card_base"], "full": False, "start": 0.0, "end": COVER_END, "x": 0.5, "y": 0.5, "w": 1.0, "opacity": 1.0}]
for i, t0 in enumerate(NOTE_T):
    end = round(NOTE_T[i + 1] + OVER, 3) if i + 1 < len(NOTE_T) else COVER_END
    overlay.append({"id": f"o_word{i+1}", "track": 2 + (i % 2), "asset_id": ids[f"word_{i+1}"], "full": False, "start": t0, "end": end, "x": 0.5, "y": 0.5, "w": 1.0, "opacity": 1.0})
overlay.append({"id": "o_poster", "track": 4, "asset_id": ids["end_frame"], "full": False, "start": END_AT, "end": TOTAL, "x": 0.5, "y": 0.5, "w": 1.0, "opacity": 1.0})
audio = [{"id": "a_music", "asset_id": music, "start": 0.0, "trim_in": 0.0, "trim_out": TOTAL, "volume": 1.0, "fade_in": 0.0, "fade_out": 0.6}]
tl = {"version": 2, "video": video, "text": [], "audio": audio, "overlay": overlay, "captions": {"enabled": False, "asset_id": None, "style": "clean", "font": "poppins"}}
r = c.put(f"{BASE}/timeline", json={"timeline": tl}); r.raise_for_status(); d = r.json()["data"]
print("duration", d["duration_seconds"], "expected", TOTAL, "overlays", len(overlay))
