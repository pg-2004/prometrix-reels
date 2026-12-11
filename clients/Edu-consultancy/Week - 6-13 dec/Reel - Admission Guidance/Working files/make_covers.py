"""Build cover.jpg and cover 3x4-safe.jpg for Edu Reel 1.
args: export_frame.png raw_frame.png graphics_dir out_dir"""
import sys
from PIL import Image

export_frame, raw_frame, gdir, out = sys.argv[1:5]
W, H = 1080, 1920

# 1. full 9:16 cover: the exported frame at 3.5 s, as is
Image.open(export_frame).convert("RGB").save(f"{out}/cover.jpg", quality=92)

# 2. 3:4-safe cover: Instagram's grid shows the centre 1080x1440 (y 240..1680)
base = Image.open(raw_frame).convert("RGBA").resize((W, H), Image.LANCZOS)

def place(name, cx, cy, w):
    im = Image.open(f"{gdir}/{name}.png").convert("RGBA")
    pw = round(w * W); ph = round(im.height * pw / im.width)
    im = im.resize((pw, ph), Image.LANCZOS)
    base.alpha_composite(im, (round(cx * W - pw / 2), round(cy * H - ph / 2)))
    return round(cy * H - ph / 2), round(cy * H + ph / 2)

hw = Image.open(f"{gdir}/headline.png").width / 2 / 1080      # same scale rule as layout.py
print("headline y", place("headline", 0.5, 0.725, hw))
print("logo y", place("logo_box", 0.895, 0.19, 0.12))          # moved down from 0.085 into the safe band
base.convert("RGB").save(f"{out}/cover 3x4-safe.jpg", quality=92)
print("ok")
