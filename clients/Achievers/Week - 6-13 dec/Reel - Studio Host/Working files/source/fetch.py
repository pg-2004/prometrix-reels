"""Download the full streams found by grab.py (bytestart/byteend removed) and join them.  fetch.py <outdir> <ffmpeg> <id>..."""
import sys, json, re, subprocess
from pathlib import Path
from urllib.parse import urlsplit, parse_qsl, urlencode, urlunsplit
import httpx
out = Path(sys.argv[1]); FF = sys.argv[2]
for rid in sys.argv[3:]:
    d = json.loads((out / f"{rid}.json").read_text(encoding="utf-8")); seen = {}
    for u, _ in d["urls"]:
        s = urlsplit(u); q = [(k, v) for k, v in parse_qsl(s.query) if k not in ("bytestart", "byteend")]
        seen.setdefault(s.path, urlunsplit((s.scheme, s.netloc, s.path, urlencode(q), "")))
    files = []
    for i, u in enumerate(seen.values()):
        r = httpx.get(u, timeout=120, headers={"User-Agent": "Mozilla/5.0", "Referer": "https://www.instagram.com/"}); r.raise_for_status()
        p = out / f"{rid}_s{i}.mp4"; p.write_bytes(r.content); files.append(p)
        info = subprocess.run([FF, "-hide_banner", "-i", str(p)], capture_output=True, text=True).stderr
        kinds = re.findall(r"Stream #\S+: (Video|Audio)[^\n]*", info); dur = re.search(r"Duration: (\S+),", info)
        print(rid, p.name, len(r.content), [k for k in kinds], dur.group(1) if dur else "?")
    vids = [f for f in files if "Video" in subprocess.run([FF, "-hide_banner", "-i", str(f)], capture_output=True, text=True).stderr]
    auds = [f for f in files if "Audio:" in subprocess.run([FF, "-hide_banner", "-i", str(f)], capture_output=True, text=True).stderr and f not in vids]
    if vids:
        v = max(vids, key=lambda f: f.stat().st_size); args = [FF, "-v", "error", "-y", "-i", str(v)]
        if auds: args += ["-i", str(auds[0]), "-map", "0:v", "-map", "1:a"]
        subprocess.run(args + ["-c", "copy", str(out / f"{rid}.mp4")], check=True); print("joined", rid)
