"""Axiona Consultancy "Workforce Partner" reel: free local prep (no paid generation).
  1. Cuts the logo out of its navy background (alpha unmix against a fitted background gradient):
     brand/logo_alpha.png (full lockup), brand/mark_alpha.png (the A + figure + star), brand/wordmark_alpha.png
  2. Renders style frames for the plan (1080x1920): qc/style_*.jpg
     python prep.py
"""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from cast_paths import FONTS

HERE = Path(__file__).parent; SRC = HERE / "source"; BRAND = HERE / "brand"; QC = HERE / "qc"
BRAND.mkdir(exist_ok=True); QC.mkdir(exist_ok=True)
W, H = 1080, 1920
NAVY_D = np.array([0, 14, 40], np.float32)      # deepest navy (edges)
NAVY = np.array([0, 23, 64], np.float32)        # logo background, sampled #001740
NAVY_L = np.array([4, 34, 86], np.float32)      # lit centre
GOLD = (238, 181, 52)                           # sampled #EEB534
GOLD_D = (184, 134, 30)
IVORY = (246, 240, 226)
SERIF = str(FONTS / "CastSerif-Regular.ttf"); SERIF_B = str(FONTS / "CastSerif-Bold.ttf"); SERIF_I = str(FONTS / "CastSerif-Italic.ttf")


# ---------- 1. logo cut-out ----------
def cut_logo():
    im = np.asarray(Image.open(SRC / "axiona_consultancy_logo.jpg").convert("RGB"), np.float32)
    h, w, _ = im.shape
    yy, xx = np.mgrid[0:h, 0:w]; xs, ys = xx / w, yy / h
    # background = dark, blue-dominant pixels; fit a 2nd-order surface per channel
    bgmask = (im.max(2) < 95) & (im[..., 2] >= im[..., 0])
    A = np.stack([np.ones_like(xs), xs, ys, xs * ys, xs ** 2, ys ** 2], -1)
    bg = np.zeros_like(im)
    for c in range(3):
        coef, *_ = np.linalg.lstsq(A[bgmask], im[..., c][bgmask], rcond=None)
        bg[..., c] = A @ coef
    d = im - bg
    alpha = np.clip((d / np.maximum(255 - bg, 1)).max(2), 0, 1)
    alpha = np.clip((alpha - 0.06) / 0.94, 0, 1)                      # kill JPEG noise in the background
    # keep only soft edges that touch real logo strokes (removes gradient residue far from the artwork)
    strong = Image.fromarray(((alpha > 0.3) * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(9))
    alpha = alpha * (np.asarray(strong, np.float32) / 255)
    fg = np.clip(bg + d / np.maximum(alpha, 1e-3)[..., None], 0, 255)
    rgba = np.dstack([fg, alpha * 255]).astype(np.uint8)
    full = Image.fromarray(rgba, "RGBA")
    full.crop(full.getbbox()).save(BRAND / "logo_alpha.png")
    mark = full.crop((80, 230, 580, 650)); mark.crop(mark.getbbox()).save(BRAND / "mark_alpha.png")
    word = full.crop((660, 330, 1500, 640)); word.crop(word.getbbox()).save(BRAND / "wordmark_alpha.png")
    print("logo cut:", full.getbbox(), "alpha mean", round(float(alpha.mean()), 3))


# ---------- drawing helpers ----------
def navy_bg():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt(((xx - W / 2) / (W * 0.75)) ** 2 + ((yy - H * 0.42) / (H * 0.6)) ** 2)
    k = np.clip(r, 0, 1)[..., None]
    img = NAVY_L * (1 - k) + NAVY_D * k
    img += np.random.default_rng(1).normal(0, 1.2, img.shape)       # tiny grain, no banding
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), "RGB")


def gold_text(base, xy, text, font, anchor="mm", spacing=0):
    """Gold-foil text: vertical gold gradient through the glyphs plus a faint glow."""
    layer = Image.new("L", base.size, 0); d = ImageDraw.Draw(layer)
    if spacing:
        draw_spaced(d, xy, text, font, spacing, 255, anchor)
    else:
        d.text(xy, text, font=font, fill=255, anchor=anchor)
    bb = layer.getbbox()
    if not bb: return
    grad = Image.new("RGB", base.size, GOLD); gd = ImageDraw.Draw(grad)
    for y in range(bb[1], bb[3] + 1):
        f = (y - bb[1]) / max(1, bb[3] - bb[1])
        t = 1 - abs(f - 0.38) / 0.62                                  # bright band a little above the middle
        c = tuple(int(GOLD_D[i] + (min(255, GOLD[i] + 25) - GOLD_D[i]) * t) for i in range(3))
        gd.line([(bb[0], y), (bb[2], y)], fill=c)
    glow = layer.filter(ImageFilter.GaussianBlur(14)).point(lambda v: v * 0.35)
    base.paste(Image.new("RGB", base.size, GOLD), (0, 0), glow)
    base.paste(grad, (0, 0), layer)


