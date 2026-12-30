"""Chained stills for the Admission Maze, all made from s0_raw.png (1024x1536) so every still matches it.
The yellow pawn is cut out, its old spot filled with board, and it is pasted at each new spot with a soft shadow;
lamps turn red by tinting the head and adding light. Output: stills/sN_916.png (864x1536, 9:16 crop x 80..944).
  python build_stills.py"""
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter
HERE = Path(__file__).parent; OUT = HERE / "stills"; OUT.mkdir(exist_ok=True)
RAW = np.asarray(Image.open(HERE / "s0_raw.png").convert("RGB")).astype(np.float32)
H, W, _ = RAW.shape
CROP_X = 80                        # 9:16 crop: x 80..944
PAWN_BOX = (498, 1058, 552, 1138)  # x0 y0 x1 y1 around the pawn in s0_raw
FILL_BOX = (500, 1062, 570, 1140)  # pawn + its shadow, up to the right wall
PAWN_BASE = (524, 1128)           # bottom centre of the pawn in s0_raw
LAMPS = {"low_left": (286, 943, 16), "mid_right": (713, 686, 15), "high_left": (312, 462, 15)}  # head centre, radius


def pawn_cutout():
    x0, y0, x1, y1 = PAWN_BOX
    p = RAW[y0:y1, x0:x1]
    r, g, b = p[..., 0], p[..., 1], p[..., 2]
    m = ((r - b) > 45) & (r > 90)  # yellow body
    m = Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(0.8))
    return p, np.asarray(m).astype(np.float32) / 255


def remove_pawn(img):
    """Fill the pawn's box (pawn + its shadow) with board: per column, blend the light from the row above the box
    to the row below it, and add the grain of the board right above."""
    x0, y0, x1, y1 = FILL_BOX; h = y1 - y0
    top = RAW[y0 - 4:y0, x0:x1].mean(axis=0); bot = RAW[y1:y1 + 4, x0:x1].mean(axis=0)
    t = np.linspace(0, 1, h)[:, None, None]
    base = top[None] * (1 - t) + bot[None] * t
    src = RAW[y0 - h:y0, x0:x1]
    blur = np.asarray(Image.fromarray(src.astype(np.uint8)).filter(ImageFilter.GaussianBlur(5))).astype(np.float32)
    fill = base + (src - blur)
    img[y0:y1, x0:x1] = fill
    return img


def put_pawn(img, base, glow=None):
    p, m = pawn_cutout(); x0, y0, x1, y1 = PAWN_BOX
    bx, by = base; dx, dy = bx - PAWN_BASE[0], by - PAWN_BASE[1]
    # soft shadow, light from the top left -> shadow falls down-right
    sh = Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(6))
    sh = np.asarray(sh).astype(np.float32) / 255 * 0.45
    sx, sy = x0 + dx + 7, y0 + dy + 5
    img[sy:sy + sh.shape[0], sx:sx + sh.shape[1]] *= (1 - sh[..., None])
    tx, ty = x0 + dx, y0 + dy
    img[ty:ty + p.shape[0], tx:tx + p.shape[1]] = img[ty:ty + p.shape[0], tx:tx + p.shape[1]] * (1 - m[..., None]) + p * m[..., None]
    return img


def light(img, cx, cy, rgb, radius, strength):
    yy, xx = np.mgrid[0:H, 0:W]
    d = np.sqrt((xx - cx) ** 2 + ((yy - cy) * 1.25) ** 2)
    a = np.exp(-(d / radius) ** 2) * strength
    img += a[..., None] * np.array(rgb, np.float32)[None, None, :]
    return img


def lamp_red(img, name):
    cx, cy, r = LAMPS[name]
    yy, xx = np.mgrid[0:H, 0:W]
    d = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2)
    head = np.clip((r + 1.5 - d) / 2.5, 0, 1)
    lum = img.mean(axis=2, keepdims=True) / 200
    red = np.concatenate([np.clip(150 + 140 * lum, 0, 255), 40 + 60 * lum, 30 + 40 * lum], axis=2)
    img = img * (1 - head[..., None]) + red * head[..., None]
    img = light(img, cx, cy, (255, 40, 25), r * 2.2, 0.55)   # bloom around the head
    img = light(img, cx, cy + r * 1.5, (255, 50, 30), r * 6, 0.22)  # red light on the board
    return img


def save(img, name):
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).crop((CROP_X, 0, CROP_X + 864, H))
    im.save(OUT / f"{name}_916.png"); print("saved", name)


if __name__ == "__main__":
    save(RAW.copy(), "s0")
    # S1: dead end 1, pawn stands just behind the low-left lamp, lamp red
    s1 = put_pawn(remove_pawn(RAW.copy()), (300, 912))
    save(lamp_red(s1, "low_left"), "s1")
