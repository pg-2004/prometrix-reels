"""QC for an export: frame count, duration, loudness/peak, and a 15-frame contact sheet (out/qc_<name>.jpg).
  pwenv python qc.py out/<name>.mp4"""
import os, re, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw
CAST = Path(os.environ.get("CAST_BACKEND", "d:/My Agent/CAST/backend")); FF = str(next((CAST / "venv/Lib/site-packages/imageio_ffmpeg/binaries").glob("ffmpeg-win*.exe")))
f = Path(sys.argv[1]); tmp = f.parent / "qc_tmp"; tmp.mkdir(exist_ok=True)
r = subprocess.run([FF, "-hide_banner", "-nostats", "-i", str(f), "-map", "0:v:0", "-f", "null", "-", "-map", "0:a:0", "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True, errors="replace").stderr
frames = re.findall(r"frame=\s*(\d+)", r); dur = re.search(r"Duration: ([\d:.]+)", r).group(1)
I = re.findall(r"I:\s+(-?[\d.]+) LUFS", r); pk = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", r)
fps = re.search(r"(\d+(?:\.\d+)?) fps", r).group(1)
print(f"duration {dur}  fps {fps}  frames {frames[-1] if frames else '?'}  loudness {I[-1] if I else '?'} LUFS  peak {pk[-1] if pk else '?'} dBFS")
secs = sum(float(x) * 60 ** i for i, x in enumerate(reversed(dur.split(":"))))
ts = [round(secs * (i + .5) / 15, 2) for i in range(15)]; W, H = 270, 480
sheet = Image.new("RGB", (W * 5, (H + 26) * 3), "#222"); d = ImageDraw.Draw(sheet)
for i, t in enumerate(ts):
    p = tmp / f"f{i}.png"; subprocess.run([FF, "-v", "error", "-y", "-ss", str(t), "-i", str(f), "-frames:v", "1", str(p)])
    im = Image.open(p).convert("RGB").resize((W, H)); x, y = (i % 5) * W, (i // 5) * (H + 26); sheet.paste(im, (x, y + 26)); d.text((x + 6, y + 6), f"{t}s", fill="white")
out = f.parent / f"qc_{f.stem}.jpg"; sheet.save(out, quality=88); print("sheet", out)
