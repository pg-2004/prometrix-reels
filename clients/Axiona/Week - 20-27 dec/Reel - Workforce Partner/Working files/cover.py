"""Covers for the Axiona Consultancy "Workforce Partner" reel: her tight hook shot, the logo, the hook line.
  cover.jpg            full 9:16
  cover 3x4-safe.jpg   logo and words inside Instagram's 3:4 grid crop (the middle 1080x1440, y 240-1680)
  python cover.py"""
from pathlib import Path
import numpy as np
from PIL import Image
import pic, fx

HERE = Path(__file__).parent; REEL = HERE.parent
sg = pic.SEGS[0]; src = pic.Src("p1"); s = 0.30                  # warm natural smile, the frame closest to her real photo
base = pic.presenter(src, sg, s); src.close()
LOGO = HERE / "brand" / "badge_round.png"          # round AXIONA CONSULTING badge


def make(name, logo_cy, line_y, sub_y):
    img = base.copy()
    fx.draw_logo(img, LOGO, 0, -10, 1.0, cx=160 if "3x4" in name else 150, cy=logo_cy, width=230 if "3x4" in name else 212)
    for item in (("One empty shift.", 0, 1, line_y, 0.112, "#FFFFFF", {}),
                 ("can slow your whole operation.", 0, 1, sub_y, 0.058, "#EEB534", {"italic": True})):
        fx.draw_text(img, 0.8, item)
    Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).save(REEL / name, quality=92); print("wrote", REEL / name)


make("cover.jpg", 146, 0.845, 0.905)
make("cover 3x4-safe.jpg", 375, 0.79, 0.845)