def draw_spaced(d, xy, text, font, spacing, fill, anchor="mm"):
    widths = [font.getlength(ch) for ch in text]; total = sum(widths) + spacing * (len(text) - 1)
    x = xy[0] - total / 2 if anchor[0] == "m" else xy[0]
    for ch, wch in zip(text, widths):
        d.text((x, xy[1]), ch, font=font, fill=fill, anchor="l" + anchor[1]); x += wch + spacing


def text(base, xy, s, font, fill=(255, 255, 255), anchor="mm", shadow=True):
    if shadow:
        sh = Image.new("L", base.size, 0); ImageDraw.Draw(sh).text((xy[0], xy[1] + 4), s, font=font, fill=200, anchor=anchor)
        base.paste(Image.new("RGB", base.size, (0, 0, 0)), (0, 0), sh.filter(ImageFilter.GaussianBlur(10)).point(lambda v: v * 0.6))
    ImageDraw.Draw(base).text(xy, s, font=font, fill=fill, anchor=anchor)


def gold_rule(base, y, x0, x1, width=2, diamond=False):
    d = ImageDraw.Draw(base)
    for x in range(x0, x1):                                          # fades out at both ends
        f = min(x - x0, x1 - x) / ((x1 - x0) * 0.35); a = min(1, f)
        c = tuple(int(NAVY[i] * (1 - a) + GOLD[i] * a) for i in range(3))
        d.line([(x, y), (x, y + width - 1)], fill=c)
    if diamond:
        cx = (x0 + x1) // 2; s = 9
        d.polygon([(cx, y - s), (cx + s, y + 1), (cx, y + s + 2), (cx - s, y + 1)], fill=(4, 34, 86), outline=GOLD)


def paste_logo(base, name, cx, cy, width):
    lg = Image.open(BRAND / name); s = width / lg.width
    lg = lg.resize((int(lg.width * s), int(lg.height * s)), Image.LANCZOS)
    base.paste(lg, (int(cx - lg.width / 2), int(cy - lg.height / 2)), lg)


def corner_badge(base):
    paste_logo(base, "logo_alpha.png", 70 + 190, 120, 380)              # top-left, ~0.35 wide


def bottom_shade(base, start=0.70, strength=0.85):
    a = np.zeros((H, W), np.float32); y0 = int(H * start)
    a[y0:] = np.linspace(0, strength, H - y0)[:, None]
    base.paste(Image.fromarray(NAVY_D.astype(np.uint8).reshape(1, 1, 3).repeat(H, 0).repeat(W, 1)), (0, 0),
               Image.fromarray((a * 255).astype(np.uint8)))


def gold_frame(base, inset=46):
    d = ImageDraw.Draw(base)
    d.rectangle([inset, inset, W - inset, H - inset], outline=GOLD_D, width=2)
    d.rectangle([inset + 10, inset + 10, W - inset - 10, H - inset - 10], outline=(110, 84, 30), width=1)


# ---------- 2. style frames ----------
def style_hook_card():
    """Where the pains land: one word per beat, over the stalled clockwork (here on plain navy as a stand-in)."""
    im = navy_bg()
    text(im, (W / 2, H * 0.47), "[ AI clockwork shot ]", ImageFont.truetype(SERIF_I, 46), fill=(120, 140, 175), shadow=False)
    text(im, (W / 2, H * 0.52), "one gold gear missing · the mechanism stalls", ImageFont.truetype(SERIF_I, 34), fill=(120, 140, 175), shadow=False)
    bottom_shade(im)
    text(im, (W / 2, H * 0.875), "One empty shift.", ImageFont.truetype(SERIF, 92))
    text(im, (W / 2, H * 0.93), "The whole operation slows.", ImageFont.truetype(SERIF, 72), fill=GOLD)
    im.save(QC / "style_1_hook.jpg", quality=92)


