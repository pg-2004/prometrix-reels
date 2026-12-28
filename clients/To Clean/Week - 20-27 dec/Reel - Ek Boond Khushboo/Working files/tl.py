"""Builds ToClean reel 3's timeline (essential oil) in CAST and exports it. Run ONE at a time (state.json).
  python tl.py up-audio <file> <key> | up-img <png> <key> | up-pic <mp4> <key> | save sample | render <name> [--wait]"""
import json, os, sys, time
from pathlib import Path
import httpx
HERE = Path(__file__).parent; ST = HERE / "state.json"; OUT = HERE / "out"; s = json.loads(ST.read_text()); BASE = f"http://localhost:3001/api/reel-lab/projects/{s['project_id']}"
def save_state(): ST.write_text(json.dumps(s, indent=2))
YELLOW = "#FFD400"; SAMPLE_END = 11.3; FULL_END = 21.3
# voice: (audio key, where it starts on the reel, trim in, trim out). Whole takes, pauses untouched. Picks are word-perfect in Sarvam.
VO = [("kanika_v1_3", 0.00, 0.05, 2.88), ("kanika_v2_2", 3.10, 0.0, 1.76), ("kanika_v3_2", 4.90, 0.0, 2.78), ("kanika_v4_1", 7.70, 0.12, 1.92), ("kanika_v5_1", 9.60, 0.05, 1.35)]
REST = [("kanika_v6_2", 11.55, 0.0, 3.44), ("kanika_v7_2", 15.40, 0.0, 4.95)]      # v6 take 2, v7 take 2 (word-perfect; v7_2 has 1.8 s of silence after its last word)
BED = 0.55; NAT = 1.0
BEDKEY = {"sample": "bed_sample_v2", "full": "bed_full_v2"}                                    # v2: felt piano + liquid drops (v1 bed_sample: plucked groove)


def text(i, txt, a, b, y, em=0.062, **kw):
    d = {"id": f"t_{i}", "text": txt, "start": a, "end": b, "x": 0.5, "y": y, "w": 0.9, "em": em, "font": "times", "align": "center", "text_align": "center", "color": "#FFFFFF", "italic": False,
         "shadow": True, "stroke": 0.003, "stroke_color": "#0A0F1A", "background": False, "bg_color": "#000000", "bg_opacity": 0.0, "track": 1}
    d.update(kw); return d


def img(i, key, a, b, y, w, x=0.5, tr=2): return {"id": f"o_{i}", "asset_id": s["assets"][key], "start": a, "end": b, "full": False, "x": x, "y": y, "w": round(w, 4), "opacity": 1.0, "track": tr}


def build(kind):
    full = kind == "full"; end = FULL_END if full else SAMPLE_END
    video = [{"id": "v_pic", "clip_id": s["clips_up"][f"pic_{kind}"], "trim_in": 0.0, "trim_out": end, "volume": NAT, "muted": False, "transition": {"type": "cut", "duration": 0}}]
    aud = [{"id": f"a_vo{n}", "asset_id": s["audio"][k], "start": t, "trim_in": a, "trim_out": b, "volume": 1.0, "fade_in": 0.02, "fade_out": 0.04} for n, (k, t, a, b) in enumerate(VO + (REST if full else []))]
    aud.append({"id": "a_bed", "asset_id": s["audio"][BEDKEY.get(kind, f"bed_{kind}")], "start": 0.0, "trim_in": 0.0, "trim_out": end, "volume": BED, "fade_in": 0.0, "fade_out": 0.0})
    sub = dict(color=YELLOW, w=0.96, em=0.062)
    txt = [text("hook", "One thing in every To Clean bottle…", 0.10, 2.85, 0.905, **{**sub, "em": 0.056}),
           text("oil", "Natural essential oil", 3.15, 4.78, 0.905, 0.095),
           text("sprays", "In the kitchen, tile and tap sprays.", 5.00, 7.65, 0.905, **sub),
           text("floor", "In every floor-cleaner scent.", 7.75, 9.47, 0.905, **sub),
           text("hand", "And in the handwash too.", 9.66, 11.40 if full else end, 0.905, **sub)]
    ov = [img("logo", "logo_oval", 3.0, 15.25 if full else end, 0.066, 0.34, x=0.205)]
    if full:
        sans = dict(font="poppins", shadow=True, stroke=0.0)
        txt += [text("fresh", "So after cleaning, just fresh fragrance.", 11.61, 15.05, 0.905, **{**sub, "em": 0.058}),
                text("every", "Essential oil in every bottle.", 16.40, end, 0.80, 0.070, w=0.96),
                text("handle", "@its_to_clean", 18.50, end, 0.946, 0.036, **sans),
                text("ai", "Some scenes made with AI", 15.30, end, 0.975, 0.026, font="poppins", shadow=False, stroke=0.0, color="#DDDDDD")]
        ov += [img("logo_big", "logo_oval", 15.30, end, 0.12, 0.56), img("button", "button", 18.45, end, 0.893, 0.60)]
    if not os.environ.get("NO_WM"): ov.append(img("prometrix_wm", "prometrix_p", 0.0, end, 0.9635, 0.060, x=0.923, tr=3))          # the colour Prometrix P, bottom right, the whole reel
    return {"version": 2, "video": video, "text": txt, "audio": aud, "overlay": ov, "captions": {"enabled": False}}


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
        elif c == "render":
            t0 = time.time()
            if "--wait" not in sys.argv: print(h.post(f"{BASE}/render", json={"quality": "1080p"}).status_code)
            while True:
                time.sleep(5)
                try: d = h.get(f"{BASE}/render", timeout=60).json()["data"]
                except (httpx.HTTPError, ValueError): continue                                  # slow network: keep waiting, the export goes on in CAST
                if d.get("status") in ("done", "failed"):
                    print(int(time.time() - t0), d["status"], d.get("duration_seconds"), d.get("error"))
                    if d.get("final_video_url"): (OUT / f"{sys.argv[2]}.mp4").write_bytes(h.get(d["final_video_url"]).content)
                    break
