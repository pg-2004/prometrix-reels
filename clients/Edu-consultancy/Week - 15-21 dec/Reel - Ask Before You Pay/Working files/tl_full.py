"""Full CAST timeline for "Ask before you pay": the 29 s take (clip1 + 2 extends, with 2 cuts) + closing wide clip + end card.
Times below are TAKE / CLOSING-CLIP times from the medium-Whisper transcripts; out() maps take time to timeline time.
Run: <CAST venv python> tl_full.py"""
import json
from pathlib import Path
import httpx
from PIL import Image

HERE = Path(__file__).parent; ST = HERE / "state.json"; G = HERE / "graphics" / "gfx"
s = json.loads(ST.read_text()); BASE = f"http://localhost:3001/api/reel-lab/projects/{s['project_id']}"
c = httpx.Client(timeout=120)

# --- the take (ext2 holds clip1 + both extends), cut on 24 fps frames in silences ---
TAKE = s["clips"]["ext2"]
SEGS = [(0.0, 7.625),      # ... "this exact course,"   (frame 183)
        (8.791, 24.333),   # "approved?" ... "or just popular?"   (cuts the 2nd "exact course", frames 183-210)
        (25.625, 28.75)]   # "Not sure how to check? We check it with you."   (cuts a stray "so" at 25.0, frames 584-614)
def out(t):
    """Take time -> timeline time."""
    acc = 0.0
    for a, b in SEGS:
        if t < b: return round(acc + max(0.0, t - a), 3)
        acc += b - a
    return round(acc, 3)
TAKE_LEN = round(sum(b - a for a, b in SEGS), 3)

# --- the closing wide clip ---
CLOSE = s["clips"][s["closing_key"]]; C_IN, C_OUT = s["closing_cut"]  # trims (24 fps frames)
C0 = TAKE_LEN                       # where the closing clip starts on the timeline
CW = s["closing_words"]             # closing-clip word times: free, call, end
CARD_AT = round(C0 + (C_OUT - C_IN) - 0.5, 3)   # end card crossfades in over the last 0.5 s
CARD_LEN = 3.0
Y = 0.875                           # bottom band (keeps his face and gestures clear)


def wpx(name): return Image.open(G / f"{name}.png").width / 2 / 1080


def cl(t): return round(C0 + t - C_IN, 3)


OV = {  # name: (start, end, x, y, w)
    "logo_box": (0.0, CARD_AT, 0.895, 0.085, 0.12),
    "hook": (0.0, out(4.40), 0.5, Y, wpx("hook")),
    "q1": (out(4.40), out(10.60), 0.5, Y, wpx("q1")),
    "q2": (out(10.60), out(15.88), 0.5, Y, wpx("q2")),
    "q3": (out(15.88), out(20.14), 0.5, Y, wpx("q3")),
    "q4": (out(20.14), out(24.333), 0.5, Y, wpx("q4")),
    "check_with_you": (out(27.30), cl(CW["free"]) - 0.05, 0.5, Y, wpx("check_with_you")),
    "free": (cl(CW["free"]) - 0.05, cl(CW["call"]), 0.5, Y, wpx("free")),
    "cta": (cl(CW["call"]), CARD_AT, 0.5, Y, wpx("cta")),
}
POPS = ["q1", "q2", "q3", "q4", "check_with_you", "free", "cta"]


def up(name, kind):
    key = name if kind == "img" else f"snd_{name}"
    if key in s["assets"]: return s["assets"][key]
    p = G / (f"{name}.png" if kind == "img" else f"{name}.wav")
    url = f"{BASE}/assets" if kind == "img" else f"{BASE}/assets/audio"
    r = c.post(url, files={"file": (p.name, p.read_bytes(), "image/png" if kind == "img" else "audio/wav")}); r.raise_for_status()
    s["assets"][key] = r.json()["data"]["id"]; ST.write_text(json.dumps(s, indent=2)); print("up", key); return s["assets"][key]


ids = {n: up(n, "img") for n in list(OV) + ["end_card"]}; pop = up("pop", "wav"); chime = up("chime", "wav")
overlay = [{"id": f"o_{n}", "track": 0 if n == "logo_box" else 1 + (i % 2), "asset_id": ids[n], "full": False,
            "start": round(st, 3), "end": round(en, 3), "x": round(x, 4), "y": y, "w": round(w, 4), "opacity": 1.0}
           for i, (n, (st, en, x, y, w)) in enumerate(OV.items())]
def a(id_, asset, start, length, vol): return {"id": id_, "asset_id": asset, "start": round(start, 3), "trim_in": 0.0, "trim_out": length, "volume": vol, "fade_in": 0.0, "fade_out": 0.0}
audio = [a(f"a_pop_{n}", pop, OV[n][0], 0.4, 0.35) for n in POPS] + [a("a_chime", chime, CARD_AT + 0.1, 1.4, 0.5)]
video = [{"id": f"v_take_{i}", "clip_id": TAKE, "trim_in": x, "trim_out": y_, "volume": 1.0, "muted": False,
          "transition": {"type": "cut", "duration": 0.1}} for i, (x, y_) in enumerate(SEGS)]
video.append({"id": "v_close", "clip_id": CLOSE, "trim_in": C_IN, "trim_out": C_OUT, "volume": s.get("closing_volume", 1.0), "muted": False,
              "transition": {"type": "cut", "duration": 0.1}})
video.append({"id": "v_endcard", "asset_id": ids["end_card"], "trim_in": 0, "trim_out": CARD_LEN,
              "transition": {"type": "crossfade", "duration": 0.5}})
tl = {"version": 2, "video": video, "text": [], "audio": audio, "overlay": overlay,
      "captions": {"enabled": False, "asset_id": None, "style": "clean", "font": "poppins"}}
r = c.put(f"{BASE}/timeline", json={"timeline": tl}); r.raise_for_status()
d = r.json()["data"]; t = d["timeline"]
print("duration", d["duration_seconds"], "video", len(t["video"]), "overlays", len(t["overlay"]), "audio", len(t["audio"]))
for n, (st, en, *_ ) in OV.items(): print(f"  {n:15s} {st:6.2f}-{en:6.2f}")
