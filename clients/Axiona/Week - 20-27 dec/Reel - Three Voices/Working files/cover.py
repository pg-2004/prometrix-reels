"""Covers for the "Three Voices" reel: the presenter's hook shot, the round badge, the hook question.
  cover.jpg (9:16)   cover 3x4-safe.jpg (badge and words inside Instagram's 3:4 grid crop, y 240-1680)"""
from pathlib import Path
import numpy as np
from PIL import Image
import pic, fx
HERE = Path(__file__).parent; REEL = HERE.parent
tn = pic.TURNS[0]; src = pic.Src("a1"); base = pic.person(src, tn, 1.2); src.close()
def make(name, cx, cy, w, y1, y2):
    img = base.copy()
    fx.draw_logo(img, pic.LOGO, 0, -10, 1.0, cx=cx, cy=cy, width=w)
    for it in (("Who covers the shift?", 0, 1, y1, 0.105, "#FFFFFF", {}), ("when three people don't turn up", 0, 1, y2, 0.05, "#EEB534", {"italic": True})):
        fx.draw_text(img, 0.8, it)
    Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).save(REEL / name, quality=92); print("wrote", name)
make("cover.jpg", 150, 146, 212, 0.845, 0.905)
make("cover 3x4-safe.jpg", 160, 375, 230, 0.79, 0.845)
