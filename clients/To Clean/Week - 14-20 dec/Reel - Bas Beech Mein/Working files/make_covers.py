"""Covers: the filter between the arm and the shower head ("Bas beech mein"), with the logo.  python make_covers.py
  ../cover.jpg            9:16, words in the reel's places
  ../cover 3x4-safe.jpg   logo, line and filter inside Instagram's 3:4 grid crop (y 240-1680)"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import pic
H = Path(__file__).parent; R = H.parent; B = H.parents[1] / "Reel - To Cook To Play ToClean" / "Working files" / "brand"
SERIF = str(B / "YoungSerif-Regular.ttf"); LOGO = Image.open(H / "brand" / "logo.png").convert("RGBA")
def line(im, txt, cy, size, fill):
    f = ImageFont.truetype(SERIF, size); lay = Image.new("RGBA", im.size); d = ImageDraw.Draw(lay); d.text((540, cy), txt, font=f, fill=fill, anchor="mm")
    sh = Image.new("RGBA", im.size); sh.putalpha(lay.split()[3].point(lambda v: v * 0.6).filter(ImageFilter.GaussianBlur(9))); im.alpha_composite(sh); im.alpha_composite(lay)
def logo(im, cx, cy, w):
    l = LOGO.resize((w, round(w * LOGO.height / LOGO.width)), Image.LANCZOS); im.alpha_composite(l, (round(cx - w / 2), round(cy - l.height / 2)))
# (file, picture time, logo x, y, width, title y, subtitle y): in the 3:4 one the wider frame keeps the hand clear of the words
for name, at, lx, ly, lw, ty, sy in (("cover.jpg", 15.6, 243, 127, 410, 1655, 1790), ("cover 3x4-safe.jpg", 14.3, 235, 330, 380, 1545, 1635)):
    im = Image.fromarray(pic.frame(at)).convert("RGBA"); logo(im, lx, ly, lw)
    line(im, "Bas beech mein.", ty, 112, "white"); line(im, "Just in between.", sy, 64, "#FFD400")
    im.convert("RGB").save(R / name, quality=93)
print("covers done")
