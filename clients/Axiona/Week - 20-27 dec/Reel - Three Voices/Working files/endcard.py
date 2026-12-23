"""Animated end card for the Axiona Consultancy reel (picture only; the CTA line, button and AI note are CAST text items).
Navy, gold double frame drawing in, the full logo rising and settling, a gold light sweeping across it.
  frame(t) -> uint8 (1920, 1080, 3) for t seconds into the card
  python endcard.py  -> qc/endcard_<t>.jpg previews"""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
import prep

W, H = 1080, 1920
LOGO_W = 640; LOGO_CY = H * 0.335
_C = {}


def _assets():
    if not _C:
        _C["bg"] = np.asarray(prep.navy_bg(), np.float32)
        fr = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(fr)
        d.rectangle([46, 46, W - 46, H - 46], outline=prep.GOLD_D + (255,), width=2)
        d.rectangle([56, 56, W - 56, H - 56], outline=(110, 84, 30, 255), width=1)
        _C["frame"] = np.asarray(fr, np.float32) / 255
        lg = Image.open(prep.BRAND / "badge_round.png"); s = LOGO_W / lg.width     # round AXIONA CONSULTING badge
        _C["logo"] = lg.resize((int(lg.width * s), int(lg.height * s)), Image.LANCZOS)
    return _C


def ease(x): x = min(1.0, max(0.0, x)); return 1 - (1 - x) ** 3


def frame(t):
    c = _assets(); img = c["bg"].copy()
    # frame lines draw in from the centre of each side (0.1-0.9 s)
    k = ease((t - 0.1) / 0.8); fr = c["frame"]
    if k > 0:
        mask = np.zeros((H, W), np.float32)
        hx, hy = int(W / 2 * k), int(H / 2 * k)
        mask[:, W // 2 - hx:W // 2 + hx] = 1; mask2 = np.zeros((H, W), np.float32); mask2[H // 2 - hy:H // 2 + hy, :] = 1
        a = fr[..., 3] * np.maximum(mask * (np.abs(np.arange(H) - H / 2) > H / 2 - 70)[:, None], mask2 * (np.abs(np.arange(W) - W / 2) > W / 2 - 70)[None, :])
        img = img * (1 - a[..., None]) + fr[..., :3] * 255 * a[..., None]
    # logo rises 30 px and fades in (0.15-0.95 s), then a gold sweep (1.0-1.8 s)
    p = ease((t - 0.15) / 0.8)
    if p > 0:
        lg = c["logo"]; sc = 0.94 + 0.06 * p
        l2 = lg.resize((int(lg.width * sc), int(lg.height * sc)), Image.LANCZOS)
        la = np.asarray(l2, np.float32) / 255; rgb = la[..., :3] * 255; al = la[..., 3] * p
        sw = (t - 1.0) / 0.8
        if 0 < sw < 1:
            xs = np.arange(l2.width)[None, :] / l2.width; ys = np.arange(l2.height)[:, None] / l2.height
            band = np.exp(-(((xs - (sw * 1.6 - 0.3)) + (ys - 0.5) * 0.35) / 0.07) ** 2)
            rgb = rgb + (255 - rgb) * (band * 0.65)[..., None]
        x0 = int(W / 2 - l2.width / 2); y0 = int(LOGO_CY - l2.height / 2 + 30 * (1 - p))
        sub = img[y0:y0 + l2.height, x0:x0 + l2.width]
        img[y0:y0 + l2.height, x0:x0 + l2.width] = sub * (1 - al[..., None]) + rgb * al[..., None]
    return np.clip(img, 0, 255).astype(np.uint8)


if __name__ == "__main__":
    for t in (0.3, 0.8, 1.4, 2.5):
        Image.fromarray(frame(t)).save(prep.QC / f"endcard_{t}.jpg", quality=88)
    print("ok")
