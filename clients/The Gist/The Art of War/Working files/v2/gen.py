"""Generate painted plates through CAST Reel Lab (project in ../state.json).  python gen.py key [key...] [--ref key]"""
import json, sys
from pathlib import Path
import httpx
HERE = Path(__file__).parent; ST = HERE.parent / "state.json"; s = json.loads(ST.read_text())
BASE = f"http://localhost:3001/api/reel-lab/projects/{s['project_id']}"
a = sys.argv[1:]; ref = None
if "--ref" in a: i = a.index("--ref"); ref = a[i + 1]; a = a[:i] + a[i + 2:]
for key in a:
    body = {"prompt": (HERE / "prompts" / f"{key}.txt").read_text(encoding="utf-8").strip()}
    if ref: body["reference_asset_id"] = s["assets"][ref]
    r = httpx.post(f"{BASE}/assets/generate", json=body, timeout=400)
    if r.status_code >= 400: print(key, r.status_code, r.text[:400]); continue
    d = r.json()["data"]; s.setdefault("assets", {})[key] = d["id"]; ST.write_text(json.dumps(s, indent=2))
    (HERE / "plates" / f"{key}.png").write_bytes(httpx.get(d["url"], timeout=120).content); print(key, d["id"], d.get("width"), d.get("height"), flush=True)
