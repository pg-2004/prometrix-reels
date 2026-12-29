"""Cut brand/creative_hands_logo.jpg into parts with transparency (white keyed out), for the logo-build animation.
Each pixel belongs to the first part that claims it, so the parts stacked give back the logo. The palette is filled in
(soft diffusion fill) behind the brush, pencils and hands so it looks whole before they land.
Writes stage/logo/<part>.png and stage/logo/parts.js (bbox in logo pixels, 1170x964).   python cut_logo.py"""
import json, numpy as np
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter
HERE = Path(__file__).parent
SRC = HERE.parents[2] / "brand" / "creative_hands_logo.jpg"
im = np.asarray(Image.open(SRC).convert("RGB")).astype(np.float32)
H, W, _ = im.shape
bg = np.median(np.concatenate([im[:20].reshape(-1, 3), im[-20:].reshape(-1, 3)]), axis=0)
a = np.clip(((bg - im) / np.maximum(bg, 1)).max(axis=2) * 1.25, 0, 1)
a[a < 0.06] = 0
a = np.clip((a - 0.06) / 0.94, 0, 1)
rgb = np.clip(np.where(a[..., None] > 0, (im - (1 - a[..., None]) * bg) / np.maximum(a[..., None], 1e-3), 0), 0, 255)

def mask(fn):
    m = Image.new("L", (W, H), 0); fn(ImageDraw.Draw(m)); return np.asarray(m) > 0
def poly(pts): return mask(lambda d: d.polygon(pts, fill=255))
def ell(cx, cy, rx, ry): return mask(lambda d: d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=255))
def box(x0, y0, x1, y1): return poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])

mx, mn = im.max(axis=2), im.min(axis=2)
beige = ((mx - mn) / np.maximum(mx, 1) < 0.42) & (mx > 175) & (im[..., 0] >= im[..., 2] + 12)   # palette wood colour
PAL = ell(598, 306, 220, 137)

BRUSH = poly([(476, 50), (498, 44), (526, 66), (546, 104), (548, 150), (562, 236), (608, 456), (596, 482), (586, 482), (576, 462), (520, 242), (500, 162), (484, 140), (474, 100)])
P_RED = poly([(594, 80), (600, 80), (617, 145), (613, 392), (596, 402), (586, 392), (576, 148)])
P_GRN = poly([(656, 108), (664, 108), (672, 180), (636, 392), (622, 418), (610, 404), (630, 180)])
P_BLU = poly([(703, 162), (712, 162), (712, 205), (670, 365), (640, 425), (626, 425), (640, 360), (678, 205)])
H_L = poly([(236, 276), (305, 276), (385, 318), (455, 368), (545, 398), (590, 450), (585, 552), (520, 548), (440, 505), (330, 465), (265, 385)])
H_R = poly([(596, 425), (680, 362), (780, 338), (838, 286), (932, 278), (928, 335), (884, 425), (822, 476), (705, 505), (612, 552), (592, 505)])
notpal = ~(beige & PAL)
Y, X = np.mgrid[0:H, 0:W]
ORDER = [   # first claim wins
 ("butterfly", box(282, 158, 412, 272) & ~PAL),
 ("brush", BRUSH), ("pencil_red", P_RED), ("pencil_green", P_GRN), ("pencil_blue", P_BLU),
 ("hand_left", (H_L & notpal) | (PAL & ~beige & (Y > 405) & (X < 592))), ("hand_right", (H_R & notpal) | (PAL & ~beige & (Y > 405) & (X >= 592))),
 ("palette", PAL),
 ("byline", box(392, 666, 765, 750)),
 ("splash_left", box(0, 0, 592, 505)),
 ("word_creative", box(165, 492, 617, 702)),
 ("word_hands", box(617, 505, 1010, 682)),
 ("swash", box(190, 682, 960, 900)),
 ("splash_left2", box(0, 0, 592, H)),
 ("splash_right", box(592, 0, W, H)),
]
taken = np.zeros((H, W), bool); claim = {}
for name, m in ORDER:
    m = m & ~taken & (a > 0); taken |= m; claim[name] = m
claim["splash_left"] |= claim.pop("splash_left2")

