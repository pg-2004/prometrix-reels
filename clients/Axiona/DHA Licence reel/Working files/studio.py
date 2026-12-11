"""Reel Lab helpers for the Three Doors reel (project in state.json).
  python studio.py asset <file> <key>                        -> uploads an image, stores its id under key in state.json
  python studio.py clip <key> <prompt-file> <seconds> <first-key> [last-key]  -> Omni Frames clip, waits, downloads out/<key>.mp4
  python studio.py fetch <key>                               -> re-downloads a finished clip"""
import json, sys, time
from pathlib import Path
import httpx
HERE = Path(__file__).parent; ST = HERE / "state.json"; OUT = HERE / "out"; OUT.mkdir(exist_ok=True)
s = json.loads(ST.read_text()); BASE = f"http://localhost:3001/api/reel-lab/projects/{s['project_id']}"
def save(): ST.write_text(json.dumps(s, indent=2))


def asset(f, key):
    p = Path(f); mime = "image/png" if p.suffix == ".png" else "image/jpeg"
    d = httpx.post(f"{BASE}/assets", files={"file": (p.name, p.read_bytes(), mime)}, timeout=120).json()["data"]
    s.setdefault("assets", {})[key] = d["id"]; save(); print(key, d["id"], d.get("handle"))


def fetch(key):
    cid = s["clips"][key]
    for _ in range(200):
        c = next(c for c in httpx.get(f"{BASE}/studio", timeout=60).json()["data"]["clips"] if c["id"] == cid)
        if c["status"] in ("ready", "failed"): break
        time.sleep(10)
    print(key, c["status"], c.get("duration_seconds"), c.get("error"))
    if c["status"] == "ready":
        (OUT / f"{key}.mp4").write_bytes(httpx.get(c["video_url"], timeout=300).content); print("saved", OUT / f"{key}.mp4")


def clip(key, prompt_file, secs, first, last=None):
    body = {"mode": "frames", "prompt": Path(prompt_file).read_text(encoding="utf-8").strip(), "duration_seconds": int(secs),
            "first_frame_asset_id": s["assets"][first]}
    if last: body["last_frame_asset_id"] = s["assets"][last]
    r = httpx.post(f"{BASE}/clips", json=body, timeout=120)
    if r.status_code >= 400: print(r.status_code, r.text[:500]); sys.exit(1)
    d = r.json()["data"]; s.setdefault("clips", {})[key] = d["id"]; save(); print("queued", key, d["id"]); fetch(key)


if __name__ == "__main__":
    c = sys.argv[1]
    if c == "asset": asset(*sys.argv[2:4])
    elif c == "clip": clip(*sys.argv[2:])
    elif c == "fetch": fetch(sys.argv[2])
