"""Stage assets: stage/art/NN.jpg (long side 1400, EXIF-rotated), stage/art/art.js (sizes), stage/bg.jpg (cream watercolour paper 1080x1920).
python prep.py"""
import json, numpy as np
from pathlib import Path
from PIL import Image, ImageOps, ImageFilter
HERE = Path(__file__).parent; A = HERE / "art"; O = HERE / "stage" / "art"; O.mkdir(parents=True, exist_ok=True)
info = {}
for p in sorted(A.iterdir()):
    if "dup" in p.name: continue                     # 13 is the same peony as 05
    im = ImageOps.exif_transpose(Image.open(p)).convert("RGB"); im.thumbnail((1400, 1400), Image.LANCZOS)
    nn = p.name[:2]; im.save(O / f"{nn}.jpg", quality=90); av = np.asarray(im.resize((32, 32))).reshape(-1, 3).mean(0); g = av.mean(); av = np.clip(g + (av - g) * 1.6, 0, 255)   # average colour, a little more saturated
    info[nn] = {"name": p.stem[3:], "w": im.width, "h": im.height, "c": "rgb(%d,%d,%d)" % tuple(av)}
(O / "art.js").write_text("window.ART = " + json.dumps(info, indent=0) + ";\n"); print(len(info), "paintings")
# cream paper with soft watercolour washes in the corners (static; the stage only drifts it slowly)
W, H = 1200, 2100; rng = np.random.default_rng(7)
base = np.ones((H, W, 3), np.float32) * np.array([247, 241, 230], np.float32)
yy, xx = np.mgrid[0:H, 0:W]
for (cx, cy, r, col, a) in [(-80, 180, 520, (240, 170, 185), .30), (1260, 420, 560, (150, 205, 210), .26), (1150, 1900, 600, (250, 215, 140), .28),
                            (-120, 1650, 560, (190, 175, 225), .26), (600, -150, 420, (250, 200, 160), .16)]:
    d = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2) / r
    edge = np.asarray(Image.fromarray((rng.random((H // 8, W // 8)) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(20))) / 255.0
    m = np.clip(1.15 - d - (edge - .5) * .6, 0, 1) ** 1.6 * a
    base = base * (1 - m[..., None]) + np.array(col, np.float32) * m[..., None]
v = np.sqrt(((xx - W / 2) / (W * .75)) ** 2 + ((yy - H / 2) / (H * .7)) ** 2); base *= (1 - np.clip(v - .55, 0, 1) * .10)[..., None]
grain = np.asarray(Image.fromarray((rng.normal(128, 40, (H, W))).clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.7))).astype(np.float32) - 128
fib = np.asarray(Image.fromarray((rng.normal(128, 60, (H // 3, W // 3))).clip(0, 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)).astype(np.float32) - 128
base += (grain * .05 + fib * .04)[..., None]
Image.fromarray(base.clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.4)).save(HERE / "stage" / "bg.jpg", quality=92); print("bg done")
