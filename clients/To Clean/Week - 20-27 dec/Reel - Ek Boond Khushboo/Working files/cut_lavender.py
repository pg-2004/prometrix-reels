"""Cuts the lavender floor-cleaner bottle out of the client's poster (floor_lavender.jpg, a different shot from the other three scents).
Hand-traced outline, symmetric about the cap's centre. No AI, label untouched.   python cut_lavender.py -> cut/floor_lavender.png"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter
HERE = Path(__file__).parent; SRC = HERE.parents[2] / "Source images" / "floor_lavender.jpg"
# right half of the outline (dx from the centre, dy from the top), traced on a 0.75x view of the crop that starts at (700, 60)
RH = [(0, 18), (52, 18), (60, 24), (63, 32), (63, 96), (70, 104), (80, 113), (115, 150), (140, 188), (158, 225), (175, 263), (210, 338), (230, 413), (236, 450),
      (240, 500), (241, 860), (239, 915), (232, 945), (215, 960), (190, 966), (0, 968)]
CX = 270
pts = [(CX + dx, dy) for dx, dy in RH] + [(CX - dx, dy) for dx, dy in reversed(RH)]
src = [(700 + x / 0.75, 60 + y / 0.75) for x, y in pts]
im = Image.open(SRC).convert("RGB"); z = 4
m = Image.new("L", (im.width * z, im.height * z)); ImageDraw.Draw(m).polygon([(x * z, y * z) for x, y in src], fill=255)
m = m.filter(ImageFilter.GaussianBlur(6)).point(lambda v: 255 if v > 140 else 0).filter(ImageFilter.GaussianBlur(4)).resize(im.size, Image.LANCZOS)
im.putalpha(m); xs = [p[0] for p in src]; ys = [p[1] for p in src]
im.crop((int(min(xs)) - 3, int(min(ys)) - 3, int(max(xs)) + 4, int(max(ys)) + 4)).save(HERE / "cut" / "floor_lavender.png"); print("ok")
