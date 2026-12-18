"""CAST timeline for the RightStep "aur kya?" reel (project in state.json, made by new.py).
Picture from pic.py (uploaded clip, with the pen taps), RightStep logo overlay top right, voice items, the numpy bed,
subtitles as CAST text items (white serif, bottom band over the bare desk).
  python tl.py upload-pic <pic.mp4> <key>
  python tl.py upload-audio <file> <key>
  python tl.py save <sampleA|sampleB>
  (export: CAST_BACKEND=... python cast_export.py <project_id> out/<name>.mp4)"""
import json, subprocess, sys
from pathlib import Path
import httpx
HERE = Path(__file__).parent; ST = HERE / "state.json"; API = "http://localhost:3001/api/reel-lab/projects"
s = json.loads(ST.read_text())
def save_state(): ST.write_text(json.dumps(s, indent=2))
def base(): return f"{API}/{s['project_id']}"
BED_VOL = 0.18
LOGO = {"x": 0.875, "y": 0.088, "w": 0.2}


def dur(p):
    out = subprocess.run(["ffmpeg", "-i", str(p)], capture_output=True, text=True).stderr
    h, m, sec = out.split("Duration: ")[1].split(",")[0].split(":"); return round(int(h) * 3600 + int(m) * 60 + float(sec), 3)


def text(i, txt, a, b, y=0.885, em=0.07, **kw):
    d = {"id": f"t_{i}", "text": txt, "start": round(a, 3), "end": round(b, 3), "x": 0.5, "y": y, "w": 0.9, "em": em, "font": "times",
         "align": "center", "text_align": "center", "color": "#FFFFFF", "italic": False, "shadow": True, "stroke": 0.0,
         "stroke_color": "#0A0F1A", "background": False, "bg_color": "#000000", "bg_opacity": 0.0, "track": 1}
    d.update(kw); return d


def voice(k, t0, fade_out=0.0):
    return {"id": f"a_{k}", "asset_id": s["audio"][k], "start": round(t0, 3), "trim_in": 0.0, "trim_out": s["audio_dur"][k],
            "volume": 1.0, "fade_in": 0.0, "fade_out": fade_out}


def hook_subs(on, off, y=0.885):
    """the hook builds word by word as it is said, then "…aur kya?" replaces it. on = speech onsets of the 4 words.
    y: the presenter's punch-in puts her clasped hands at y≈0.85-0.91, so her hook subtitles sit lower (0.945)."""
    steps = ["Doctor…", "Doctor… Engineer…", "Doctor… Engineer… CA…"]
    return [(txt, on[i], on[i + 1], 0.07, y) for i, txt in enumerate(steps)] + [("…aur kya?", on[3], off, 0.095, y)]


# opening sample, two voices. (voice key, start s). Speech onsets measured with silencedetect.
SAMPLES = {
    "sampleA": {"pic": "sample", "end": 8.4,
                "voices": [("w1_2", 0.30), ("w2_1", 1.15), ("w3_2", 1.85), ("w4_1", 2.55), ("n2_2", 4.20)],
                "subs": hook_subs([0.30, 1.15, 2.05, 3.0], 4.15) + [("Zyaadatar students ki list,\nyahin ruk jaati hai.", 4.25, 7.6, 0.068)]},
    "sampleB": {"pic": "sample", "end": 8.4,
                "voices": [("jee_n1_1", 0.30), ("jee_n2_2", 5.00)],
                "subs": hook_subs([0.30, 1.67, 2.92, 4.16], 4.95) + [("Zyaadatar students ki list,\nyahin ruk jaati hai.", 5.05, 8.0, 0.068)]},
    # v2, presenter (PLAN v2): her own Omni voice is in the picture clip. Onsets from silencedetect on pA.
    "psample": {"pic": "psample", "end": 8.0, "bed": "bed_psample", "voices": [],
                "subs": hook_subs([0.53, 1.33, 2.34, 3.08], 4.2, y=0.945) +
                        [("Zyaadatar students ki list,\nbas yahin khatam ho jaati hai.", 4.45, 7.6, 0.066)]},
}

