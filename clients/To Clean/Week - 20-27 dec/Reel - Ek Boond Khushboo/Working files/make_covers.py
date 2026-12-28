"""Covers: all eight bottles in the line-up, the logo, "Essential oil / in every bottle."   python make_covers.py
  ../cover.jpg            9:16
  ../cover 3x4-safe.jpg   logo, words and bottles inside Instagram's 3:4 grid crop (y 240-1680)"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import pic
H = Path(__file__).parent; R = H.parent; B = H.parents[1].parent / "Week - 14-20 dec" / "Reel - To Cook To Play ToClean" / "Working files" / "brand"
SERIF = str(B / "YoungSerif-Regular.ttf"); LOGO = Image.open(H / "brand" / "logo_oval.png").convert("RGBA")
def line(im, txt, cy, size, fill):
    f = ImageFont.truetype(SERIF, size); lay = Image.new("RGBA", im.size); d = ImageDraw.Draw(lay); d.text((540, cy), txt, font=f, fill=fill, anchor="mm")
    sh = Image.new("RGBA", im.size); sh.putalpha(lay.split()[3].point(lambda v: v * 0.6).filter(ImageFilter.GaussianBlur(9))); im.alpha_composite(sh); im.alpha_composite(lay)
def logo(im, cx, cy, w):
    l = LOGO.resize((w, round(w * LOGO.height / LOGO.width)), Image.LANCZOS); im.alpha_composite(l, (round(cx - w / 2), round(cy - l.height / 2)))
# (file, logo y, logo width, title y, subtitle y)
for name, ly, lw, ty, sy in (("cover.jpg", 235, 600, 1590, 1715), ("cover 3x4-safe.jpg", 400, 460, 1520, 1615)):
    im = Image.fromarray(pic.frame(14.6)).convert("RGBA"); logo(im, 540, ly, lw)
    line(im, "Essential oil", ty, 120, "white"); line(im, "in every bottle.", sy, 72, "#FFD400")
    im.convert("RGB").save(R / name, quality=93)
print("covers done")
