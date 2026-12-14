"""Cuts the client's packshots out of their near-white backgrounds (no AI, labels untouched).
  pwenv python cut.py   -> cut/<key>.png (tight, transparent) and brand/logo.png (transparent)"""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as ni
from scipy.spatial import ConvexHull
HERE = Path(__file__).parent; SRC = HERE.parents[2] / "Source images"
# key: (file, background threshold, seal radius that stops the fill leaking into white plastic, rows kept)
JOBS = {"multipurpose": ("spray_multipurpose_500ml.jpg", 247, 3), "tap": ("spray_tap_shower_200ml.jpg", 247, 3),
        "tiles": ("spray_tiles_500ml.jpg", 247, 3),
        "handwash": ("handwash_germ_guard_5L.jpg", 249, 2)}
# the floor-cleaner bottle, traced on floor_rose.jpg (same place in rose, lemon, tea tree and neem)
L = [(235,50),(235,108),(241,116),(236,140),(231,166),(222,184),(200,211),(170,251),(139,300),(109,351),(86,400),(68,450),(55,500),(46,540),(42,575),(41,985),(43,1035),(54,1075),(76,1106),(105,1122),(170,1131),(300,1135)]
R = [(470,1130),(520,1117),(546,1095),(560,1060),(567,1010),(568,985),(568,570),(565,530),(557,490),(545,442),(526,392),(500,337),(470,290),(440,247),(412,208),(390,183),(381,166),(377,140),(373,116),(376,108),(376,50),(365,45),(305,43),(246,45)]


def cut(path, thr, seal, out, rad=34):
    im = np.asarray(Image.open(path).convert("RGB")).astype(float); lo = im.min(2)
    fg = lo < thr
    fg = ni.binary_closing(np.pad(fg, 20), iterations=seal)[20:-20, 20:-20]           # bridge small gaps in the outline
    lab, _ = ni.label(~fg); edge = np.unique(np.r_[lab[0], lab[-1], lab[:, 0], lab[:, -1]])
    m = ~np.isin(lab, edge[edge > 0])
    lab, n = ni.label(m); sz = ni.sum(m, lab, range(1, n + 1)); m = lab == (1 + int(np.argmax(sz)))  # the bottle only
    m = ni.binary_opening(m, iterations=2); hole = ni.binary_fill_holes(m) & ~m
    lab, n = ni.label(hole)                                                             # keep only a real hole (the can's handle)
    for i in range(1, n + 1):
        if (lab == i).sum() < 4000: m |= lab == i
    # the floor shadow sticks out below the body: hold the body's width, with rounded bottom corners
    ys = np.where(m.any(1))[0]; h = ys.max() - ys.min(); ref = int(ys.max() - 0.10 * h); xs = np.where(m[ref])[0]; x0, x1 = xs.min(), xs.max()
    for y in range(ref, ys.max() + 1):
        run = np.where(m[y])[0]; k = max(0.0, (y - (ys.max() - rad)) / rad); ins = rad * (1 - np.sqrt(max(0.0, 1 - k * k)))
        m[y, :int(x0 + ins)] = False; m[y, int(x1 - ins) + 1:] = False
    m = ni.gaussian_filter(m.astype(float), 1.6) > 0.5                                  # smooth the stair-steps
    a = np.clip(ni.gaussian_filter(ni.binary_erosion(m, iterations=1).astype(float), 1.0), 0, 1)
    ys, xs = np.where(m); b = tuple(int(v) for v in (max(0, xs.min() - 4), max(0, ys.min() - 4), xs.max() + 5, ys.max() + 5))
    Image.fromarray(np.dstack([im, a * 255]).astype("uint8"), "RGBA").crop(b).save(out); print(out.name, b, round(m.mean(), 3))


def floor(k):
    im = Image.open(SRC / f"floor_{k}.jpg").convert("RGB"); z = 4
    m = Image.new("L", (im.width * z, im.height * z)); ImageDraw.Draw(m).polygon([((x + 380) * z, (y + 120) * z) for x, y in L + R], fill=255)
    m = m.filter(ImageFilter.GaussianBlur(7)).point(lambda v: 255 if v > 150 else 0).filter(ImageFilter.GaussianBlur(3)).resize(im.size, Image.LANCZOS)
    im.putalpha(m); im.crop((416, 158, 954, 1260)).save(HERE / "cut" / f"floor_{k}.png"); print("floor", k)


