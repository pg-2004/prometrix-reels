"""Paints the white "SO..." shirt print out of the expert photo (local diffusion fill; the face is not touched).
   source/expert_photo.png -> source/expert_photo_clean.png ; python clean_print.py"""
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter
HERE = Path(__file__).parent
im = np.asarray(Image.open(HERE / "source/expert_photo.png").convert("RGB"), np.float32)
x0, y0, x1, y1 = 405, 635, 600, 730                        # box around the print only (chest), well below the face
reg = im[y0:y1, x0:x1]; mn, mx = reg.min(2), reg.max(2)
white = (mn > 38) & (mx - mn < 60)                           # white/grey print; red hair has low G/B so it stays
m = np.zeros(im.shape[:2], np.uint8); m[y0:y1, x0:x1][white] = 255
m = np.asarray(Image.fromarray(m).filter(ImageFilter.MaxFilter(9))) > 0
out = im.copy(); out[m] = np.nan
fill = np.where(m[..., None], 0, out)
known = (~m).astype(np.float32)
for _ in range(600):                                          # diffuse surrounding fabric into the hole
    acc = np.zeros_like(fill); wsum = np.zeros(known.shape, np.float32)
    for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        acc += np.roll(fill * known[..., None], (dy, dx), (0, 1)); wsum += np.roll(known, (dy, dx), (0, 1))
    new = acc / np.maximum(wsum, 1e-6)[..., None]
    upd = m & (wsum > 0)
    fill[upd] = new[upd]; known = np.where(upd, 1.0, known)
fill[m] += np.random.default_rng(3).normal(0, 2.5, (int(m.sum()), 3))   # knit grain
res = np.clip(np.where(m[..., None], fill, im), 0, 255).astype(np.uint8)
Image.fromarray(res).save(HERE / "source/expert_photo_clean.png")
Image.fromarray(res).crop((360, 620, 640, 760)).resize((560, 280)).save(HERE / "qc/print_zoom_clean.png")
print("masked px", int(m.sum()))
