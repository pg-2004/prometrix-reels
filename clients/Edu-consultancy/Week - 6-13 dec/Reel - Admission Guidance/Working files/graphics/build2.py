import httpx, json
from layout import OV, CARD_AT
BASE = "http://localhost:3001/api/reel-lab/projects/cd04fe7c-81eb-4b8f-8dd5-c21f502e7409"
TAKE = "67fdde30-11ee-42b2-9e04-a3ba2e4c7b3c"; TAKE_LEN = 29.03
c = httpx.Client(timeout=120)
saved = json.load(open("asset_ids.json")); ids = saved["assets"]
def up_img(name):
    with open(f"gfx/{name}.png", "rb") as f:
        r = c.post(f"{BASE}/assets", files={"file": (f"{name}.png", f, "image/png")}); r.raise_for_status()
    return r.json()["data"]["id"]
def up_audio(name):
    with open(f"gfx/{name}.wav", "rb") as f:
        r = c.post(f"{BASE}/assets/audio", files={"file": (f"{name}.wav", f, "audio/wav")}); r.raise_for_status()
    return r.json()["data"]["id"]
for name in list(OV) + ["end_card"]:
    if name not in ids: ids[name] = up_img(name); print("up", name)
for s in ("whoosh", "chime"):
    if s not in saved: saved[s] = up_audio(s); print("up", s)
saved["assets"] = ids; json.dump(saved, open("asset_ids.json", "w"), indent=1)

# rows: logo on 0; everything else packed greedily onto rows 1.. without time overlap
rows, overlay = [], []
for n, (s, e, x, y, w) in sorted(OV.items(), key=lambda kv: kv[1][0]):
    if n == "logo_box": track = 0
    else:
        for i, last_end in enumerate(rows):
            if last_end <= s: rows[i] = e; track = i + 1; break
        else: rows.append(e); track = len(rows)
    overlay.append({"id": f"o_{n}", "track": track, "asset_id": ids[n], "full": False, "start": s, "end": e,
                    "x": round(x, 4), "y": y, "w": round(w, 4), "opacity": 1.0})
text = [{"id": "t_sub1", "track": len(rows) + 1, "text": "Choosing a college this year? Stop.", "start": 0.40, "end": 2.75,
         "x": 0.5, "y": 0.64, "w": 0.92, "em": 0.048, "align": "bottom", "font": "poppins", "italic": False,
         "text_align": "center", "color": "#FFFFFF", "stroke": 0.0025, "stroke_color": "#000000", "shadow": False, "background": False}]
def a(id_, asset, start, length, vol): return {"id": id_, "asset_id": asset, "start": round(start, 3), "trim_in": 0.0, "trim_out": length, "volume": vol, "fade_in": 0.0, "fade_out": 0.0}
pops = [n for n in OV if n not in ("logo_box", "headline", "dont_worry", "ugpg")]
audio = [a(f"a_pop_{n}", saved["pop"], OV[n][0], 0.4, 0.35) for n in pops]
audio.append(a("a_whoosh", saved["whoosh"], OV["dont_worry"][0] - 0.25, 0.6, 0.55))
audio.append(a("a_chime", saved["chime"], CARD_AT + 0.1, 1.2, 0.5))
tl = {"version": 2,
      "video": [{"id": "v_take", "clip_id": TAKE, "trim_in": 0.0, "trim_out": TAKE_LEN, "volume": 1.0, "muted": False,
                 "transition": {"type": "cut", "duration": 0.1}},
                {"id": "v_endcard", "asset_id": ids["end_card"], "trim_in": 0, "trim_out": 3.0,
                 "transition": {"type": "crossfade", "duration": 0.5}}],
      "text": text, "audio": audio, "overlay": overlay,
      "captions": {"enabled": False, "asset_id": None, "style": "clean", "font": "poppins"}}
r = c.put(f"{BASE}/timeline", json={"timeline": tl}); r.raise_for_status()
d = r.json()["data"]; t = d["timeline"]
print("duration", d["duration_seconds"], "video", len(t["video"]), "overlays", len(t["overlay"]), "texts", len(t["text"]), "audio", len(t["audio"]), "rows", len(rows))
