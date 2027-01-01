"""Covers for the Edu "New Year 2027" greeting: stage frame t = 5.75 s (fireworks over the lit college) + HAPPY NEW YEAR 2027 card + logo.
cover.jpg = reel layout (logo top-left, card in the bottom band); cover 3x4-safe.jpg = both inside Instagram's 3:4 grid crop (y 0.125-0.875).
  pwenv python render.py stills 5.75   then   CAST python make_covers.py"""
from pathlib import Path
from PIL import Image
HERE = Path(__file__).parent; REEL = HERE.parent.parent; G = HERE.parent / "gfx"


def place(im, name, cx, cy, w):
    o = Image.open(G / f"{name}.png"); W = int(w * 1080); o = o.resize((W, int(o.height * W / o.width)), Image.LANCZOS)
    im.alpha_composite(o, (int(cx * 1080 - W / 2), int(cy * 1920 - o.height / 2)))


hw = Image.open(G / "hny.png").width / 2 / 1080
for name, (lx, ly, lw), cy in (("cover.jpg", (0.125, 0.082, 0.17), 0.88), ("cover 3x4-safe.jpg", (0.13, 0.20, 0.13), 0.78)):
    im = Image.open(HERE / "out" / "st_5.75.jpg").convert("RGBA")
    place(im, "logo_box", lx, ly, lw); place(im, "hny", 0.5, cy, hw)
    im.convert("RGB").save(REEL / name, quality=92)
print("covers ok")
