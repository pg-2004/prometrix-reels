"""Covers for "Is your admission file ready?": the crisp still of the full folder (stills/s5_1080.png: every document,
ID card and photos on top) with the hook card and logo.
cover.jpg = the reel's own layout (logo top-left at y 0.085); cover 3x4-safe.jpg = logo moved down inside Instagram's
3:4 grid crop (y 0.125-0.875). Run with CAST's venv python from this folder."""
from pathlib import Path
from PIL import Image

HERE = Path(__file__).parent; REEL = HERE.parent; G = HERE / "graphics" / "gfx"


def place(im, name, cx, cy, w):
    o = Image.open(G / f"{name}.png"); W = int(w * 1080); o = o.resize((W, int(o.height * W / o.width)), Image.LANCZOS)
    im.alpha_composite(o, (int(cx * 1080 - W / 2), int(cy * 1920 - o.height / 2)))


hook_w = Image.open(G / "hook.png").width / 2 / 1080
for name, logo_y in (("cover.jpg", 0.085), ("cover 3x4-safe.jpg", 0.20)):
    im = Image.open(HERE / "stills" / "s5_1080.png").convert("RGBA").resize((1080, 1920), Image.LANCZOS)
    place(im, "logo_box", 0.105, logo_y, 0.12)
    place(im, "hook", 0.5, 0.225, hook_w)
    im.convert("RGB").save(REEL / name, quality=92)
print("covers ok")
