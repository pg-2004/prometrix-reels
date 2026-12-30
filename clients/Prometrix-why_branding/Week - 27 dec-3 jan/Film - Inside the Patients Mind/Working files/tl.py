"""Builds the Inside the Patient's Mind timeline in this film's own Reel Lab project (state.json). Run ONE at a time.
  python tl.py up-audio <file> <key> | up-img <png> <key> | up-pic <mp4> <key> | save sample
Export: python cast_export.py <project_id> out/<name>.mp4"""
import json, sys
from pathlib import Path
import httpx
HERE = Path(__file__).parent; ST = HERE / "state.json"; s = json.loads(ST.read_text()); BASE = f"http://localhost:3001/api/reel-lab/projects/{s['project_id']}"
def save_state(): ST.write_text(json.dumps(s, indent=2))
# Voice: Kishan (leader voice after the owner's feedback on sample v1), v3 stability 0.5, no tag; whole takes, pauses untouched.
# (audio key, start on film, trim in, trim out). make_timing.py turns this + stt_words.json into stage/words.js.
# Opening sample v3 (30 Dec): Robby, the owner's pick from the news-voice round; s1 take sped 1.08x. Kishan (v2) was kishan_s0_2 / kishan_s1_1.
VO_SAMPLE = [("robby_s0_1", 3.80, 0.00, 24.45), ("robby_s1_2_f108", 32.80, 0.00, 42.10)]
# Full film: only the real takes in vo_plan.json are placed; placeholder sections stay silent (music only) until the owner approves the voice.
TAKE_LEN = {k: b for k, _, _, b in VO_SAMPLE}
def vo_items(kind):
    if kind.startswith("sample"): return VO_SAMPLE
    plan = json.loads((HERE / "vo_plan.json").read_text())["plan"]
    return [(p["take"], p["start"], p["trim_in"], p["trim_out"] or s.get("dur", {}).get(p["take"]) or TAKE_LEN[p["take"]]) for p in plan if p["kind"] == "real"]
CUES = json.loads((HERE / "out" / "cues.json").read_text()) if (HERE / "out" / "cues.json").exists() else {}
SAMPLE_END = CUES.get("len", 75.0)
PAD = 0.30; SFX = 0.40


def img(i, key, a, b, y, w, x=0.5, tr=2, op=1.0): return {"id": f"o_{i}", "asset_id": s["assets"][key], "start": a, "end": b, "full": False, "x": x, "y": y, "w": round(w, 4), "opacity": op, "track": tr}


def build(kind):
    end = s["dur"][f"stage_{kind}"] if kind.startswith("sample") else SAMPLE_END
    fo = 1.2 if kind.startswith("sample") else 0.0
    video = [{"id": "v_stage", "clip_id": s["clips_up"][f"stage_{kind}"], "trim_in": 0.0, "trim_out": end, "volume": 0.0, "muted": True, "transition": {"type": "cut", "duration": 0}}]
    aud = [{"id": f"a_vo{n}", "asset_id": s["audio"][k], "start": t, "trim_in": a, "trim_out": b, "volume": 1.0, "fade_in": 0.02, "fade_out": 0.05} for n, (k, t, a, b) in enumerate(vo_items(kind))]
    aud += [{"id": "a_pad", "asset_id": s["audio"][f"pad_{kind}"], "start": 0.0, "trim_in": 0.0, "trim_out": end, "volume": PAD, "fade_in": 0.0, "fade_out": fo},
            {"id": "a_sfx", "asset_id": s["audio"][f"sfx_{kind}"], "start": 0.0, "trim_in": 0.0, "trim_out": end, "volume": SFX, "fade_in": 0.0, "fade_out": fo}]
    ov = [img("logo", "logo", CUES["logoIn"], CUES["logoOut"], 0.062, 0.14, x=0.097),  # wordmark top left on the principle scenes
          img("wm", "wm_chip", 3.8, CUES["logoOut"], 0.935, 0.03, x=0.962, tr=3, op=0.9)]        # colour P on its white chip, bottom right (the bare colour P vanishes on navy)
    return {"version": 2, "video": video, "text": [], "audio": aud, "overlay": ov, "captions": {"enabled": False}}


if __name__ == "__main__":
    c = sys.argv[1]
    with httpx.Client(timeout=900) as h:
        if c.startswith("up-"):
            p = Path(sys.argv[2]); key = sys.argv[3]; url, mime, box = {"up-audio": ("assets/audio", "audio/wav" if p.suffix == ".wav" else "audio/mpeg", "audio"), "up-img": ("assets", "image/png", "assets"), "up-pic": ("clips/upload", "video/mp4", "clips_up")}[c]
            d = h.post(f"{BASE}/{url}", files={"file": (p.name, p.read_bytes(), mime)}).json()["data"]; s.setdefault(box, {})[key] = d["id"]
            if d.get("duration_seconds"): s.setdefault("dur", {})[key] = float(d["duration_seconds"])
            save_state(); print(key, d["id"], d.get("duration_seconds"))
        elif c == "save":
            r = h.put(f"{BASE}/timeline", json={"timeline": build(sys.argv[2])}); print(r.status_code, r.json()["data"].get("duration_seconds") if r.status_code == 200 else r.text[:500])
