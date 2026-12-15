"""Step 1 plates: align fA (hand) to fB (empty desk), paste fB's exact pixels back outside the hand, crop both to 9:16,
and find the sheet + ruled lines. Writes fA9.png, fB9.png, hand_mask9.png, page.json.
  pwenv python plates.py"""
import json
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage

HERE = Path(__file__).parent
A = np.asarray(Image.open(HERE / "fA.png").convert("RGB")).astype(np.float32)
B = np.asarray(Image.open(HERE / "fB.png").convert("RGB")).astype(np.float32)
H, W, _ = B.shape

# 1. global shift check (edit may have nudged the frame): test small integer shifts on the top quarter (no hand there)
best = None
for dy in range(-6, 7):
    for dx in range(-6, 7):
        a = np.roll(A, (dy, dx), (0, 1))[20:380, 20:W - 20]; b = B[20:380, 20:W - 20]
        e = float(np.mean(np.abs(a - b)))
        if best is None or e < best[0]: best = (e, dy, dx)
print("best shift", best)
A = np.roll(A, (best[1], best[2]), (0, 1))

# 2. hand mask = big difference, cleaned, dilated, feathered
d = np.abs(A - B).max(axis=2)
m = d > 40
m = ndimage.binary_opening(m, iterations=2)
lab, n = ndimage.label(m); sizes = ndimage.sum(m, lab, range(1, n + 1))
m = np.isin(lab, 1 + np.flatnonzero(sizes > 3000))
m = ndimage.binary_fill_holes(ndimage.binary_closing(m, iterations=6))
m = ndimage.binary_dilation(m, iterations=6)
soft = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(4))).astype(np.float32)[..., None] / 255
merged = A * soft + B * (1 - soft)
print("outside-hand mean diff before merge", float(np.mean(d[~m])))

# 3. crop 2:3 -> 9:16 (centre 864 wide)
cw = round(H * 9 / 16); x0 = (W - cw) // 2
crop = lambda arr: arr[:, x0:x0 + cw]
Image.fromarray(crop(merged).clip(0, 255).astype(np.uint8)).save(HERE / "fA9.png")
Image.fromarray(crop(B).astype(np.uint8)).save(HERE / "fB9.png")
Image.fromarray(crop((soft[..., 0] * 255)).astype(np.uint8)).save(HERE / "hand_mask9.png")

# 4. sheet bounds + ruled lines on the clean plate (9:16 crop coordinates, px of 864x1536)
Bc = crop(B); lum = Bc.mean(axis=2); sat = Bc.max(axis=2) - Bc.min(axis=2)
paper = (lum > 195) & (sat < 45)
cols = np.flatnonzero(paper.mean(axis=0) > 0.5); rows = np.flatnonzero(paper.mean(axis=1) > 0.4)
px0, px1, py0, py1 = int(cols[0]), int(cols[-1]), int(rows[0]), int(rows[-1])
band = Bc[py0:py1, px0 + 80:px1 - 20]
blue = (band[..., 2] - band[..., 0]).mean(axis=1)            # ruled lines are bluer than paper
blue = blue - ndimage.uniform_filter1d(blue, 25)
peaks = [i for i in range(2, len(blue) - 2) if blue[i] == blue[i - 2:i + 3].max() and blue[i] > 3]
lines = [py0 + p for p in peaks]
red = (Bc[py0 + 50:py1 - 50, px0:px0 + 150, 0] - Bc[py0 + 50:py1 - 50, px0:px0 + 150, 2]).mean(axis=0)
margin = px0 + int(np.argmax(red))
page = {"crop_x0": x0, "size": [cw, H], "sheet": [px0, py0, px1, py1], "margin_x": margin, "lines": lines}
(HERE / "page.json").write_text(json.dumps(page, indent=1)); print(json.dumps(page))
