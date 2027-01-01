"""TCT Happy New Year reel: first frame for Omni (first.png) and a look preview with the
composited texts/logo (preview.png). Local, free. Run with CAST's venv python.

first.png  = base.png (Blinky + Smiley on paper, from Patients Ke Sawaal) + a paper bunting
             string across the upper third + a few paper confetti pieces. No writing of any kind.
preview.png = first.png + what CAST/pic.py will composite: big serif "2027", TCT logo,
             bottom subtitle. Only to show the look; not sent to Omni.
"""
import math, random
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).parent
W, H = 1080, 1920
PAPER = (244, 241, 234)
INK = (26, 26, 24)
TEAL = (46, 125, 128)
CORAL = (236, 122, 102)
YELLOW = (244, 196, 64)
BLUE = (52, 96, 200)
COLS = [TEAL, CORAL, YELLOW, BLUE]


def bunting(im):
    d = ImageDraw.Draw(im, "RGBA")
    # string sags between two points near the top edge
    x0, x1, y0, sag = -20, W + 20, 560, 110
    pts = []
    for i in range(0, 201):
        t = i / 200
        x = x0 + (x1 - x0) * t
        y = y0 + sag * math.sin(math.pi * t)
        pts.append((x, y))
    d.line(pts, fill=(90, 86, 80, 255), width=4)
    n = 11
    for k in range(n):
        t = (k + 0.5) / n
        x = x0 + (x1 - x0) * t
        y = y0 + sag * math.sin(math.pi * t)
        slope = math.atan2(sag * math.pi * math.cos(math.pi * t), (x1 - x0))
        hw, hh = 38, 86
        # triangle flag hanging from the string, rotated with the string slope
        tri = [(-hw, 0), (hw, 0), (0, hh)]
        ca, sa = math.cos(slope), math.sin(slope)
        poly = [(x + px * ca - py * sa, y + px * sa + py * ca) for px, py in tri]
        col = COLS[k % 4]
        sh = [(px + 5, py + 6) for px, py in poly]
        d.polygon(sh, fill=(0, 0, 0, 28))
        d.polygon(poly, fill=col + (255,), outline=(70, 66, 60, 255))


def confetti(im, seed=7, n=26):
    d = ImageDraw.Draw(im, "RGBA")
    rnd = random.Random(seed)
    placed = 0
    while placed < n:
        x, y = rnd.uniform(40, W - 40), rnd.uniform(720, 1080)
        col = COLS[rnd.randrange(4)]
        a = rnd.uniform(0, math.pi)
        L, T = rnd.uniform(14, 24), rnd.uniform(6, 9)
        ca, sa = math.cos(a), math.sin(a)
        rect = [(-L, -T), (L, -T), (L, T), (-L, T)]
        poly = [(x + px * ca - py * sa, y + px * sa + py * ca) for px, py in rect]
        d.polygon(poly, fill=col + (235,))
        placed += 1


def font(name, size):
    for f in [name, "C:/Windows/Fonts/" + name]:
        try:
            return ImageFont.truetype(f, size)
        except OSError:
            pass
    return ImageFont.load_default()


def preview(first):
    im = first.copy().convert("RGBA")
    d = ImageDraw.Draw(im)
    # big serif 2027 in the empty top area (composited, never drawn by Omni)
    f = font("timesbd.ttf", 300)
    txt = "2027"
    bb = d.textbbox((0, 0), txt, font=f)
    x = (W - (bb[2] - bb[0])) // 2 - bb[0]
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).text((x + 6, 250 + 10), txt, font=f, fill=(0, 0, 0, 60))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)))
    d = ImageDraw.Draw(im)
    d.text((x, 250), txt, font=f, fill=TEAL)
    f2 = font("times.ttf", 80)
    t2 = "Happy New Year"
    bb = d.textbbox((0, 0), t2, font=f2)
    d.text(((W - (bb[2] - bb[0])) // 2 - bb[0], 180), t2, font=f2, fill=INK)
    # TCT logo, top-left corner, ~0.2 wide badge
    logo = Image.open(HERE / "brand/logo.png").convert("RGBA")
    lw = int(W * 0.2)
    logo = logo.resize((lw, int(logo.height * lw / logo.width)), Image.LANCZOS)
    im.alpha_composite(logo, (36, 36))
    # bottom subtitle band (ink on paper, TCT precedent) + English in teal italic
    f3 = font("times.ttf", 62)
    s = "Naye saal mein muskuraate rahiye!"
    bb = d.textbbox((0, 0), s, font=f3)
    d.text(((W - (bb[2] - bb[0])) // 2 - bb[0], int(H * 0.872)), s, font=f3, fill=INK)
    f4 = font("timesi.ttf", 46)
    s2 = "Keep smiling in the new year!"
    bb = d.textbbox((0, 0), s2, font=f4)
    d.text(((W - (bb[2] - bb[0])) // 2 - bb[0], int(H * 0.918)), s2, font=f4, fill=TEAL)
    return im.convert("RGB")


if __name__ == "__main__":
    base = Image.open(HERE / "base.png").convert("RGB")
    assert base.size == (W, H), base.size
    first = base.copy()
    bunting(first)
    confetti(first)
    first.save(HERE / "first.png")
    preview(first).save(HERE / "preview.png")
    print("wrote first.png, preview.png")
