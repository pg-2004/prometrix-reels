"""Animated end card, 99 frames (3.3 s), drawn over a blurred copy of the last picture frame: Axiona logo pop, gold underline,
the four steps lighting up on a rail. The CTA, WhatsApp button and handle are CAST text items (tl.py), so they stay editable.
  frames(bg) yields RGB frames; used by pic.py"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont
HERE = Path(__file__).parent; W, H, N = 1080, 1920, 99
NAVY, GOLD = (3, 22, 52), (219, 162, 51)
SANS = "C:/Windows/Fonts/segoeui.ttf"
STEPS = ["Eligibility", "Documents", "DataFlow", "Exam"]


def clamp(x): return max(0.0, min(1.0, x))
def eo(x): return 1 - (1 - clamp(x)) ** 3
def back(x, s=1.5): x = clamp(x) - 1; return 1 + (s + 1) * x ** 3 + s * x ** 2


def paste(base, im, cx, cy, a=1.0, k=1.0):
    if a <= 0: return
    if k != 1: im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    if a < 1: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: round(v * a)))
    base.alpha_composite(im, (round(cx - im.width / 2), round(cy - im.height / 2)))


def frames(bg):
    logo = Image.open(HERE / "brand/logo_alpha_from_ig.png").convert("RGBA"); logo = logo.crop(logo.getbbox())
    logo = logo.resize((800, round(logo.height * 800 / logo.width)), Image.LANCZOS)
    f = ImageFont.truetype(SANS, 45); navy = Image.new("RGB", (W, H), NAVY); blurs = {}
    xs = [159, 413, 667, 921]; y = 1010
    for i in range(N):
        t = i / 30; k = eo(t / 0.5); r = round(28 * k)
        if r not in blurs: blurs[r] = bg.filter(ImageFilter.GaussianBlur(r)) if r else bg
        im = Image.blend(blurs[r], navy, 0.93 * k).convert("RGBA")
        paste(im, logo, W / 2, 600, eo((t - 0.2) / 0.3), 0.8 + 0.2 * back((t - 0.2) / 0.45))
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        q = eo((t - 0.6) / 0.8)
        if q > 0: d.line((xs[0], y, xs[0] + (xs[-1] - xs[0]) * q, y), fill=GOLD + (170,), width=4)
        for j, (x, s) in enumerate(zip(xs, STEPS)):
            a = eo((t - 0.6 - 0.2 * j) / 0.25)
            if a > 0:
                R = 15 * back((t - 0.6 - 0.2 * j) / 0.3)
                d.ellipse((x - R, y - R, x + R, y + R), fill=GOLD + (255,)); d.text((x, y + 62), s, font=f, fill=(255, 255, 255, round(255 * a)), anchor="mm")
        yield Image.alpha_composite(im, lay).convert("RGB")
