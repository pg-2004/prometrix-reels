"""Animated text, logo and transitions for the Axiona Consultancy reel (baked into the picture: CAST text items can't animate).
Sizes match CAST's own text: font px = em * 1041 (Cast Serif), y = the text's vertical centre (measured on a CAST export).
Text effects (kw "fx"):
  rise    fade in and rise 22 px (default)        glow    pain words: scale 1.06 -> 1, a gold glow that fades
  num     Roman numeral pops, a gold rule draws    caps    small spaced caps revealed left to right
  sweep   a light band passes across the words     button  the gold CTA button pops in, then a sheen
All texts fade out over 0.2 s at their end. Transitions: wipe(a, b, p) = gold-edged diagonal wipe with a soft push."""
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from cast_paths import FONTS

W, H = 1080, 1920
EM_PX = 1041
FONT = {"regular": str(FONTS / "CastSerif-Regular.ttf"), "bold": str(FONTS / "CastSerif-Bold.ttf"), "italic": str(FONTS / "CastSerif-Italic.ttf")}
GOLD = np.array([238, 181, 52], np.float32); NAVY = (0, 23, 64)


def ease(x): x = min(1.0, max(0.0, x)); return 1 - (1 - x) ** 3
def ease_back(x):
    x = min(1.0, max(0.0, x)); c = 1.7; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2


def hexrgb(h): h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


