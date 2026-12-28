"""Covers: frame of cA with the title and logo, all inside the 3:4 grid crop (y 240-1680).  python cover.py"""
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from cast_paths import FFMPEG as FF
H = Path(__file__).parent; T = H.parent
subprocess.run([FF, "-v", "error", "-y", "-ss", "1.6", "-i", str(H / "out/cA.mp4"), "-frames:v", "1", "-vf", "scale=1080:1920:flags=lanczos", str(H / "out/cover_src.png")], check=True)
im = Image.open(H / "out/cover_src.png").convert("RGB")
g = Image.linear_gradient("L").resize((1080, 900)).point(lambda v: min(255, round(v * 1.5))); im.paste(Image.new("RGB", (1080, 900), (3, 22, 52)), (0, 1020), g)
d = ImageDraw.Draw(im); f = lambda n, z: ImageFont.truetype(f"C:/Windows/Fonts/{n}.ttf", z)
d.text((540, 1235), "Gulf jaungi.", font=f("timesbd", 150), fill="white", anchor="mm")
d.text((540, 1375), "Next year, pakka?", font=f("timesi", 92), fill=(240, 184, 64), anchor="mm")
l = Image.open(H / "brand/logo_alpha_from_ig.png").convert("RGBA"); l = l.crop(l.getbbox()); l = l.crop((0, 0, l.width, round(l.height * 0.74))); l = l.resize((360, round(l.height * 360 / l.width)), Image.LANCZOS)
im.paste(l, (360, 1465), l); im.save(T / "cover.jpg", quality=92); im.crop((0, 240, 1080, 1680)).save(T / "cover 3x4-safe.jpg", quality=92)
