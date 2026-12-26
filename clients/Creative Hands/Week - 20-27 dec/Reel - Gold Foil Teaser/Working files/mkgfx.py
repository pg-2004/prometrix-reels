"""Graphics for the Creative Hands Gold Foil teaser (1080x1920): poster with the time/slot block removed, last frame with address + phone,
and the typed-note card steps. Output graphics/*.png"""
import random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from pathlib import Path
import numpy as np
HERE = Path(__file__).parent; G = HERE / "graphics"; G.mkdir(exist_ok=True)
POSTER = HERE.parents[2] / "brand" / "workshop_poster_gold_foil.png"
W, H = 1080, 1920
F = lambda n, s: ImageFont.truetype(f"C:/Windows/Fonts/{n}", s)

# ---- 1. poster without the "12 Noon Onwards" block (owner: no slots, no fees)
p = Image.open(POSTER).convert("RGB"); a = np.asarray(p).astype(float)
x0, x1, y0, y1 = 722, 1102, 706, 884
rng = np.random.default_rng(7)
for y in range(y0, y1):
    l = a[y, x0 - 10:x0 - 2].mean(axis=0); r = a[y, x1 + 2:x1 + 10].mean(axis=0)
    t = np.linspace(0, 1, x1 - x0)[:, None]
    a[y, x0:x1] = l * (1 - t) + r * t + rng.normal(0, 2.4, (x1 - x0, 3))
patched = Image.fromarray(np.clip(a, 0, 255).astype("uint8"))
mask = Image.new("L", p.size, 0); ImageDraw.Draw(mask).rectangle([x0 + 6, y0 + 6, x1 - 6, y1 - 6], fill=255); mask = mask.filter(ImageFilter.GaussianBlur(6))
p = Image.composite(patched, p, mask); p.save(G / "poster_no_slot.png")

# ---- 2. last frame: poster on a blurred copy of itself, address + phone below
bg = p.resize((int(H * p.width / p.height) if p.width / p.height > W / H else W, int(W * p.height / p.width) if p.width / p.height <= W / H else H)).filter(ImageFilter.GaussianBlur(36))
sc = max(W / p.width, H / p.height); bg = p.resize((int(p.width * sc), int(p.height * sc))).crop((0, 0, W, H)).filter(ImageFilter.GaussianBlur(36))
bg = Image.eval(bg, lambda v: int(v * 0.55))
pw = W; ph = int(p.height * pw / p.width); P2 = p.resize((pw, ph), Image.LANCZOS); PY = 40
bg.paste(P2, (0, PY))
d = ImageDraw.Draw(bg)
def center(y, t, f, fill): d.text(((W - d.textlength(t, font=f)) / 2, y), t, font=f, fill=fill)
yy = PY + ph + 28
center(yy, "D-244, Vivek Vihar, Phase-1, Delhi 110095", F("times.ttf", 46), (255, 255, 255))
bw, bh = 700, 104; bx = (W - bw) // 2; by = yy + 118
d.rounded_rectangle([bx, by, bx + bw, by + bh], 52, fill=(244, 200, 90))
center(by + 14, "98106 42551", F("timesbd.ttf", 72), (70, 8, 18))
center(yy + 68, "For enquiry and booking", F("timesi.ttf", 30), (244, 200, 90))
center(H - 54, "Some scenes in this video were made with AI", F("timesi.ttf", 26), (225, 200, 200))
bg.save(G / "end_frame.png"); print("end_frame text bottom", by + bh, "poster bottom", PY + ph)

# ---- 3. typed-note card, cumulative steps
FONT = "segoepr.ttf" if Path("C:/Windows/Fonts/segoepr.ttf").exists() else "arial.ttf"
FONTB = "segoeprb.ttf" if Path("C:/Windows/Fonts/segoeprb.ttf").exists() else "arialbd.ttf"
CX0, CX1, CY0, CY1 = 150, 930, 420, 1500
def card():
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([CX0 + 10, CY0 + 18, CX1 + 10, CY1 + 18], 34, fill=(0, 0, 0, 120)); im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(14)))
    d = ImageDraw.Draw(im)
    for y in range(CY0, CY1):                                   # soft green-cream gradient
        t = (y - CY0) / (CY1 - CY0); c = (int(228 - 10 * t), int(236 - 12 * t), int(214 - 14 * t), 255)
        d.line([(CX0 + 30, y), (CX1 - 30, y)], fill=c)
    d.rounded_rectangle([CX0, CY0, CX1, CY1], 34, outline=None)
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).rounded_rectangle([CX0, CY0, CX1, CY1], 34, fill=255)
    base = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gr = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(gr)
    for y in range(CY0, CY1):
        t = (y - CY0) / (CY1 - CY0); gd.line([(CX0, y), (CX1, y)], fill=(int(231 - 12 * t), int(238 - 14 * t), int(216 - 16 * t), 255))
    base.paste(gr, (0, 0), m); im = Image.alpha_composite(im, base)
    d = ImageDraw.Draw(im); mid = (CY0 + CY1) // 2; d.line([(CX0 + 6, mid), (CX1 - 6, mid)], fill=(150, 160, 130, 35), width=2)
    for cy, up in ((CY0, True), (CY1, False)):                  # binder clips
        x = W // 2 - 95; y = cy - (46 if up else -46)
        d.rounded_rectangle([x, cy - 52 if up else cy - 40, x + 190, cy + 40 if up else cy + 52], 10, fill=(244, 214, 160, 255), outline=(200, 160, 100, 255), width=3)
        for hx in (x + 28, x + 162):
            d.arc([hx - 38, (cy - 150) if up else (cy + 20), hx + 38, (cy + 10) if up else (cy + 150)], 180 if up else 0, 360 if up else 180, fill=(236, 200, 140, 255), width=7)
    return im
BASECARD = card()
INK = (20, 20, 20, 255); ORANGE = (240, 128, 20, 255)
STEPS = [  # (time, [(text, font, size, x, y, fill, underline)])
    (0.00, []),
    (0.30, [("Put", FONT, 70, 215, 600, INK, 0)]),
    (0.75, [("That", FONT, 70, 365, 600, INK, 0)]),
    (1.20, [("phone", FONT, 40, 560, 560, INK, 0)]),
    (1.60, [("Down", FONT, 70, 680, 600, INK, 0)]),
    (2.20, [("And", FONTB, 100, 440, 740, INK, 0)]),
    (2.80, [("Come to our", FONT, 66, 255, 900, INK, 0)]),
    (3.60, [("Gold Foil", FONTB, 90, 300, 1000, ORANGE, 1)]),
    (4.40, [("Painting", FONTB, 90, 300, 1150, ORANGE, 1)]),
    (5.20, [("Workshop", FONT, 80, 255, 1320, INK, 0)]),
]
def render(upto):
    im = BASECARD.copy(); d = ImageDraw.Draw(im)
    for _, items in STEPS[: upto + 1]:
        for t, fn, sz, x, y, fill, ul in items:
            f = F(fn, sz); d.text((x, y), t, font=f, fill=fill)
            if ul: d.line([(x, y + int(sz * 1.45)), (x + d.textlength(t, font=f), y + int(sz * 1.45))], fill=fill, width=6)
    return im
for i in range(len(STEPS)): render(i).save(G / f"note_{i}.png")
print("steps", [s[0] for s in STEPS])