def style_services():
    im = navy_bg(); gold_frame(im)
    paste_logo(im, "mark_alpha.png", W / 2, 300, 300)
    gold_text(im, (W / 2, 520), "END-TO-END WORKFORCE SUPPORT", ImageFont.truetype(SERIF, 40), spacing=5)
    gold_rule(im, 572, 240, 840, diamond=True)
    items = ["Manpower deployment & staffing", "Recruitment & replacement hiring", "Contractual workforce management",
             "Attendance & payroll coordination", "Documentation & onboarding", "Statutory compliance support"]
    nums = ["I", "II", "III", "IV", "V", "VI"]
    fn = ImageFont.truetype(SERIF, 50); fr = ImageFont.truetype(SERIF_B, 44)
    y = 700
    for n, it in zip(nums, items):
        gold_text(im, (150, y), n, fr, anchor="lm")
        text(im, (250, y), it, fn, anchor="lm", shadow=False)
        ImageDraw.Draw(im).line([(250, y + 52), (930, y + 52)], fill=(30, 58, 110), width=1)
        y += 150
    im.save(QC / "style_2_services.jpg", quality=92)


def style_expert():
    ph = Image.open(SRC / "expert_photo_clean.png").convert("RGB")           # 960x1280; 9:16 crop x 120..840
    ph = ph.crop((120, 0, 840, 1280)).resize((W, H), Image.LANCZOS)
    a = np.asarray(ph, np.float32) / 255
    # royal grade: warm highlights, navy-lifted shadows, gentle vignette
    lum = a.mean(2, keepdims=True)
    a = a * 0.92 + 0.08 * (lum * np.array([1.06, 0.98, 0.86]))
    shadows = np.clip(1 - lum * 2.2, 0, 1); a = a * (1 - 0.18 * shadows) + (NAVY_L / 255) * 0.18 * shadows
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    v = np.clip(np.sqrt(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H * 0.38) / (H * 0.62)) ** 2) - 0.45, 0, 1)[..., None]
    a = a * (1 - 0.75 * v) + (NAVY_D / 255) * 0.75 * v
    im = Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))
    bottom_shade(im, 0.66, 0.92); corner_badge(im)
    gold_text(im, (W / 2, H * 0.818), "YOUR DEDICATED EXPERT", ImageFont.truetype(SERIF, 34), spacing=6)
    text(im, (W / 2, H * 0.875), "One expert.", ImageFont.truetype(SERIF, 96))
    text(im, (W / 2, H * 0.935), "Start to finish.", ImageFont.truetype(SERIF, 80), fill=GOLD)
    im.save(QC / "style_3_expert.jpg", quality=92)


def style_promise():
    im = navy_bg()
    paste_logo(im, "mark_alpha.png", W / 2, 640, 260)
    text(im, (W / 2, H * 0.47), "Organised workforce.", ImageFont.truetype(SERIF, 88), shadow=False)
    text(im, (W / 2, H * 0.53), "Continuous operations.", ImageFont.truetype(SERIF, 88), shadow=False)
    gold_rule(im, int(H * 0.585), 300, 780, diamond=True)
    gold_text(im, (W / 2, H * 0.635), "At a cost that works for you.", ImageFont.truetype(SERIF_I, 62))
    im.save(QC / "style_4_promise.jpg", quality=92)


def style_endcard():
    im = navy_bg(); gold_frame(im)
    paste_logo(im, "logo_alpha.png", W / 2, H * 0.36, 900)
    text(im, (W / 2, H * 0.55), "Ongoing manpower needs?", ImageFont.truetype(SERIF, 70), shadow=False)
    d = ImageDraw.Draw(im); bw, bh, by = 600, 130, int(H * 0.80)
    d.rounded_rectangle([W / 2 - bw / 2, by - bh / 2, W / 2 + bw / 2, by + bh / 2], radius=65, fill=GOLD)
    d.text((W / 2, by), "Let's connect", font=ImageFont.truetype(SERIF_B, 64), fill=(0, 23, 64), anchor="mm")
    text(im, (W / 2, by + 125), "[ WhatsApp / phone / email to confirm ]", ImageFont.truetype(SERIF, 38), fill=(200, 205, 220), shadow=False)
    im.save(QC / "style_5_endcard.jpg", quality=92)


def sheet():
    names = ["style_1_hook", "style_2_services", "style_3_expert", "style_4_promise", "style_5_endcard"]
    tw, th = 360, 640; sh = Image.new("RGB", (tw * len(names) + 20 * (len(names) + 1), th + 40), (20, 20, 20))
    for i, n in enumerate(names):
        sh.paste(Image.open(QC / f"{n}.jpg").resize((tw, th), Image.LANCZOS), (20 + i * (tw + 20), 20))
    sh.save(QC / "style_sheet.jpg", quality=90)


if __name__ == "__main__":
    cut_logo()
    style_hook_card(); style_services(); style_expert(); style_promise(); style_endcard(); sheet()
    print("done:", sorted(p.name for p in QC.glob("style_*.jpg")))
