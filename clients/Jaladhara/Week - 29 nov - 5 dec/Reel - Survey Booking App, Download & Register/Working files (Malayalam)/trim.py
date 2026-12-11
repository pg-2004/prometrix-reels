"""Shorten a dead silence inside a take (cut only inside near-digital silence, so there is no audible join), upload the result
as a new take of the same line with its alignment shifted.  python trim.py <line> <take n> <keep seconds of silence>"""
import json, subprocess, sys, wave
from pathlib import Path
import httpx, numpy as np
HERE = Path(__file__).parent; VO = HERE / "vo.json"; SR = 44100
key, n, keep = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
vo = json.loads(VO.read_text(encoding="utf-8")); t = vo[key][n - 1]
x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(HERE / "out" / "vo" / t["file"]), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                                 capture_output=True, check=True).stdout, np.float32)
w = SR // 100; db = np.array([20 * np.log10(np.sqrt(np.mean(x[i:i + w] ** 2)) + 1e-9) for i in range(0, len(x) - w, w)])
quiet = db < -70; best = (0, 0); i = 0                                  # the longest run of 10 ms windows below -70 dB, not at the ends
while i < len(quiet):
    if quiet[i]:
        j = i
        while j < len(quiet) and quiet[j]: j += 1
        if i > 0 and j < len(quiet) and j - i > best[1] - best[0]: best = (i, j)
        i = j
    else: i += 1
a, b = best[0] / 100, best[1] / 100; cut = round((b - a) - keep, 2)
if cut <= 0: sys.exit(f"silence {b - a:.2f}s is not longer than {keep}s")
c0 = a + keep / 2; c1 = c0 + cut                                     # remove the middle of the silence
y = np.concatenate([x[:int(c0 * SR)], x[int(c1 * SR):]])
name = f"{key}_{n}t.wav"; p = HERE / "out" / "vo" / name
with wave.open(str(p), "wb") as f:
    f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((np.clip(y, -1, 1) * 32767).astype(np.int16).tobytes())
al = json.loads(json.dumps(t["alignment"]))
for k in ("character_start_times_seconds", "character_end_times_seconds"):
    al[k] = [round(v - cut, 3) if v >= c1 else (round(c0, 3) if v > c0 else v) for v in al[k]]
pid = json.loads((HERE / "state.json").read_text())["project_id"]
u = httpx.post(f"http://localhost:3001/api/reel-lab/projects/{pid}/assets/audio", files={"file": (name, p.read_bytes(), "audio/wav")}, timeout=120)
u.raise_for_status(); d = u.json()["data"]
vo[key].append({"n": len(vo[key]) + 1, "id": d["id"], "seconds": d.get("duration_seconds"), "file": name, "text": t["text"], "lang": t.get("lang"),
                "trimmed_from": n, "cut": [round(c0, 2), round(c1, 2)], "alignment": al})
VO.write_text(json.dumps(vo, indent=1, ensure_ascii=False), encoding="utf-8")
print(f"{key} take {n}: silence {a:.2f}-{b:.2f}s, cut {cut}s at {c0:.2f} -> take {len(vo[key])} {d['id']} {d.get('duration_seconds')}s")
