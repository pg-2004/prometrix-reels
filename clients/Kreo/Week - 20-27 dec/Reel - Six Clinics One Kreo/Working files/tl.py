"""Builds the Kreo "Six clinics, one Kreo" timeline in this reel's own Reel Lab project (state.json). Run ONE at a time.
  python tl.py up-audio <file> <key> | up-img <png> <key> | up-pic <mp4> <key> | save sample
Export: python cast_export.py <project_id> out/<name>.mp4  (CAST's Export fails on this machine's ffmpeg 9).
Owner's Kreo rules: real screens only, music bed at 0.35, no tap/ring/pop sfx; statements in big white serif at the bottom."""
import json, sys
from pathlib import Path
import httpx
HERE = Path(__file__).parent; ST = HERE / "state.json"; s = json.loads(ST.read_text()); BASE = f"http://localhost:3001/api/reel-lab/projects/{s['project_id']}"
def save_state(): ST.write_text(json.dumps(s, indent=2))
SAMPLE_END = 10.9; FULL_END = 50.4   # stage clip is 50.5 s: 3 spare frames (export frame rule)
PAD = 0.35
# voice: (audio key, start on reel, trim in, trim out). Whole takes, pauses untouched. Filled in once the takes are picked.
VO = [("nivaan_h1_2", 0.40, 0.0, 3.68), ("nivaan_h2_1", 4.35, 0.0, 2.08), ("nivaan_c1_1", 7.95, 0.0, 0.64)]
# full reel: each cut's word 0.6 s after its window wipes in; picks transcribed word-perfect (Sarvam). "Ears." alone was heard as "Years" -> e2.
REST = [("nivaan_d1_1", 12.60), ("nivaan_p1_1", 17.40), ("nivaan_e2_1", 22.20), ("nivaan_s1_1", 27.00), ("nivaan_m1_2", 31.80),
        ("nivaan_g1_1", 37.00), ("nivaan_x1_2", 45.30)]
# v2 (22 Dec): the one-word cuts felt empty, so each cut says what its screen does; cuts lengthened to fit (stage T/CUTS), reel 57.5 s.
V2_END = 57.5   # stage_full_v2 is 57.6 s
V2_VO = [("nivaan_h1_2", 0.40, 0.0, 3.68), ("nivaan_h2_1", 4.35, 0.0, 2.08)]
V2_REST = [("nivaan_c3_1", 7.95), ("nivaan_d3_1", 14.65), ("nivaan_p3_1", 20.65), ("nivaan_e3_1", 25.65), ("nivaan_s3_1", 31.65), ("nivaan_m3_1", 37.95),
           ("nivaan_g1_1", 44.00), ("nivaan_x1_2", 52.30)]
V2_WORDS = (("teeth", "Teeth.", 7.95, 14.05), ("skin", "Skin.", 14.65, 20.05), ("move", "Movement.", 20.65, 24.85), ("ears", "Ears.", 25.65, 31.05),
            ("eyes", "Eyes.", 31.65, 37.35), ("else", "Everything else.", 37.95, 43.35))


def text(i, txt, a, b, y, em, **kw):
    d = {"id": f"t_{i}", "text": txt, "start": a, "end": b, "x": 0.5, "y": y, "w": 0.9, "em": em, "font": "times", "align": "center", "text_align": "center", "color": "#FFFFFF", "italic": False,
         "shadow": True, "stroke": 0.003, "stroke_color": "#0A0F1A", "background": False, "bg_color": "#000000", "bg_opacity": 0.0, "track": 1}
    d.update(kw); return d


def build_v2():
    video = [{"id": "v_stage", "clip_id": s["clips_up"]["stage_full_v2"], "trim_in": 0.0, "trim_out": V2_END, "volume": 0.0, "muted": True, "transition": {"type": "cut", "duration": 0}}]
    aud = [{"id": f"a_vo{n}", "asset_id": s["audio"][k], "start": t, "trim_in": a, "trim_out": b, "volume": 1.0, "fade_in": 0.02, "fade_out": 0.05}
           for n, (k, t, a, b) in enumerate(V2_VO + [(k, t, 0.0, s["dur"][k]) for k, t in V2_REST])]
    aud += [{"id": "a_pad", "asset_id": s["audio"]["pad_full_v2"], "start": 0.0, "trim_in": 0.0, "trim_out": V2_END, "volume": PAD, "fade_in": 0.0, "fade_out": 0.3}]
    txt = [text("hook", "Same clinic software?", 0.45, 3.95, 0.90, 0.085), text("turn", "Six clinics. One Kreo.", 4.6, 7.35, 0.90, 0.085)]
    txt += [text(k, w, a, b, 0.90, 0.095) for k, w, a, b in V2_WORDS]
    txt += [text("end1", "Whatever you treat,", 52.30, V2_END, 0.52, 0.095), text("end2", "Kreo runs the desk.", 53.50, V2_END, 0.585, 0.095)]
    return {"version": 2, "video": video, "text": txt, "audio": aud, "overlay": [], "captions": {"enabled": False}}


def build(kind):
    if kind == "v2": return build_v2()
    full = kind == "full"; end = FULL_END if full else SAMPLE_END
    video = [{"id": "v_stage", "clip_id": s["clips_up"][f"stage_{kind}"], "trim_in": 0.0, "trim_out": end, "volume": 0.0, "muted": True, "transition": {"type": "cut", "duration": 0}}]
    aud = [{"id": f"a_vo{n}", "asset_id": s["audio"][k], "start": t, "trim_in": a, "trim_out": b, "volume": 1.0, "fade_in": 0.02, "fade_out": 0.05} for n, (k, t, a, b) in enumerate(VO + ([(k, t, 0.0, s["dur"][k]) for k, t in REST] if full else []))]
    aud += [{"id": "a_pad", "asset_id": s["audio"][f"pad_{kind}"], "start": 0.0, "trim_in": 0.0, "trim_out": end, "volume": PAD, "fade_in": 0.0, "fade_out": 0.3}]
    txt = [text("hook", "Same clinic software?", 0.45, 3.95, 0.90, 0.085),
           text("turn", "Six clinics. One Kreo.", 4.6, 7.35, 0.90, 0.085),
           text("teeth", "Teeth.", 7.95, 11.95 if full else end, 0.90, 0.095)]
    if full:
        txt += [text(k, w, a, b, 0.90, 0.095) for k, w, a, b in (("skin", "Skin.", 12.60, 16.75), ("move", "Movement.", 17.40, 21.55), ("ears", "Ears.", 22.20, 26.35),
                ("eyes", "Eyes.", 27.00, 31.15), ("else", "Everything else.", 31.80, 36.35))]
        txt += [text("end1", "Whatever you treat,", 45.30, end, 0.52, 0.095), text("end2", "Kreo runs the desk.", 46.50, end, 0.585, 0.095)]
    return {"version": 2, "video": video, "text": txt, "audio": aud, "overlay": [], "captions": {"enabled": False}}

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
