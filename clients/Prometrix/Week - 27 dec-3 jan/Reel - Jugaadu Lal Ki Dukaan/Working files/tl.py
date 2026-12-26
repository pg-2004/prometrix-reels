"""Timeline for the Jugaadu Lal opening sample (about 17.5 s): hook chaos -> freeze-frame + iris -> 7 AM shutter gag -> Instagram gag -> '3 views' phone.
python tl.py   (uploads local clips, sounds and bursts once; ids kept in state.json)"""
import json
from pathlib import Path
import httpx
HERE = Path(__file__).parent; ST = HERE / "state.json"; OUT = HERE / "out"; G = HERE / "graphics"; SFX = HERE / "sfx"
s = json.loads(ST.read_text()); BASE = f"http://localhost:3001/api/reel-lab/projects/{s['project_id']}"
c = httpx.Client(timeout=600)


def save(): ST.write_text(json.dumps(s, indent=2))


def up_clip(key, path):
    if key in s["clips"]: return s["clips"][key]
    d = c.post(f"{BASE}/clips/upload", files={"file": (path.name, path.read_bytes(), "video/mp4")}).json()["data"]
    s["clips"][key] = d["id"]; save(); print("clip", key); return d["id"]


def up(key, path):
    if key in s["assets"]: return s["assets"][key]
    img = path.suffix == ".png"
    r = c.post(f"{BASE}/assets" if img else f"{BASE}/assets/audio", files={"file": (path.name, path.read_bytes(), "image/png" if img else "audio/mpeg")}); r.raise_for_status()
    s["assets"][key] = r.json()["data"]["id"]; save(); print("asset", key); return s["assets"][key]


for k, f in (("A_freeze", "A_freeze.mp4"), ("B_iris", "B_iris.mp4"), ("E_phone", "E_phone.mp4")): up_clip(k, OUT / f)
for n in ("scratch", "rooster", "trombone", "whoosh", "pop", "bonk", "iris", "ding", "dhad"): up(f"sfx_{n}", SFX / f"el_{n}.mp3")
up("music", OUT / "music_1.mp3")
for n in ("dhad", "dhamm", "bonk"): up(f"burst_{n}", G / f"burst_{n}.png")

# ---- picture: (clip key, trim_in, trim_out) played back to back, hard cuts
SEG = [("A", 0.0, 3.6), ("A_freeze", 0.0, 1.292), ("B_iris", 0.0, 0.5), ("B", 1.0, 5.6), ("D", 0.3, 5.0), ("E_phone", 0.0, 2.792)]
starts, t = {}, 0.0
for k, a, b in SEG: starts[k] = t; t = round(t + b - a, 3)
TOTAL = t
def at(k, src_t):   # reel time of a moment in a clip's own time
    k0, a = next((kk, aa) for kk, aa, _ in SEG if kk == k); return round(starts[k] + src_t - a, 3)

video = [{"id": f"v{i}_{k}", "clip_id": s["clips"][k], "trim_in": a, "trim_out": b, "volume": 1.0, "muted": False, "transition": {"type": "cut", "duration": 0.1}}
         for i, (k, a, b) in enumerate(SEG)]

KICK, LAND, BONK = at("B", 2.2), at("B", 4.5), at("D", 4.2)
E0 = starts["E_phone"]; FZ = starts["A_freeze"]


def text(i, txt, a, b, y, em, **kw):
    d = {"id": f"t_{i}", "text": txt, "start": a, "end": b, "x": 0.5, "y": y, "w": 0.9, "em": em, "font": "biryani", "align": "center", "text_align": "center",
         "color": "#FFFFFF", "italic": False, "shadow": True, "stroke": 0.007, "stroke_color": "#2A160C", "background": False, "bg_color": "#000000", "bg_opacity": 0.0, "track": 2}
    d.update(kw); return d


texts = [text("hook1", "Ek aadmi…", 0.25, FZ, 0.88, 0.085),
         text("hook2", "Ek aadmi.\nPoora business.", FZ, FZ + 0.8, 0.86, 0.09, color="#FFD400"),
         text("time", "Subah 7 baje", starts["B_iris"] + 0.15, KICK - 0.3, 0.075, 0.072, x=0.34, w=0.6, align="top", text_align="left"),
         text("mkt", "Aur marketing?\nWoh bhi khud.", starts["D"] + 0.1, starts["D"] + 1.9, 0.86, 0.075)]


def ov(i, key, a, b, x, y, w): return {"id": f"o_{i}", "track": 0, "asset_id": s["assets"][key], "full": False, "start": a, "end": b, "x": x, "y": y, "w": w, "opacity": 1.0}


overlay = [ov("dhad", "burst_dhad", KICK, KICK + 0.45, 0.66, 0.52, 0.42),
           ov("dhamm", "burst_dhamm", LAND, LAND + 0.5, 0.5, 0.74, 0.48),
           ov("bonk", "burst_bonk", BONK, BONK + 0.45, 0.70, 0.50, 0.40)]


def snd(i, key, start, vol=1.0, dur=None, fade_out=0.0, trim_in=0.0):
    return {"id": f"a_{i}", "asset_id": s["assets"][key], "start": round(start, 3), "trim_in": trim_in, "trim_out": round(trim_in + dur, 3) if dur else 30.0,
            "volume": vol, "fade_in": 0.0, "fade_out": fade_out}


audio = [snd("m1", "music", 0.0, 0.32, dur=FZ - 0.02, fade_out=0.05),                 # music cut dead by the record scratch
         snd("scratch", "sfx_scratch", FZ - 0.05, 0.9, dur=0.9),
         snd("pop", "sfx_pop", FZ + 0.02, 0.6),
         snd("iris", "sfx_iris", FZ + 0.75, 0.7),
         snd("rooster", "sfx_rooster", starts["B_iris"] - 0.05, 0.75),
         snd("m2", "music", starts["B_iris"] + 0.9, 0.28, dur=E0 - starts["B_iris"] - 0.9, fade_out=0.15, trim_in=8.0),
         snd("dhad", "sfx_dhad", KICK - 0.02, 0.8),
         snd("bonk", "sfx_bonk", BONK - 0.02, 0.9),
         snd("ding", "sfx_ding", E0 + 0.05, 0.7),
         snd("pop2", "sfx_pop", E0 + 1.0, 0.6),
         snd("trombone", "sfx_trombone", E0 + 0.55, 0.85, dur=TOTAL - E0 - 0.55, fade_out=0.25)]

tl = {"version": 2, "video": video, "text": texts, "audio": audio, "overlay": overlay, "captions": {"enabled": False, "asset_id": None, "style": "clean", "font": "poppins"}}
r = c.put(f"{BASE}/timeline", json={"timeline": tl}); r.raise_for_status(); d = r.json()["data"]
print("duration", d.get("duration_seconds"), "expected", TOTAL, "| kick", KICK, "land", LAND, "bonk", BONK)
