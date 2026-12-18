"""Covers for the reel: cover.jpg (full 9:16, a clinic frame with the SAWAAL 1 card + stamp, logo and title) and
cover 3x4-safe.jpg (everything inside Instagram's 3:4 grid crop, y 240-1680).
  python cover.py"""
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw
from cast_paths import FFMPEG
import build as B, pic_hook as ph
HERE = Path(__file__).parent; REEL = HERE.parent; W, H = 1080, 1920
INK, PAPER = B.INK, B.PAPER
logo = Image.open(HERE / "brand" / "logo.png").convert("RGBA"); logo = logo.crop(logo.getbbox())
def lg(w): return logo.resize((w, int(logo.height * w / logo.width)), Image.LANCZOS)

# full 9:16
raw = subprocess.run([FFMPEG, "-v", "error", "-ss", "23.4", "-i", str(HERE / "out" / "pic_full.mp4"), "-frames:v", "1",
                      "-f", "rawvideo", "-pix_fmt", "rgba", "-"], capture_output=True, check=True).stdout
c = Image.frombytes("RGBA", (W, H), raw); l = lg(270); c.alpha_composite(l, ((W - l.width) // 2, 12))
band = Image.new("RGBA", (W, 300), PAPER + (235,)); c.alpha_composite(band, (0, 1560))
d = ImageDraw.Draw(c)
d.text((540, 1680), "Patients ke sawaal,", font=ph.font("timesbd.ttf", 84), fill=INK, anchor="ms")
d.text((540, 1785), "Dr. Tara ke jawaab.", font=ph.font("timesbi.ttf", 84), fill=INK, anchor="ms")
c.convert("RGB").save(REEL / "cover.jpg", quality=92)

# 3:4-safe
c = Image.new("RGBA", (W, H), PAPER + (255,)); d = ImageDraw.Draw(c)
l = lg(300); c.alpha_composite(l, ((W - l.width) // 2, 262))
src = Image.open(HERE / "clinic_first.png").convert("RGB")
sw, sh = src.size; cx, cy, r = int(sw * 0.5), int(sh * 0.2), int(sw * 0.17)
src = src.crop((cx - r, cy - r, cx + r, cy + r)).resize((440, 440), Image.LANCZOS)
m = Image.new("L", (440, 440), 0); ImageDraw.Draw(m).ellipse((0, 0, 439, 439), fill=255)
d.ellipse((540 - 232, 790 - 232, 540 + 232, 790 + 232), fill=B.TEAL); c.paste(src, (320, 570), m)
d.text((540, 1135), "Patients ke sawaal,", font=ph.font("times.ttf", 100), fill=INK, anchor="ms")
d.text((540, 1255), "Dr. Tara ke jawaab.", font=ph.font("timesi.ttf", 100), fill=INK, anchor="ms")
for k, x in enumerate((0.22, 0.50, 0.78)):
    B.place(c, B.CARDS[k]["pill"], x, 0.705, 1.0)
for name, x in (("blinky", 0.16), ("smiley", 0.84)):
    s = B.SPRITES[name]; s = s.resize((210, int(s.height * 210 / s.width)), Image.LANCZOS); B.place(c, s, x, 0.805)
c.convert("RGB").save(REEL / "cover 3x4-safe.jpg", quality=92)
print("covers saved")
