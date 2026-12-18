"""QC an exported explainer: frame count vs duration, loudness / peak, a contact sheet, and a transcript check that the
masked words (names, digits) are NOT audible.
  python qc_export.py <export.mp4> <outdir> [--ffmpeg PATH] [--forbid rohan,khanna,nine,...]
Needs numpy + Pillow (pwenv). The transcript uses faster-whisper from sttenv: run this file with the pwenv python, it calls
sttenv/Scripts/python.exe tools/stt.py itself. Prints PASS/FAIL lines; exits 1 on any FAIL."""
import json, re, subprocess, sys
from pathlib import Path
from PIL import Image

a = sys.argv[1:]; FF = "d:/My Agent/CAST/backend/venv/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v7.1.exe"
if "--ffmpeg" in a: i = a.index("--ffmpeg"); FF = a[i + 1]; a = a[:i] + a[i + 2:]
FORBID = "rohan,khanna,nine,eight,one,zero,five,seven,two"   # the spoken name + the digit words of the dictated number
if "--forbid" in a: i = a.index("--forbid"); FORBID = a[i + 1]; a = a[:i] + a[i + 2:]
WINDOW = None                                                   # only look for them inside this stretch (the dictation line), e.g. --window 19.9,34.8
if "--window" in a: i = a.index("--window"); WINDOW = tuple(float(x) for x in a[i + 1].split(",")); a = a[:i] + a[i + 2:]
mp4, out = Path(a[0]), Path(a[1]); out.mkdir(parents=True, exist_ok=True)
STT = Path("C:/Users/Admin/Desktop/CLIENT/_tools/sttenv/Scripts/python.exe"); STTPY = Path(__file__).parent / "stt.py"
bad = 0
def run(*c): return subprocess.run(list(c), capture_output=True, text=True)

info = run(FF, "-i", str(mp4)).stderr
dur = re.search(r"Duration: (\d+):(\d+):([\d.]+)", info); secs = int(dur[1]) * 3600 + int(dur[2]) * 60 + float(dur[3])
n = run(FF, "-i", str(mp4), "-map", "0:v:0", "-f", "null", "-", "-progress", "pipe:1", "-nostats").stdout
frames = int(re.findall(r"frame=(\d+)", n)[-1]); fps = float(re.search(r"(\d+(?:\.\d+)?) fps", info)[1])
print(f"duration {secs:.2f} s, {frames} video frames ({frames / fps:.2f} s at {fps} fps)")
if abs(frames / fps - secs) > 0.25: bad += 1; print("FAIL frame count differs from duration by", round(secs - frames / fps, 2), "s")
else: print("PASS frame count matches duration")

ebu = run(FF, "-i", str(mp4), "-af", "ebur128=peak=true", "-f", "null", "-").stderr
lufs = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", ebu)[-1]); peak = float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", ebu)[-1])
print(f"loudness {lufs} LUFS, true peak {peak} dBFS"); print("PASS loudness" if -16 <= lufs <= -12 and peak < -0.9 else "WARN loudness outside -16..-12 LUFS / peak < -1")

cols, rows = 5, 4; W, H = 480, 270; sheet = Image.new("RGB", (cols * W, rows * H), "black")
for i in range(cols * rows):
    t = secs * (i + 0.5) / (cols * rows); f = out / f"_f{i}.png"
    run(FF, "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", str(mp4), "-frames:v", "1", "-vf", f"scale={W}:{H}", str(f))
    if f.exists(): sheet.paste(Image.open(f).convert("RGB"), ((i % cols) * W, (i // cols) * H)); f.unlink()
sheet.save(out / "contact_sheet.jpg", quality=88); print("contact sheet", out / "contact_sheet.jpg")

wav = out / "audio.wav"; run(FF, "-v", "error", "-y", "-i", str(mp4), "-vn", "-ac", "1", "-ar", "16000", str(wav))
t = subprocess.run([str(STT), str(STTPY), str(wav)], capture_output=True, text=True, env={**__import__("os").environ, "PATH": str(Path(FF).parent) + ";" + __import__("os").environ["PATH"]})
(out / "transcript.txt").write_text(t.stdout, encoding="utf-8"); print(t.stdout.strip().splitlines()[1] if len(t.stdout.strip().splitlines()) > 1 else t.stdout[:500])
toks = [(m[1].strip(".,!?").lower(), float(m[2])) for m in re.finditer(r"(\S+)@([\d.]+)", " ".join(t.stdout.splitlines()[2:]))]
if WINDOW: toks = [x for x in toks if WINDOW[0] <= x[1] <= WINDOW[1]]
hit = sorted({w for w, _ in toks} & set(FORBID.lower().split(",")))
if hit: bad += 1; print("FAIL audible masked words:", hit)
else: print("PASS none of", FORBID, "audible", f"in {WINDOW}" if WINDOW else "")
digits = re.findall(r"\b\d{4,}\b", " ".join(w for w, _ in toks))
if digits: bad += 1; print("FAIL long digit strings audible:", digits)
sys.exit(1 if bad else 0)
