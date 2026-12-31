"""Covers: the hob just wiped clean with "Hob" ticked, the logo, "New Year's first clean / Checklist ready?".   python make_covers.py
  ../cover.jpg            9:16
  ../cover 3x4-safe.jpg   logo, words and checklist inside Instagram's 3:4 grid crop (y 240-1680)"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import pic
H = Path(__file__).parent; R = H.parent; B = H.parents[2] / "Week - 14-20 dec" / "Reel - To Cook To Play ToClean" / "Working files" / "brand"
SERIF = str(B / "YoungSerif-Regular.ttf"); LOGO = Image.open(H / "brand" / "logo_oval.png").convert("RGBA")
def line(im, txt, cy, size, fill):
    f = ImageFont.truetype(SERIF, size); lay = Image.new("RGBA", im.size); d = ImageDraw.Draw(lay); d.text((540, cy), txt, font=f, fill=fill, anchor="mm")
    sh = Image.new("RGBA", im.size); sh.putalpha(lay.split()[3].point(lambda v: v * 0.7).filter(ImageFilter.GaussianBlur(9))); im.alpha_composite(sh); im.alpha_composite(lay)
def logo(im, x, cy, w):
    l = LOGO.resize((w, round(w * LOGO.height / LOGO.width)), Image.LANCZOS); im.alpha_composite(l, (x, round(cy - l.height / 2)))
for name, ly, ty, sy, listy in (("cover.jpg", 130, 1610, 1730, 120), ("cover 3x4-safe.jpg", 330, 1480, 1590, 300)):
    pic.LIST_Y = listy; pic.CARDS = []; im = Image.fromarray(pic.frame(7.25)).convert("RGBA"); logo(im, 40, ly, 340)
    line(im, "New Year's first clean", ty, 82, "white"); line(im, "Checklist ready?", sy, 64, "#FFD400")
    im.convert("RGB").save(R / name, quality=93)
print("covers done")
