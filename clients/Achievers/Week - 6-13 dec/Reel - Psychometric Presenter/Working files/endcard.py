"""End card like RightStep's own reel (logo centred on black), plus the site's CTA as a brand-blue button and the URL.
  python endcard.py  -> endcard.png (1080x1920)"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
HERE = Path(__file__).parent; FONTS = Path("d:/My Agent/CAST/src/assets/fonts")
W, H = 1080, 1920; BLUE = (88, 119, 209)
im = Image.new("RGB", (W, H), (0, 0, 0))
logo = Image.open(HERE / "brand" / "rs_logo.png").convert("RGBA")
lw = int(W * 0.50); logo = logo.resize((lw, lw), Image.LANCZOS)
im.paste(logo, ((W - lw) // 2, 520), logo)
d = ImageDraw.Draw(im)
btn_f = ImageFont.truetype(str(FONTS / "CastSerif-Bold.ttf"), 54)
url_f = ImageFont.truetype(str(FONTS / "CastSerif-Regular.ttf"), 42)
label = "Start Career Assessment"
bw = d.textlength(label, font=btn_f) + 110; bh = 116; bx = (W - bw) / 2; by = 1190
d.rounded_rectangle([bx, by, bx + bw, by + bh], radius=18, fill=BLUE)
d.text((W / 2, by + bh / 2), label, font=btn_f, fill="white", anchor="mm")
d.text((W / 2, by + bh + 70), "rightstep.edumilestones.com", font=url_f, fill=(225, 225, 225), anchor="mm")
im.save(HERE / "endcard.png"); print("endcard.png")
