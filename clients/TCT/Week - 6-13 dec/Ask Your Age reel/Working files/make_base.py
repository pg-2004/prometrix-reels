"""Cuts Blinky and Smiley out of the client's reference sheets and stands them on the campaign paper.
  python make_base.py  -> brand/blinky_cut.png, brand/smiley_cut.png, base.png (both posed), empty.png (paper only)"""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = Path(__file__).parent; B = HERE / "brand"
W, H = 1080, 1920
PAPER = (244, 241, 234)
FEET = 1590                      # where both characters stand
POS = {"blinky": (300, 430), "smiley": (785, 390)}     # centre x, target height


def cut(name, box, tol=34):
    im = Image.open(B / f"{name}.png").convert("RGB").crop(box); a = np.asarray(im).astype(int)
    bg = np.median(np.concatenate([a[:8].reshape(-1, 3), a[-8:].reshape(-1, 3), a[:, :8].reshape(-1, 3)]), 0)
    near = Image.fromarray(((np.abs(a - bg).sum(2) < tol) * 255).astype(np.uint8)).copy()
    h, w = a.shape[:2]
    for x, y in [(x, 0) for x in range(0, w, 3)] + [(x, h - 1) for x in range(0, w, 3)] + [(0, y) for y in range(0, h, 3)] + [(w - 1, y) for y in range(0, h, 3)]:
        if near.getpixel((x, y)) == 255: ImageDraw.floodfill(near, (x, y), 128, thresh=0)
    keep = np.asarray(near) != 128
    if name == "blinky":                         # the sheet's yellow ground shadow, around and between the feet
        R, G, Bc = a[..., 0], a[..., 1], a[..., 2]; rows = np.arange(h)[:, None] > 0.70 * h
        keep = keep & ~(rows & (Bc > 110) & (Bc < 215) & (R - Bc > 25) & (G > 170))
    alpha = Image.fromarray((keep * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8))
    rgba = im.convert("RGBA"); rgba.putalpha(alpha)
    bb = rgba.getbbox(); rgba = rgba.crop(bb); rgba.save(B / f"{name}_cut.png"); print(name, rgba.size)
    return rgba


def place(canvas, sprite, cx, h):
    s = h / sprite.height; sp = sprite.resize((round(sprite.width * s), h), Image.LANCZOS)
    sh = Image.new("L", (W, H), 0); d = ImageDraw.Draw(sh)
    rw = sp.width * 0.42; d.ellipse([cx - rw, FEET - 14, cx + rw, FEET + 14], fill=70)
    sh = sh.filter(ImageFilter.GaussianBlur(9))
    shadow = Image.new("RGBA", (W, H), (120, 112, 98, 0)); shadow.putalpha(sh)
    canvas.alpha_composite(shadow)
    lift = 26 if sp is not None and h < 420 else 0          # Smiley floats a little above the paper
    canvas.alpha_composite(sp, (round(cx - sp.width / 2), FEET - h - lift))


if __name__ == "__main__":
    bl = cut("blinky", (0, 0, 621, 636), tol=62); sm = cut("smiley", (0, 0, 630, 540))
    paper = Image.new("RGBA", (W, H), PAPER + (255,))
    paper.convert("RGB").save(HERE / "empty.png")
    base = paper.copy(); place(base, bl, *POS["blinky"]); place(base, sm, *POS["smiley"])
    base.convert("RGB").save(HERE / "base.png"); print("base.png")


# ---- the clinic door for the welcome: thin grey line art behind the characters ---------------------------------------
LINE = (112, 110, 102)


def tooth_icon(d, cx, cy, s):
    pts = [(cx - s, cy - s * 0.55), (cx - s * 0.55, cy - s), (cx, cy - s * 0.75), (cx + s * 0.55, cy - s), (cx + s, cy - s * 0.55),
           (cx + s * 0.8, cy + s * 0.2), (cx + s * 0.55, cy + s), (cx + s * 0.25, cy + s * 0.25), (cx, cy + s * 0.1),
           (cx - s * 0.25, cy + s * 0.25), (cx - s * 0.55, cy + s), (cx - s * 0.8, cy + s * 0.2)]
    d.line(pts + [pts[0]], fill=LINE, width=4, joint="curve")


def eye_icon(d, cx, cy, s):
    d.arc([cx - s, cy - s * 0.9, cx + s, cy + s * 0.9], 200, 340, fill=LINE, width=4)
    d.arc([cx - s, cy - s * 0.9, cx + s, cy + s * 0.9], 20, 160, fill=LINE, width=4)
    d.ellipse([cx - s * 0.32, cy - s * 0.32, cx + s * 0.32, cy + s * 0.32], outline=LINE, width=4)


def door_layer():
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    x0, x1, top, bot = 395, 685, 1085, FEET
    d.rectangle([x0 + 8, top + 8, x1 - 8, bot], fill=(252, 240, 205, 255))           # warm light inside
    for k in range(0, 9):                                                                # a hint of brick either side
        y = 955 + k * 70
        for xa, xb in ((300, 380), (700, 780)):
            if y < bot - 20: d.line([(xa + (k % 2) * 14, y), (xb - (k % 2) * 14, y)], fill=LINE + (110,), width=3)
    d.rectangle([x0, top, x1, bot], outline=LINE, width=5)                              # frame
    mid = (x0 + x1) // 2; d.line([(mid, top), (mid, bot)], fill=LINE, width=4)       # two glass leaves
    for xa, xb in ((x0 + 22, mid - 18), (mid + 18, x1 - 22)):
        d.rectangle([xa, top + 26, xb, bot - 30], outline=LINE, width=3)
        d.line([(xa + 18, top + 60), (xa + 52, top + 26)], fill=LINE + (140,), width=3)   # glass glint
    d.line([(mid - 32, 1300), (mid - 32, 1390)], fill=LINE, width=6); d.line([(mid + 32, 1300), (mid + 32, 1390)], fill=LINE, width=6)
    d.rectangle([x0 - 20, 925, x1 + 20, 1050], outline=LINE, width=5, fill=(250, 248, 242, 255))   # sign with a tooth and an eye
    tooth_icon(d, 480, 988, 34); eye_icon(d, 600, 988, 44)
    d.line([(x0 - 60, 925 - 22), (x1 + 60, 925 - 22)], fill=LINE, width=4)              # awning line
    d.rounded_rectangle([x0 - 10, bot - 6, x1 + 10, bot + 16], radius=6, outline=LINE, width=3)     # doormat
    return L


def door_frame():
    bl = Image.open(B / "blinky_cut.png"); sm = Image.open(B / "smiley_cut.png")
    im = Image.new("RGBA", (W, H), PAPER + (255,)); im.alpha_composite(door_layer())
    place(im, bl, *POS["blinky"]); place(im, sm, *POS["smiley"])
    im.convert("RGB").save(HERE / "base_door.png"); print("base_door.png")
