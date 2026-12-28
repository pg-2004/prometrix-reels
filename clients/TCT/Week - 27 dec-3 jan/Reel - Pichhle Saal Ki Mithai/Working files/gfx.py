"""Small drawing helpers (from the Nuskhe / Patients Ke Sawaal reels' pic_hook.py)."""
from PIL import Image, ImageFont
W, H = 1080, 1920
INK = (26, 26, 24); TEAL = (23, 133, 126); CORAL = (226, 86, 63)
def font(name, px): return ImageFont.truetype("C:/Windows/Fonts/" + name, px)


def pop(t, t0, dur=0.28):
    """0 before t0, a small overshoot (ease-out-back), then 1"""
    if t < t0: return 0.0
    u = (t - t0) / dur
    if u >= 1: return 1.0
    c1 = 1.70158; c3 = c1 + 1
    return max(0.0, 1 + c3 * (u - 1) ** 3 + c1 * (u - 1) ** 2)


def ease_in(t, t0, dur=0.25): return 0.0 if t < t0 else min(1.0, (t - t0) / dur)


def place(canvas, img, cx, cy, scale=1.0, alpha=1.0):
    if scale <= 0.01 or alpha <= 0.01: return
    im = img.resize((max(1, int(img.width * scale)), max(1, int(img.height * scale))), Image.LANCZOS) if abs(scale - 1) > 1e-3 else img
    if alpha < 1: a = im.getchannel("A").point(lambda v: int(v * alpha)); im = im.copy(); im.putalpha(a)
    canvas.alpha_composite(im, (int(cx * W - im.width / 2), int(cy * H - im.height / 2)))