def base(k, lift, h):
    """Trims the leftover floor shadow: the body ends `lift` px above the cut's bottom, with a rounded base `h` px deep."""
    f = HERE / "cut" / f"{k}.png"; a = np.asarray(Image.open(f)).copy(); H = a.shape[0]; row = np.where(a[int(H * 0.93), :, 3] > 128)[0]; x0, x1 = row.min(), row.max()
    u = np.abs((np.arange(a.shape[1]) - (x0 + x1) / 2) / ((x1 - x0) / 2)).clip(0, 1); yb = (H - 5 - lift) - h * (1 - (1 - u ** 5) ** (1 / 3))
    yy = np.arange(H)[:, None]; keep = np.clip(yb[None] - yy + 0.5, 0, 1); a[..., 3] = (a[..., 3] * keep).astype("uint8")
    Image.fromarray(a).crop((0, 0, a.shape[1], H - 4 - lift)).save(f); print("base", k)


F = [(157,47),(165,41),(270,41),(277,47),(277,108),(300,118),(335,140),(358,165),(371,190),(372,215),(378,278),(388,285),(391,300),(391,470),(386,480),(376,486),(372,560),(369,600),(360,625),(335,643),(300,655),(265,657),(264,706),(256,713),
     (170,713),(162,706),(162,657),(130,655),(95,643),(70,625),(57,600),(55,560),(50,486),(38,480),(34,470),(34,300),(38,285),(47,278),(57,215),(57,190),(72,165),(95,140),(130,118),(157,108)]


def filt():
    im = Image.open(SRC / "from website" / "Shower_Filter_2.png").convert("RGB").crop((1060, 200, 1536, 1024)); z = 4
    m = Image.new("L", (im.width * z, im.height * z)); ImageDraw.Draw(m).polygon([(x * z, y * z) for x, y in F], fill=255)
    im.putalpha(m.filter(ImageFilter.GaussianBlur(5)).resize(im.size, Image.LANCZOS)); im.crop((30, 37, 396, 717)).save(HERE / "cut" / "filter.png"); print("filter")


def logo():
    """The site's logo is a flat RGB on white; make white transparent by un-mixing it."""
    im = np.asarray(Image.open(SRC / "from website" / "tocleanlogo_2.png").convert("RGB")).astype(float) / 255
    a = 1 - im.min(2); a[a < 0.02] = 0; aa = np.clip(a / 0.72, 0, 1)                    # both inks have one channel near 0-0.15
    rgb = np.where(aa[..., None] > 0, (im - (1 - aa[..., None])) / np.maximum(aa[..., None], 1e-3), 1).clip(0, 1)
    ys, xs = np.where(aa > 0.1); o = Image.fromarray((np.dstack([rgb, aa]) * 255).astype("uint8"), "RGBA")
    o = o.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)); o.thumbnail((1600, 1600)); o.save(HERE / "brand" / "logo.png"); print("logo", o.size)
    # the same logo with its oval filled white, for dark footage
    pts = np.argwhere(np.asarray(o)[..., 3] > 128)[:, ::-1]; hull = [tuple(map(float, pts[i])) for i in ConvexHull(pts).vertices]
    bg = Image.new("L", o.size); ImageDraw.Draw(bg).polygon(hull, fill=255)
    w = Image.new("RGBA", o.size, "white"); w.putalpha(bg.filter(ImageFilter.GaussianBlur(1))); w.alpha_composite(o); w.save(HERE / "brand" / "logo_oval.png")


for k, (f, t, s) in JOBS.items(): cut(SRC / f, t, s, HERE / "cut" / f"{k}.png")
for k, l, h in (("multipurpose", 8, 40), ("tiles", 22, 55), ("tap", 17, 50)): base(k, l, h)
filt()
for k in ("rose", "lemon", "tea_tree", "neem"): floor(k)
logo()