@lru_cache(maxsize=None)
def sprite(text, em, colour, style="regular", spacing=0, shadow=True, button=False):
    """RGBA float sprite (premultiplied off), centred. Returns (rgb[h,w,3] 0..255, alpha[h,w] 0..1)."""
    size = max(8, int(round(em * EM_PX))); f = ImageFont.truetype(FONT[style], size)
    lines = text.split("\n"); lh = int(size * 1.18)
    widths = [sum(f.getlength(c) for c in ln) + spacing * max(0, len(ln) - 1) if spacing else f.getlength(ln) for ln in lines]
    pad = 60 if not button else 40
    tw = int(max(widths)); th = lh * len(lines)
    bw, bh = (tw + int(size * 1.6), int(size * 1.75)) if button else (tw, th)
    w, h = bw + 2 * pad, bh + 2 * pad
    ta = Image.new("L", (w, h), 0); d = ImageDraw.Draw(ta)
    asc, desc = f.getmetrics()
    for i, ln in enumerate(lines):
        x = (w - widths[i]) / 2; y = pad + (bh - th) / 2 + i * lh + (lh - (asc + desc)) / 2
        if spacing:
            for c in ln: d.text((x, y), c, font=f, fill=255); x += f.getlength(c) + spacing
        else: d.text((x, y), ln, font=f, fill=255)
    a_txt = np.asarray(ta, np.float32) / 255
    col = np.array(hexrgb(colour), np.float32)
    if button:
        bx = Image.new("L", (w, h), 0); ImageDraw.Draw(bx).rounded_rectangle([pad, pad, pad + bw, pad + bh], radius=bh // 2, fill=255)
        a_box = np.asarray(bx, np.float32) / 255
        sh = np.asarray(bx.filter(ImageFilter.GaussianBlur(16)), np.float32) / 255 * 0.45
        rgb = np.zeros((h, w, 3), np.float32) + GOLD
        rgb = rgb * (1 - a_txt[..., None]) + col * a_txt[..., None]
        alpha = np.maximum(a_box, sh * (1 - a_box))
        rgb = rgb * (a_box / np.maximum(alpha, 1e-4))[..., None]         # shadow is black
        return rgb, alpha
    if shadow:
        sh = np.asarray(ta.filter(ImageFilter.GaussianBlur(max(4, size // 12))), np.float32) / 255 * 0.65
        sh = np.roll(sh, 3, 0)
        alpha = a_txt + sh * (1 - a_txt)
        rgb = col * (a_txt / np.maximum(alpha, 1e-4))[..., None]
        return rgb, alpha
    return np.zeros((h, w, 3), np.float32) + col, a_txt


def paste(img, rgb, alpha, cx, cy, scale=1.0, opacity=1.0):
    if opacity <= 0.003: return
    if abs(scale - 1) > 0.003:
        h, w = alpha.shape; nw, nh = max(2, int(w * scale)), max(2, int(h * scale))
        rgb = np.stack([np.asarray(Image.fromarray(rgb[..., k]).resize((nw, nh), Image.BICUBIC)) for k in range(3)], -1)
        alpha = np.asarray(Image.fromarray(alpha).resize((nw, nh), Image.BICUBIC))
    h, w = alpha.shape; x0, y0 = int(round(cx - w / 2)), int(round(cy - h / 2))
    xa, ya, xb, yb = max(0, x0), max(0, y0), min(W, x0 + w), min(H, y0 + h)
    if xa >= xb or ya >= yb: return
    a = np.clip(alpha[ya - y0:yb - y0, xa - x0:xb - x0] * opacity, 0, 1)[..., None]
    img[ya:yb, xa:xb] = img[ya:yb, xa:xb] * (1 - a) + rgb[ya - y0:yb - y0, xa - x0:xb - x0] * a


def light_band(alpha, p, width=0.08, strength=0.75, tilt=0.35):
    """Per-pixel brightening factor for a light band at position p (0..1 across the sprite)."""
    h, w = alpha.shape; xs = np.arange(w)[None, :] / w; ys = np.arange(h)[:, None] / h
    return np.exp(-(((xs - (p * 1.5 - 0.25)) + (ys - 0.5) * tilt) / width) ** 2) * strength


def draw_text(img, t, item):
    text, a, b, y, em, colour, kw = item
    if not (a - 0.01 <= t < b): return
    u, v = t - a, b - t; fx = kw.get("fx", "rise")
    style = "italic" if kw.get("italic") else ("bold" if kw.get("bold") else "regular")
    rgb, al = sprite(text, em, colour, style, kw.get("spacing", 0), kw.get("shadow", True), fx == "button")
    out = min(1.0, v / 0.2); cx, cy = W * kw.get("x", 0.5), H * y
    if fx == "glow":
        k = ease(u / 0.4); g = np.exp(-u * 2.6)
        if g > 0.02:
            gl = np.asarray(Image.fromarray((al * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(18)), np.float32) / 255
            paste(img, np.zeros_like(rgb) + GOLD, gl, cx, cy, 1.06 - 0.06 * k, 0.9 * g * out)
        paste(img, rgb, al, cx, cy + 10 * (1 - k), 1.06 - 0.06 * k, k * out)
    elif fx == "num":
        k = ease_back(u / 0.45); paste(img, rgb, al, cx, cy, 0.6 + 0.4 * k, min(1, u / 0.2) * out)
        rl = ease((u - 0.1) / 0.5) * 70                                   # gold rule draws out from the centre, under the numeral
        if rl > 1:
            ry = int(cy + em * EM_PX * 0.55); x0, x1 = int(cx - rl), int(cx + rl)
            ramp = 1 - np.abs(np.linspace(-1, 1, x1 - x0)) ** 2
            seg = img[ry:ry + 2, x0:x1]; aa = (ramp * out)[None, :, None]
            img[ry:ry + 2, x0:x1] = seg * (1 - aa) + GOLD * aa
    elif fx == "caps":
        k = ease(u / 0.7); h, w = al.shape
        ramp = np.clip((np.arange(w)[None, :] / w - (k * 1.2 - 0.2)) / -0.2, 0, 1)
        paste(img, rgb, al * ramp, cx, cy, 1.0, out)
    elif fx == "sweep":
        k = ease(u / 0.4); p = (u - 0.35) / 0.9
        r2 = rgb if not (0 < p < 1) else rgb + (255 - rgb) * light_band(al, p)[..., None]
        paste(img, r2, al, cx, cy + 16 * (1 - k), 1.0, k * out)
    elif fx == "button":
        k = ease_back(u / 0.5); p = (u - 0.7) / 0.8
        r2 = rgb if not (0 < p < 1) else rgb + (255 - rgb) * light_band(al, p, 0.06, 0.55)[..., None]
        paste(img, r2, al, cx, cy, 0.82 + 0.18 * k, min(1, u / 0.25) * out)
    else:                                                                # rise
        k = ease(u / 0.45); paste(img, rgb, al, cx, cy + 22 * (1 - k), 1.0, min(1, u / 0.35) * out)


@lru_cache(maxsize=None)
def logo_sprite(path, width):
    lg = Image.open(path); s = width / lg.width; lg = lg.resize((int(lg.width * s), int(lg.height * s)), Image.LANCZOS)
    a = np.asarray(lg, np.float32); return a[..., :3].copy(), a[..., 3] / 255


def draw_logo(img, path, t, glint_at, opacity=1.0, cx=270, cy=130, width=432):
    rgb, al = logo_sprite(str(path), width)
    p = (t - glint_at) / 0.9
    if 0 < p < 1: rgb = rgb + (255 - rgb) * light_band(al, p, 0.07, 0.7)[..., None]
    paste(img, rgb, al, cx, cy, 1.0, opacity)


def wipe(a, b, p):
    """Gold-edged diagonal wipe from a to b (p 0..1), with a soft push (a grows 4 %, b settles from 104 %)."""
    def scaled(x, s):
        if abs(s - 1) < 0.002: return x
        w, h = int(W * s), int(H * s); big = np.asarray(Image.fromarray(np.clip(x, 0, 255).astype(np.uint8)).resize((w, h), Image.BILINEAR), np.float32)
        x0, y0 = (w - W) // 2, (h - H) // 2; return big[y0:y0 + H, x0:x0 + W]
    e = p * p * (3 - 2 * p)
    a2, b2 = scaled(a, 1 + 0.04 * e), scaled(b, 1.04 - 0.04 * e)
    ys = np.arange(H)[:, None]; xs = np.arange(W)[None, :]
    edge = -260 + e * (W + 520) + (ys - H / 2) * 0.27               # diagonal edge, moving left -> right
    d = xs - edge
    mb = np.clip(-d / 3 + 0.5, 0, 1)[..., None]                      # b shows left of the edge
    out = a2 * (1 - mb) + b2 * mb
    line = (np.exp(-(d / 2.2) ** 2) + 0.35 * np.exp(-(d / 18) ** 2))[..., None] * min(1, 4 * min(e, 1 - e) + 0.15)
    return out * (1 - np.clip(line, 0, 1)) + GOLD * np.clip(line, 0, 1)


# ---------- subtitles with highlighted main words ----------
@lru_cache(maxsize=None)
def word_sprite(text, em, colour, shadow=True):
    return sprite(text, em, colour, "regular", 0, shadow, False)


def draw_sub(img, t, ch):
    """ch = {"words": [(text, start, highlight)], "a", "b", "y", "em"}. The phrase rises in; each highlighted word turns gold
    with a small pop and a soft glow the moment it is spoken (white before that)."""
    a, b = ch["a"], ch["b"]
    if not (a <= t < b): return
    u, v = t - a, b - t; k = ease(u / 0.3); op = min(1.0, u / 0.22) * min(1.0, v / 0.18)
    em = ch["em"]; size = em * EM_PX; f = ImageFont.truetype(FONT["regular"], max(8, int(round(size))))
    space = size * 0.34; widths = [f.getlength(w) for w, _, _ in ch["words"]]          # a wider gap than a normal space, so a popping word never touches its neighbour
    # lay out on one line, or two if too wide (break at the most even point)
    maxw = W * 0.90; total = sum(widths) + space * (len(widths) - 1)
    lines = [list(range(len(widths)))]
    if total > maxw and len(widths) > 1:
        best = min(range(1, len(widths)), key=lambda i: abs(sum(widths[:i]) - sum(widths[i:])))
        lines = [list(range(best)), list(range(best, len(widths)))]
    lh = size * 1.22; y0 = H * ch["y"] - lh * (len(lines) - 1) / 2 + 18 * (1 - k)
    for li, idx in enumerate(lines):
        lw = sum(widths[i] for i in idx) + space * (len(idx) - 1); x = W / 2 - lw / 2; cy = y0 + li * lh
        for i in idx:
            text, ws, hl = ch["words"][i]; cx = x + widths[i] / 2
            lit = hl and t >= ws - 0.02
            if lit:
                p = (t - ws) / 0.28; pop = 1 + 0.09 * max(0.0, 1 - p) * (p > 0)
                g = float(np.exp(-max(0.0, t - ws) * 3.0))
                rgb, al = word_sprite(text, em, "#EEB534")
                if g > 0.03:
                    gl = np.asarray(Image.fromarray((al * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(14)), np.float32) / 255
                    paste(img, np.zeros_like(rgb) + GOLD, gl, cx, cy, pop, 0.8 * g * op)
                paste(img, rgb, al, cx, cy, pop, op)
            else:
                rgb, al = word_sprite(text, em, "#FFFFFF"); paste(img, rgb, al, cx, cy, 1.0, op)
            x += widths[i] + space
