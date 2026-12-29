"""Covers for "Inki aankhon se dekhiye": cover.jpg (9:16) and cover 3x4-safe.jpg (logo and title inside the 3:4 crop).
One room frame split down the middle: clear on the left, the cataract look on the right, with the logo chip and a title band."""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
import build as B, gfx
HERE = Path(__file__).parent; REEL = HERE.parent
fr = np.array(np.load(str(B.CACHE) + ".npy", mmap_mode="r")[60])
cat = B.cataract(fr, 1.0, 0.2)
x = fr.copy(); x[:, 540:] = cat[:, 540:]
im = Image.fromarray(x).convert("RGBA"); ImageDraw.Draw(im).rectangle((537, 0, 543, 1920), fill=(255, 255, 255, 230))
logo = Image.open(HERE / "brand/logo_chip.png").convert("RGBA")
lg = logo.resize((360, int(logo.height * 360 / logo.width)), Image.LANCZOS)


def band(c, y0, y1):
    d = ImageDraw.Draw(c); d.rectangle((0, y0, 1080, y1), fill=(244, 241, 234, 238))
    d.text((540, y0 + 150), "Inki aankhon se", font=gfx.font("timesi.ttf", 84), fill=gfx.INK, anchor="ms")
    d.text((540, y0 + 270), "dekhiye…", font=gfx.font("times.ttf", 84), fill=gfx.TEAL, anchor="ms")


c = im.copy(); band(c, 1380, 1710); c.alpha_composite(lg, (60, 60))
c.convert("RGB").save(REEL / "cover.jpg", quality=92)
c = im.copy(); band(c, 1200, 1530); c.alpha_composite(lg, (60, 260))
c.convert("RGB").save(REEL / "cover 3x4-safe.jpg", quality=92)
print("covers")
