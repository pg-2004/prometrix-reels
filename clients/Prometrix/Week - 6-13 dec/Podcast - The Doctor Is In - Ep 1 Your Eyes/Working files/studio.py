"""Reel Lab helpers for The Doctor Is In, Ep 1 (project in state.json). Run ONE at a time (state.json).
  python studio.py asset <file> <key>                         -> uploads an image, id under assets[key]
  python studio.py gen <key> <prompt-file> [ref-key]          -> gpt-image still (optionally from a reference), saved <key>.png
  python studio.py clip <key> <prompt-file> <secs> <first-key> [last-key|-] [ref,ref] -> Omni Frames clip
  python studio.py ingr <key> <prompt-file> <secs> <ref-key,ref-key>             -> Omni Ingredients clip
  python studio.py extend <key> <from-key> <prompt-file>                      -> carries a clip on (up to 10 s, same face, voice, room)
  python studio.py fetch <key>"""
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


def gen(key, prompt_file, ref=None):
    body = {"prompt": Path(prompt_file).read_text(encoding="utf-8").strip()}
    if ref: body["reference_asset_id"] = s["assets"][ref]
    r = httpx.post(f"{BASE}/assets/generate", json=body, timeout=400)
    if r.status_code >= 400: print(r.status_code, r.text[:500]); sys.exit(1)
    d = r.json()["data"]; s.setdefault("assets", {})[key] = d["id"]; save()
    (HERE / f"{key}.png").write_bytes(httpx.get(d["url"], timeout=120).content); print(key, d["id"], d.get("width"), d.get("height"))


def fetch(key):
    cid = s["clips"][key]
    for _ in range(200):
        c = next(c for c in httpx.get(f"{BASE}/studio", timeout=60).json()["data"]["clips"] if c["id"] == cid)
        if c["status"] in ("ready", "failed"): break
        time.sleep(10)
    print(key, c["status"], c.get("duration_seconds"), c.get("error"))
    if c["status"] == "ready":
        (OUT / f"{key}.mp4").write_bytes(httpx.get(c["video_url"], timeout=300).content); print("saved", OUT / f"{key}.mp4")


def post_clip(key, body):
    r = httpx.post(f"{BASE}/clips", json=body, timeout=120)
    if r.status_code >= 400: print(r.status_code, r.text[:500]); sys.exit(1)
    d = r.json()["data"]; s.setdefault("clips", {})[key] = d["id"]; save(); print("queued", key, d["id"]); fetch(key)


def clip(key, prompt_file, secs, first, last=None, refs=None):
    body = {"mode": "frames", "prompt": Path(prompt_file).read_text(encoding="utf-8").strip(), "duration_seconds": int(secs),
            "first_frame_asset_id": s["assets"][first]}
    if last and last != "-": body["last_frame_asset_id"] = s["assets"][last]
    if refs: body["reference_asset_ids"] = [s["assets"][k] for k in refs.split(",")]
    post_clip(key, body)


def ingr(key, prompt_file, secs, refs):
    post_clip(key, {"mode": "ingredients", "prompt": Path(prompt_file).read_text(encoding="utf-8").strip(), "duration_seconds": int(secs),
                    "reference_asset_ids": [s["assets"][k] for k in refs.split(",")]})


def extend(key, src, prompt_file):
    r = httpx.post(f"{BASE}/clips/{s['clips'][src]}/extend", json={"prompt": Path(prompt_file).read_text(encoding="utf-8").strip()}, timeout=120)
    if r.status_code >= 400: print(r.status_code, r.text[:500]); sys.exit(1)
    d = r.json()["data"]; s["clips"][key] = d["id"]; save(); print("queued", key, d["id"]); fetch(key)


if __name__ == "__main__":
    c = sys.argv[1]
    if c == "asset": asset(*sys.argv[2:4])
    elif c == "gen": gen(*sys.argv[2:])
    elif c == "clip": clip(*sys.argv[2:])
    elif c == "ingr": ingr(*sys.argv[2:])
    elif c == "extend": extend(*sys.argv[2:])
    elif c == "fetch": fetch(sys.argv[2])
    elif c == "name":                                   # python studio.py name <asset-key> -> its @name in prompts is the key itself
        for k in sys.argv[2:]: print(k, httpx.patch(f"{BASE}/assets/{s['assets'][k]}", json={"handle": k}, timeout=60).status_code)
