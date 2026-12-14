"""Waits for an export that is already running and saves it (tl.py render gives up after 9 minutes).  python fetch_render.py <name>"""
import json, sys, time
from pathlib import Path
import httpx
s = json.loads(Path("state.json").read_text()); B = f"http://localhost:3001/api/reel-lab/projects/{s['project_id']}/render"; t0 = time.time(); last = ""
while time.time() - t0 < 2400:
    try: d = httpx.get(B, timeout=60).json()["data"]
    except Exception as e: print("retry", type(e).__name__, flush=True); time.sleep(10); continue
    k = {x: v for x, v in d.items() if x not in ("final_video_url",)}
    if str(k) != last: print(round(time.time() - t0), str(k)[:400], flush=True); last = str(k)
    if d.get("status") in ("done", "failed"):
        if d.get("final_video_url") and d["status"] == "done": Path(f"out/{sys.argv[1]}.mp4").write_bytes(httpx.get(d["final_video_url"], timeout=900).content); print("saved", flush=True)
        break
    time.sleep(8)
