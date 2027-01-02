"""Reel Lab helpers for the VIDYA "Owner ya clerk?" reel (project in state.json). Run ONE at a time (state.json).
  python studio.py asset <file> <key> [handle]                -> uploads an image (handle = @name for prompts), id under assets[key]
  python studio.py gen <key> <prompt-file> [ref-key]          -> gpt-image still (optionally from a reference), saved <key>.png
  python studio.py clip <key> <prompt-file> <secs> <first-key> [last-key]   -> Omni Frames clip (@handles in the prompt become face refs)
  python studio.py extend <key> <parent-key> <prompt-file>    -> Omni native extension of a clip
  python studio.py fetch <key>"""
import json, sys, time
from pathlib import Path
import httpx
HERE = Path(__file__).parent; ST = HERE / "state.json"; OUT = HERE / "out"; OUT.mkdir(exist_ok=True)
s = json.loads(ST.read_text()); BASE = f"http://localhost:3001/api/reel-lab/projects/{s['project_id']}"
def save(): ST.write_text(json.dumps(s, indent=2))


def asset(f, key, handle=None):
    p = Path(f); mime = "image/png" if p.suffix == ".png" else "image/jpeg"
    d = httpx.post(f"{BASE}/assets", files={"file": (p.name, p.read_bytes(), mime)}, timeout=120).json()["data"]
    if handle:
        r = httpx.patch(f"{BASE}/assets/{d['id']}", json={"handle": handle}, timeout=60); print("handle", r.status_code, r.text[:200])
    s.setdefault("assets", {})[key] = d["id"]; save(); print(key, d["id"], d.get("width"), d.get("height"))


def gen(key, prompt_file, ref=None):
    body = {"prompt": Path(prompt_file).read_text(encoding="utf-8").strip()}
    if ref: body["reference_asset_id"] = s["assets"][ref]
    r = httpx.post(f"{BASE}/assets/generate", json=body, timeout=400)
    if r.status_code >= 400: print(r.status_code, r.text[:500]); sys.exit(1)
    d = r.json()["data"]; s.setdefault("assets", {})[key] = d["id"]; save()
    (HERE / f"{key}.png").write_bytes(httpx.get(d["url"], timeout=120).content); print(key, d["id"], d.get("width"), d.get("height"))


def fetch(key):
    cid = s["clips"][key]
    for _ in range(240):
        c = next(c for c in httpx.get(f"{BASE}/studio", timeout=60).json()["data"]["clips"] if c["id"] == cid)
        if c["status"] in ("ready", "failed"): break
        time.sleep(10)
    print(key, c["status"], c.get("duration_seconds"), c.get("error"))
    if c["status"] == "ready":
        (OUT / f"{key}.mp4").write_bytes(httpx.get(c["video_url"], timeout=300).content); print("saved", OUT / f"{key}.mp4")


def post(url, key, body):
    r = httpx.post(url, json=body, timeout=120)
    if r.status_code >= 400: print(r.status_code, r.text[:500]); sys.exit(1)
    d = r.json()["data"]; s.setdefault("clips", {})[key] = d["id"]; save(); print("queued", key, d["id"]); fetch(key)


def clip(key, prompt_file, secs, first, last=None):
    body = {"mode": "frames", "prompt": Path(prompt_file).read_text(encoding="utf-8").strip(), "duration_seconds": int(secs),
            "first_frame_asset_id": s["assets"][first]}
    if last: body["last_frame_asset_id"] = s["assets"][last]
    post(f"{BASE}/clips", key, body)


def extend(key, parent, prompt_file):
    post(f"{BASE}/clips/{s['clips'][parent]}/extend", key, {"prompt": Path(prompt_file).read_text(encoding="utf-8").strip()})


if __name__ == "__main__":
    c, a = sys.argv[1], sys.argv[2:]
    {"asset": asset, "gen": gen, "clip": clip, "extend": extend, "fetch": fetch}[c](*a)