# palette fill: inside the palette ellipse, where brush/pencils/hands sit, diffuse the palette's own colours in
hole = PAL & ~claim["palette"] & np.logical_or.reduce([claim[k] for k in ("brush", "pencil_red", "pencil_green", "pencil_blue", "hand_left", "hand_right")])
hole = np.asarray(Image.fromarray((hole * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(5))) > 0
near = np.asarray(Image.fromarray((np.logical_or.reduce([claim[k] for k in ("brush", "pencil_red", "pencil_green", "pencil_blue")]) * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(11))) > 0
hole = (hole & PAL & ~claim["palette"]) | (near & claim["palette"] & ~beige)   # also the dark outline strips the tools left behind
solid = claim["palette"] & beige          # the palette is solid wood: opaque, original colour
sat = (mx - mn) / np.maximum(mx, 1)
rb = im[..., 0] - im[..., 2]
known = solid & (rb > 55) & (rb < 135) & (mx > 225) & (im[..., 1] > 195)   # true palette beige, about (250,228,162)
def blur(x, r):   # 3 box passes ~ gaussian, float-safe
    for _ in range(3):
        for ax in (0, 1):
            c = np.cumsum(np.pad(x, [(r + 1, r) if i == ax else (0, 0) for i in range(x.ndim)], mode="edge"), axis=ax)
            x = (np.take(c, range(2 * r + 1, c.shape[ax]), axis=ax) - np.take(c, range(0, c.shape[ax] - 2 * r - 1), axis=ax)) / (2 * r + 1)
    return x
fill = np.zeros_like(rgb); got = np.zeros((H, W), bool)
for r in (3, 6, 12, 24, 48, 96):
    num = np.dstack([blur(im[..., c] * known, r) for c in range(3)])
    den = blur(known.astype(np.float32), r)
    ok = (den > 0.02) & ~got
    fill[ok] = num[ok] / den[ok, None]; got |= ok
rng = np.random.default_rng(3)
fill = np.clip(fill + rng.normal(0, 3, fill.shape), 0, 255)
pal_rgb = np.where(hole[..., None], fill, np.where(solid[..., None], im, rgb))
pal_a = np.where(hole | solid, 1.0, a * claim["palette"])
pal_a = np.where(hole, 1.0, pal_a)
# soften the filled edge against the ellipse edge
edge = np.asarray(Image.fromarray((PAL * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.5))) / 255.0
pal_a = np.where(hole, np.minimum(1.0, edge * 1.0), pal_a)

parts = {}
out = HERE / "stage" / "logo"; out.mkdir(parents=True, exist_ok=True)
for name, m in claim.items():
    if name == "palette": A, C = pal_a, pal_rgb; m = m | hole
    else: A, C = a * m, rgb
    ys, xs = np.nonzero(m)
    if not len(xs): print("empty", name); continue
    x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
    Image.fromarray(np.dstack([C, A * 255])[y0:y1, x0:x1].astype(np.uint8)).save(out / f"{name}.png")
    parts[name] = [int(x0), int(y0), int(x1 - x0), int(y1 - y0)]
    print(name, parts[name])
(out / "parts.js").write_text("window.LOGO_PARTS = " + json.dumps(parts) + ";\nwindow.LOGO_SIZE = [%d, %d];\n" % (W, H))
c = Image.new("RGBA", (W, H), (246, 239, 226, 255))
for n in ["palette"] + [k for k in parts if k != "palette"]:
    x, y, w, h = parts[n]; c.alpha_composite(Image.open(out / f"{n}.png"), (x, y))
c.convert("RGB").save(HERE / "out" / "logo_check_cream.jpg", quality=90)
S = Image.new("RGBA", (1500, 1300), (230, 222, 205, 255)); d = ImageDraw.Draw(S); x = y = 10; rowh = 0
for n, (bx, by, w, h) in parts.items():
    if x + w > 1490: x = 10; y += rowh + 30; rowh = 0
    S.alpha_composite(Image.open(out / f"{n}.png"), (x, y)); d.text((x, y + h + 2), n, fill="black"); x += w + 20; rowh = max(rowh, h)
S.convert("RGB").save(HERE / "out" / "logo_parts_sheet.jpg", quality=85)
