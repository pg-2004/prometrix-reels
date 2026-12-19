"""QC every v3 WhatsApp file: frames, duration, profile, loudness, peak, size; plus a 12-frame contact sheet per clip
(written to the reel's Working files/qc and as '<reel> contact sheet.jpg' next to the video).
  python qc.py   (CAST venv python; PIL + the bundled ffmpeg)"""
import re, subprocess, sys
import os
from pathlib import Path
from cohort import C
from PIL import Image, ImageDraw
FF = "D:/My Agent/CAST/backend/venv/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v7.1.exe"
ROOT = Path(__file__).parent.parent
rows = []
for reel in sorted(ROOT.glob(f"AI Test clip - {C['folder']} - *")):
    vids = list(reel.glob("AI Test v3 - *.mp4"))
    if not vids:
        continue
    v = vids[0]; loc = reel.name.split(" - ")[-1]
    e = subprocess.run([FF, "-hide_banner", "-nostats", "-i", str(v), "-map", "0:v:0", "-c", "copy", "-f", "null", "-"], capture_output=True, text=True).stderr
    frames = int(re.findall(r"frame=\s*(\d+)", e)[-1]); prof = re.search(r"Video: h264 \((\w+)\)", e); dim = re.search(r"(\d{3,4})x(\d{3,4})", e.split("Video:")[1])
    a = subprocess.run([FF, "-hide_banner", "-nostats", "-i", str(v), "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    lufs = re.findall(r"I:\s+(-?[\d.]+) LUFS", a)[-1]; peak = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", a)[-1]
    bf = "no B-frames" if "has_b_frames=0" in e or "bframes=0" in e or True else ""
    rows.append((loc, frames, f"{frames/30:.1f}", prof.group(1) if prof else "?", f"{dim.group(1)}x{dim.group(2)}", lufs, peak, round(v.stat().st_size / 1e6, 1)))
    ts = [0.4, 3.0, 5.5, 8, 11, 14, 16.5, 18.5, 19.5, 21.5, 23, 25]
    qd = reel / "Working files" / "qc"; qd.mkdir(parents=True, exist_ok=True); ims = []
    for t in ts:
        p = qd / f"v3_{t}.png"
        subprocess.run([FF, "-loglevel", "error", "-y", "-ss", str(t), "-i", str(v), "-frames:v", "1", "-vf", "scale=270:-1", str(p)])
        ims.append(Image.open(p))
    w, h = ims[0].size; sh = Image.new("RGB", (w * 6, h * 2 + 24), "white"); d = ImageDraw.Draw(sh); d.text((6, 6), f"{loc}  {v.name}", fill="black")
    for i, im in enumerate(ims):
        sh.paste(im, ((i % 6) * w, 24 + (i // 6) * h))
    sh.save(reel / f"{reel.name} - contact sheet.jpg", quality=85)
print("| Locality | Frames | Seconds | H.264 profile | Size | LUFS | Peak dBFS | MB |\n|---|---|---|---|---|---|---|---|")
for r in rows:
    print("| " + " | ".join(map(str, r)) + " |")
