"""Adds the Prometrix colour "P" watermark (the one on the Kreo explainers) to a Reel Lab project's CURRENT timeline as an editor overlay (whole reel, top row),
keeping everything else exactly as it is (so edits made in the CAST editor survive), then optionally exports.
Delete the overlay in the editor and re-export to remove it.
  python add_watermark.py <project_id> [--replace <overlay_id,...>] [--render <out.mp4>]   (--replace drops an older watermark overlay, e.g. o_watermark)
Placement = the Kreo explainers' corner: 16:9 x 0.957, y 0.935, w 0.034, opacity 0.8 (65 px wide, 83 px from the right,
70 px from the bottom on 1920x1080); 9:16 uses the same pixel size and margins: x 0.923, y 0.9635, w 0.060."""
import sys, time
from pathlib import Path
import httpx
WM = Path(__file__).resolve().parents[1] / "brand" / "prometrix_P_color.png"   # repo copy of the colour P
PLACES = {"16:9": dict(x=0.957, y=0.935, w=0.034, opacity=0.8), "9:16": dict(x=0.923, y=0.9635, w=0.060, opacity=0.8)}

pid = sys.argv[1]; out = sys.argv[sys.argv.index("--render") + 1] if "--render" in sys.argv else None
DROP = {"o_prometrix_wm"} | (set(sys.argv[sys.argv.index("--replace") + 1].split(",")) if "--replace" in sys.argv else set())
BASE = f"http://localhost:3001/api/reel-lab/projects/{pid}"
with httpx.Client(timeout=300) as h:
    proj = h.get(BASE).json()["data"]; tl = proj.get("timeline") or {}; PLACE = PLACES[proj["aspect_ratio"]]
    total = proj.get("timeline_duration") or tl.get("duration_seconds")
    ov = [o for o in tl.get("overlay", []) if o.get("id") not in DROP]
    tracks = [o.get("track", 0) for o in ov] + [t.get("track", 0) for t in tl.get("text", [])]
    asset = h.post(f"{BASE}/assets", files={"file": (WM.name, WM.read_bytes(), "image/png")}).json()["data"]
    ov.append({"id": "o_prometrix_wm", "asset_id": asset["id"], "full": True, "start": 0.0, "end": 0.0,
               "track": (max(tracks) + 1) if tracks else 0, **PLACE})
    tl["overlay"] = ov
    r = h.put(f"{BASE}/timeline", json={"timeline": tl})
    print(proj["title"], "->", r.status_code, r.json()["data"].get("duration_seconds") if r.status_code == 200 else r.text[:300])
    if out and r.status_code == 200:
        print("render", h.post(f"{BASE}/render", json={"quality": "1080p"}).status_code); t0 = time.time()
        while True:
            time.sleep(6)
            try: d = h.get(f"{BASE}/render").json()["data"]
            except httpx.HTTPError: continue
            if d.get("status") in ("done", "failed"):
                print(int(time.time() - t0), d.get("status"), d.get("duration_seconds"), d.get("error"))
                if d.get("final_video_url"): Path(out).write_bytes(httpx.get(d["final_video_url"], timeout=300).content); print("saved", out)
                break