# FULL v1 (presenter). Picture = pic2.py "full": shots start 0 / 3.9 / 7.7333 / 15.3, card 21.8667 -> 24.8667 (746 frames).
# Speech times are each clip's silencedetect onsets + the shot offset (pB: 7.3833, pC: 14.88).
OB, OC, CARD = 7.7333 - 0.35, 15.3 - 0.42, 21.8667


def number(n, label, a, b):
    """a number beat: the figure big in bold serif, its label under it (bottom band)."""
    return [(n, a, b, 0.15, 0.80, "times_bold"), (label, a, b, 0.07, 0.885)]


SAMPLES["full"] = {
    "pic": "full", "end": 24.8667, "bed": "bed_full", "voices": [], "logo_end": CARD,
    "subs": hook_subs([0.53, 1.33, 2.34, 3.08], 3.9, y=0.945) +
            [("Zyaadatar students ki list,\nbas yahin khatam ho jaati hai.", 4.45, 7.70, 0.066),
             ("Jabki asal mein…", OB + 0.53, OB + 1.80, 0.075)] +
            number("20", "Career Clusters", OB + 1.85, OB + 3.62) +
            number("160+", "Career Paths", OB + 3.62, OB + 5.71) +
            number("3000+", "Occupations", OB + 5.71, 15.3) +
            [("Inmein se aapke liye\nkaunsa sahi hai?", OC + 0.62, OC + 3.3, 0.072),
             ("Right Step ke saath, aaj hi\ncareer assessment start kijiye.", OC + 3.45, CARD, 0.066)],
}


def build_sample(name):
    c = SAMPLES[name]; end = c["end"]; bed = c.get("bed", "bed_sample")
    return {"version": 2,
            "video": [{"id": "v_pic", "clip_id": s["clips_up"][c["pic"]], "trim_in": 0.0, "trim_out": round(end + 0.001, 3),
                       "volume": 1.0, "muted": False, "transition": {"type": "cut", "duration": 0}}],
            "text": [text(i, sub[0], sub[1], sub[2], em=sub[3], y=(sub[4] if len(sub) > 4 else 0.885),
                          font=(sub[5] if len(sub) > 5 else "times")) for i, sub in enumerate(c["subs"])],
            "audio": [voice(k, t0) for k, t0 in c["voices"]] +
                     [{"id": "a_bed", "asset_id": s["audio"][bed], "start": 0.0, "trim_in": 0.0, "trim_out": end,
                       "volume": BED_VOL, "fade_in": 0.3, "fade_out": 0.8}],
            "overlay": [{"id": "o_logo", "asset_id": s["assets"]["logo"], "start": 0.0, "end": c.get("logo_end", end), "full": False,
                         "x": LOGO["x"], "y": LOGO["y"], "w": LOGO["w"], "opacity": 1.0, "track": 0}],
            "captions": {"enabled": False}}


if __name__ == "__main__":
    c = sys.argv[1]
    with httpx.Client(timeout=900) as h:
        if c == "upload-pic":
            pic, key = Path(sys.argv[2]), sys.argv[3]
            d = h.post(f"{base()}/clips/upload", files={"file": (pic.name, pic.read_bytes(), "video/mp4")}).json()["data"]
            s.setdefault("clips_up", {})[key] = d["id"]; save_state(); print("clip", key, d["id"], d.get("duration_seconds"))
        elif c == "upload-audio":
            f, key = Path(sys.argv[2]), sys.argv[3]
            mime = "audio/wav" if f.suffix == ".wav" else "audio/mpeg"
            a = h.post(f"{base()}/assets/audio", files={"file": (f.name, f.read_bytes(), mime)}).json()["data"]
            s.setdefault("audio", {})[key] = a["id"]; s.setdefault("audio_dur", {})[key] = dur(f); save_state(); print(key, a["id"], s["audio_dur"][key])
        elif c == "save":
            r = h.put(f"{base()}/timeline", json={"timeline": build_sample(sys.argv[2])})
            print(r.status_code, r.json()["data"].get("duration_seconds") if r.status_code == 200 else r.text[:400])
