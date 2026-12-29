"""Covers for the reel: cover.jpg (9:16, the sweets frame + logo + title band) and cover 3x4-safe.jpg (everything inside the 3:4 crop)."""
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw
from cast_paths import FFMPEG
import gfx
HERE = Path(__file__).parent; REEL = HERE.parent
raw = subprocess.run([FFMPEG, "-v", "error", "-ss", "4.6", "-i", str(HERE / "out/c3.mp4"), "-frames:v", "1", "-vf", "scale=1080:1920", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                     capture_output=True, check=True).stdout
im = Image.frombytes("RGB", (1080, 1920), raw).convert("RGBA")
logo = Image.open(HERE / "brand/logo_chip.png").convert("RGBA")


def band(c, y0, y1):
    d = ImageDraw.Draw(c); d.rectangle((0, y0, 1080, y1), fill=(244, 241, 234, 238))
    d.text((540, y0 + 150), "Ek daant ki kahani", font=gfx.font("timesi.ttf", 84), fill=gfx.INK, anchor="ms")
    d.text((540, y0 + 270), "dard se pehle…", font=gfx.font("times.ttf", 84), fill=gfx.TEAL, anchor="ms")


c = im.copy(); band(c, 1380, 1710)
lg = logo.resize((360, int(logo.height * 360 / logo.width)), Image.LANCZOS); c.alpha_composite(lg, (60, 60))
c.convert("RGB").save(REEL / "cover.jpg", quality=92)
# 3:4 safe: the middle 1080x1440 holds the logo and the title
c = im.copy(); band(c, 1200, 1530)
c.alpha_composite(lg, (60, 260))
c.convert("RGB").save(REEL / "cover 3x4-safe.jpg", quality=92)
print("covers")
