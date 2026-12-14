"""Covers.  pwenv python make_covers.py
  cover.jpg            the clean export's end card at 27 s
  cover 3x4-safe.jpg   the end card rebuilt so "Welcome to", logo, line, products and button all sit inside Instagram's 3:4 grid crop (y 240-1680)"""
import subprocess
from pathlib import Path
import numpy as np
from PIL import Image
import pic
H = Path(__file__).parent; R = H.parent
raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", "27.0", "-i", str(H / "out" / "full_v1.mp4"), "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True, check=True).stdout
open(H / "out" / "_c.png", "wb").write(raw); Image.open(H / "out" / "_c.png").convert("RGB").save(R / "cover.jpg", quality=93)
im = Image.fromarray(pic.clip("c4")[-2].copy()); im = pic.logo(im, 5.0, 540, 528, 600); im = pic.family(im, 5.0, pic.END_FAMILY)
def put(f, cx, cy, s=1.0):
    w = Image.open(H / "words" / f).convert("RGBA"); w = w.resize((round(w.width * s), round(w.height * s)), Image.LANCZOS); im.paste(w, (round(cx - w.width / 2), round(cy - w.height / 2)), w)
put("welcome.png", 540, 318, 0.82); put("tagline.png", 540, 724, 0.96); put("button.png", 540, 1592)
im.save(R / "cover 3x4-safe.jpg", quality=93)
grid = im.crop((0, 240, 1080, 1680)); grid.thumbnail((540, 720)); grid.save(H / "out" / "_grid_check.jpg")
print("covers done")
