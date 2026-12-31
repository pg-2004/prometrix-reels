"""Covers for the 3D HTML "Admission Maze": the hook frame (stage t = 0.5 s: pawn in front, college at the top) + hook card + logo.
cover.jpg = the reel's own layout (logo top-left, hook card in the bottom band);
cover 3x4-safe.jpg = logo and card moved inside Instagram's 3:4 grid crop (y 0.125-0.875).
  pwenv python render.py stills 0.5   then   CAST python make_covers.py"""
from pathlib import Path
from PIL import Image
HERE = Path(__file__).parent; REEL = HERE.parent.parent; G = HERE.parent / "gfx"


def place(im, name, cx, cy, w):
    o = Image.open(G / f"{name}.png"); W = int(w * 1080); o = o.resize((W, int(o.height * W / o.width)), Image.LANCZOS)
    im.alpha_composite(o, (int(cx * 1080 - W / 2), int(cy * 1920 - o.height / 2)))


hook_w = Image.open(G / "hook.png").width / 2 / 1080
for name, logo_y, card_y in (("cover.jpg", 0.082, 0.885), ("cover 3x4-safe.jpg", 0.20, 0.585)):
    im = Image.open(HERE / "out" / "st_0.5.jpg").convert("RGBA")
    place(im, "logo_box", 0.125 if logo_y < 0.1 else 0.13, logo_y, 0.17 if logo_y < 0.1 else 0.13)
    place(im, "hook", 0.5, card_y, hook_w)
    im.convert("RGB").save(REEL / name, quality=92)
print("covers ok")
