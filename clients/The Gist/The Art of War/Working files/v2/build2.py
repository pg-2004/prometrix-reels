"""Master voice timeline for the full film: OPEN at 0.6 s, then S05..S21 with gaps (act cards get 2.6 s).
Writes out/vo_full.wav and stage/words.js (WORDS = opening words, SCN = per-scene start/end/words in film time)."""
import json, subprocess
from pathlib import Path
HERE = Path(__file__).parent; OUT = HERE / "out"
FF = "d:/My Agent/CAST/backend/venv/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v7.1.exe"
PICK = json.loads((HERE / "picks2.json").read_text()); vo = json.loads((HERE / "vo2.json").read_text(encoding="utf-8"))
ACT = {"S05": 2.6, "S09": 2.6, "S13": 2.6, "S16": 2.6, "S18": 2.6, "S20": 1.6}
def dur(p):
    o = subprocess.run([FF, "-i", str(p)], capture_output=True, text=True).stderr
    h, m, s = o.split("Duration: ")[1].split(",")[0].split(":"); return int(h) * 3600 + int(m) * 60 + float(s)
def words(al, off):
    ws = []; cur = ""; s0 = pe = 0
    for ch, a, b in zip(al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]):
        if ch.strip() == "":
            if cur: ws.append({"w": cur, "s": round(off + s0, 3), "e": round(off + pe, 3)}); cur = ""
        else:
            if not cur: s0 = a
            cur += ch; pe = b
    if cur: ws.append({"w": cur, "s": round(off + s0, 3), "e": round(off + pe, 3)})
    return [w for w in ws if not (w["w"].startswith("[") or w["w"].endswith("]"))]
t = 0.6; scn = {}; items = []
for k in PICK:
    e = [x for x in vo[f"mcv_{k}"] if x["n"] == PICK[k]][0]; f = OUT / "vo" / e["file"]; d = dur(f)
    if k != "OPEN": t += ACT.get(k, 0.75)
    scn[k] = {"start": round(t, 3), "end": round(t + d, 3), "words": words(e["alignment"], t)}; items.append((f, t)); t += d
    if k == "OPEN": t += 0.6   # the title lingers
total = round(t + 3.5, 2)
args = [FF, "-v", "error", "-y"]; fl = []
for i, (f, at) in enumerate(items): args += ["-i", str(f)]; fl.append(f"[{i}:a]adelay={int(at*1000)}|{int(at*1000)},apad[a{i}]")
args += ["-filter_complex", ";".join(fl) + ";" + "".join(f"[a{i}]" for i in range(len(items))) + f"amix=inputs={len(items)}:normalize=0,atrim=0:{total}[m]", "-map", "[m]", "-ar", "44100", str(OUT / "vo_full.wav")]
subprocess.run(args, check=True)
op = [dict(w, s=round(w["s"] - 0.6, 3), e=round(w["e"] - 0.6, 3)) for w in scn["OPEN"]["words"]]   # opening code adds LEAD itself
(HERE / "stage" / "words.js").write_text("window.WORDS = " + json.dumps(op) + ";\nwindow.SCN = " + json.dumps({k: v for k, v in scn.items() if k != "OPEN"}) + ";\nwindow.TOTAL = " + str(total) + ";", encoding="utf-8")
print("total", total); [print(k, v["start"], v["end"]) for k, v in scn.items()]
