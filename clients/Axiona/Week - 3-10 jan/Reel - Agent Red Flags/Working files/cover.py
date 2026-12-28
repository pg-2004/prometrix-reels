"""Covers: the hook, one flagged message and the logo, all inside the 3:4 grid crop (y 240-1680).  python cover.py"""
from PIL import Image
import flags as F
T = F.HERE.parent; im = F.base().copy()
b = F.bubble(0, True); F.put(im, b, 540, 480, 1, 1.25); p = F.pill("RED FLAG"); F.put(im, p, 780, 580, 1, 1.25)
F.put(im, F.words("Agent ye bole?", F.SERIF, 150, F.WHITE), 540, 850); F.put(im, F.words("Ruk jaiye.", F.SERIF, 150, F.GOLD), 540, 1040)
l = Image.open(F.HERE / "brand/logo_alpha_from_ig.png").convert("RGBA"); l = l.crop(l.getbbox()); l = l.resize((480, round(l.height * 480 / l.width)), Image.LANCZOS); F.put(im, l, 540, 1430)
im = im.convert("RGB"); im.save(T / "cover.jpg", quality=92); im.crop((0, 240, 1080, 1680)).save(T / "cover 3x4-safe.jpg", quality=92)
