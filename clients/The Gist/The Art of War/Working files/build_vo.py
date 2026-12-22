"""Joins the picked takes into out/vo_master.wav with natural gaps; writes timing.json (line + word times).
  python build_vo.py [last_line]"""
import json, re, subprocess, sys
from pathlib import Path
HERE = Path(__file__).parent; OUT = HERE / "out"
FF = "d:/My Agent/CAST/backend/venv/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v7.1.exe"
PICK = json.loads((HERE / "picks.json").read_text())          # {"1": 2, "2": 1, ...}
GAP = {"default": 0.45, "8": 0.9, "9": 1.0, "13": 1.0, "7": 0.7, "5": 0.6}   # silence after a line
vo = json.loads((HERE / "vo.json").read_text(encoding="utf-8"))
last = int(sys.argv[1]) if len(sys.argv) > 1 else max(int(k) for k in PICK)
def dur(p):
    o = subprocess.run([FF, "-i", str(p)], capture_output=True, text=True).stderr
    h, m, s = o.split("Duration: ")[1].split(",")[0].split(":"); return int(h) * 3600 + int(m) * 60 + float(s)
t = 0.4; items = []; lines = {}
for k in sorted(PICK, key=int):
    if int(k) > last: break
    e = [x for x in vo[f"george_{k}"] if x["n"] == PICK[k]][0]; f = OUT / "vo" / e["file"]; d = dur(f)
    al = e["alignment"]; chars = al["characters"]; st = al["character_start_times_seconds"]; en = al["character_end_times_seconds"]
    words = []; cur = ""; ws = None
    for ch, a, b in zip(chars, st, en):
        if ch.strip() == "":
            if cur: words.append({"w": cur, "s": round(t + ws, 3), "e": round(t + pe, 3)}); cur = ""
        else:
            if not cur: ws = a
            cur += ch; pe = b
    if cur: words.append({"w": cur, "s": round(t + ws, 3), "e": round(t + pe, 3)})
    lines[k] = {"file": e["file"], "start": round(t, 3), "end": round(t + d, 3), "words": words}
    items.append((f, t)); t += d + GAP.get(k, GAP["default"])
args = [FF, "-v", "error", "-y"]; fl = []
for i, (f, at) in enumerate(items):
    args += ["-i", str(f)]; fl.append(f"[{i}:a]adelay={int(at*1000)}|{int(at*1000)},apad[a{i}]")
mix = "".join(f"[a{i}]" for i in range(len(items)))
fc = ";".join(fl) + f";{mix}amix=inputs={len(items)}:normalize=0:duration=longest,atrim=0:{t:.3f}[m]"
args += ["-filter_complex", fc, "-map", "[m]", "-ar", "44100", str(OUT / "vo_master.wav")]
subprocess.run(args, check=True)
(OUT / "timing.json").write_text(json.dumps({"total": round(t, 3), "lines": lines}, indent=1))
print("total", round(t, 2)); [print(k, v["start"], v["end"]) for k, v in lines.items()]
(HERE / "stage").mkdir(exist_ok=True)
(HERE / "stage" / "timing.js").write_text("window.TM = " + json.dumps({"total": round(t, 3), "lines": lines}) + ";", encoding="utf-8")
