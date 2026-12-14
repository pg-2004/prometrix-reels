"""Rule 3: the face every half second, next to the person's real photo and side views.
  python faces.py <clip.mp4> <doctor|host> x,y,w,h [step]   (box in a 1280x720 frame) -> qc/faces_<clip>_<who>.png"""
import subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw
f, who, box = sys.argv[1], sys.argv[2], [int(v) for v in sys.argv[3].split(",")]; step = float(sys.argv[4]) if len(sys.argv) > 4 else 0.5
x, y, w, h = box; T = 300; th = round(T * h / w)
b = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-vf", f"fps={1/step},scale=1280:720,crop={w}:{h}:{x}:{y}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE, stdin=subprocess.DEVNULL).stdout
n = len(b) // (w * h * 3); tiles = []
for v in ("front", "turned", "side"):
    i = Image.open(f"frames_src/refs/{who}_{v}.png").convert("RGB"); i.thumbnail((T, th)); c = Image.new("RGB", (T, th)); c.paste(i, ((T - i.width) // 2, 0)); tiles.append((f"REAL {v}", c))
tiles += [(f"{k * step:.1f}s", Image.frombytes("RGB", (w, h), b[k * w * h * 3:(k + 1) * w * h * 3]).resize((T, th), Image.LANCZOS)) for k in range(n)]
C = 8; s = Image.new("RGB", (C * T, th * ((len(tiles) + C - 1) // C)))
for k, (l, i) in enumerate(tiles): ImageDraw.Draw(i).text((6, 4), l, fill=(255, 255, 0)); s.paste(i, (T * (k % C), th * (k // C)))
o = f"qc/faces_{Path(f).stem}_{who}.png"; s.save(o); print(o, s.size)
