"""Graphics for the Creative Hands workshop reel (1080x1920). Output graphics/*.png"""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
HERE = Path(__file__).parent; G = HERE / "graphics"; G.mkdir(exist_ok=True)
LOGO = Image.open(HERE.parent.parent.parent / "brand" / "creative_hands_logo.jpg").convert("RGB")
# crop the white border of the logo
bg = Image.new("RGB", LOGO.size, (255, 255, 255)); from PIL import ImageChops
bbox = ImageChops.difference(LOGO, bg).point(lambda p: 255 if p > 14 else 0).getbbox(); LOGO = LOGO.crop(bbox)
F = lambda n, s: ImageFont.truetype(f"C:/Windows/Fonts/{n}", s)
SER, SERB, SERI = "times.ttf", "timesbd.ttf", "timesi.ttf"
W, H = 1080, 1920
GOLD = (244, 200, 90); CRIMSON = (110, 14, 30); WHITE = (255, 255, 255)


def plate(logo_w, pad, radius):
    lg = LOGO.resize((logo_w, int(LOGO.height * logo_w / LOGO.width)), Image.LANCZOS)
    p = Image.new("RGBA", (lg.width + 2 * pad, lg.height + 2 * pad), (0, 0, 0, 0))
    ImageDraw.Draw(p).rounded_rectangle([0, 0, p.width - 1, p.height - 1], radius, fill=(255, 255, 255, 255))
    p.paste(lg, (pad, pad)); return p


def center(d, y, text, font, fill, w=W, spacing=0):
    if spacing:
        tw = sum(d.textlength(c, font=font) for c in text) + spacing * (len(text) - 1); x = (w - tw) / 2
        for c in text: d.text((x, y), c, font=font, fill=fill); x += d.textlength(c, font=font) + spacing
    else:
        d.text(((w - d.textlength(text, font=font)) / 2, y), text, font=font, fill=fill)


# 1. small logo plate, top-left
plate(250, 14, 22).save(G / "logo_box.png")

# 2. bottom text band over the finished piece (dark gradient + white serif)
im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); px = im.load()
for y in range(int(H * 0.66), H):
    a = int(235 * min(1.0, max(0.0, (y - H * 0.66) / (H * 0.22))) ** 1.2)
    for x in range(W): px[x, y] = (30, 4, 8, a)
d = ImageDraw.Draw(im)
center(d, int(H * 0.828), "Workshop", F(SERB, 84), (255, 214, 110))
center(d, int(H * 0.875), "4th - 6th January 2027", F(SERB, 92), WHITE)
center(d, int(H * 0.935), "D-244, Vivek Vihar, Phase-1, Delhi 110095", F(SER, 50), WHITE)
im.save(G / "dates_band.png")

# 3. end card
ec = Image.new("RGB", (W, H), CRIMSON); d = ImageDraw.Draw(ec)
for i, a in enumerate(range(40)):                                    # soft vignette
    pass
d.rectangle([34, 34, W - 35, H - 35], outline=GOLD, width=3); d.rectangle([52, 52, W - 53, H - 53], outline=GOLD, width=1)
pl = plate(680, 30, 40); ec.paste(pl, ((W - pl.width) // 2, 120), pl)
y = 120 + pl.height + 80
center(d, y, "WORKSHOP", F(SERB, 110), GOLD, spacing=12); y += 150
center(d, y, "4th - 6th January 2027", F(SERB, 80), WHITE); y += 115
center(d, y, "D-244, Vivek Vihar, Phase-1,", F(SER, 52), WHITE); y += 62
center(d, y, "Delhi 110095", F(SER, 52), WHITE); y += 110
center(d, y, "For enquiry and booking", F(SERI, 52), GOLD); y += 78
bw, bh = 780, 140; bx = (W - bw) // 2
d.rounded_rectangle([bx, y, bx + bw, y + bh], 75, fill=GOLD)
center(d, y + 26, "98106 42551", F(SERB, 86), (70, 8, 18)); y += bh + 120
center(d, H - 130, "Some scenes in this video were made with AI", F(SERI, 34), (225, 190, 190))
ec.save(G / "end_card.png"); print("ok", ec.size)
