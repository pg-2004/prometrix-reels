"""Graphics for the hook of the TCT "Nuskhe: Kaam ya Nuksaan?" reel, drawn exactly (no AI text): the TCT logo, three line-drawn
nuskhe with "?" (rose-water bottle, clove, salt bowl), Dr. Tara's face badge, KAAM / ya / NUKSAAN with a drawn tick and cross,
and ink + teal subtitles on the paper. Times come from the hook clip's forced alignment (out/hook_words.json).
  python pic_hook.py frames      -> out/hook_ov/%04d.png (RGBA, 1080x1920, 30 fps, 10.0 s)
  python pic_hook.py still <t>   -> qc/hook_still_<t>.png (graphics over the clip frame at t)"""
import math, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from cast_paths import FFMPEG

HERE = Path(__file__).parent; OUT = HERE / "out"; W, H = 1080, 1920; FPS = 30; DUR = 10.0
INK = (26, 26, 24); TEAL = (23, 133, 126); CORAL = (226, 86, 63); GREEN = (46, 125, 79); RED = (192, 57, 43)
F = "C:/Windows/Fonts/"
def font(name, px): return ImageFont.truetype(F + name, px)

# ---- timings (seconds, from forced alignment) ----
ICONS_AT = (1.06, 1.88, 2.48); ICONS_OUT = 5.15
TARA_AT, TARA_OUT = 5.44, 7.00
KAAM_AT, YA_AT, NUK_AT = 7.72, 8.72, 8.88
SUBS = [  # start, end, Hinglish (ink), English (teal)
    (1.00, 3.40, "Kya aapko bhi nuskhon pe doubt hota hai?", "Do you also have doubts about home remedies?"),
    (3.85, 5.42, "Chalo, The Caring Touch Clinic mein", "Come, at The Caring Touch Clinic,"),
    (5.42, 7.12, "Dr. Tara ke saath samajhte hain…", "let's find out with Dr. Tara…"),
    (7.16, 10.0, "…ki nuskhe kaam karte hain, ya nuksaan.", "…whether home remedies work, or do harm."),
]


def pop(t, t0, dur=0.28):
    """Scale for a pop-in: 0 before t0, a small overshoot (ease-out-back), then 1."""
    if t < t0: return 0.0
    u = (t - t0) / dur
    if u >= 1: return 1.0
    c1 = 1.70158; c3 = c1 + 1
    return max(0.0, 1 + c3 * (u - 1) ** 3 + c1 * (u - 1) ** 2)


def ease_in(t, t0, dur=0.25):
    return 0.0 if t < t0 else min(1.0, (t - t0) / dur)


# ---- drawn icons (2x supersampled) ----
def _tile(): return Image.new("RGBA", (600, 600), (0, 0, 0, 0))


def qmark(d, x, y, col=CORAL):
    d.text((x, y), "?", font=font("georgiab.ttf", 150), fill=col, anchor="mm")


def icon_rosewater(q=True):
    im = _tile(); d = ImageDraw.Draw(im); lw = 12
    d.rounded_rectangle((175, 250, 405, 540), 50, fill=(248, 214, 218), outline=INK, width=lw)        # body
    d.rectangle((245, 170, 335, 255), fill=(252, 236, 238), outline=INK, width=lw)                     # neck
    d.rounded_rectangle((228, 105, 352, 178), 18, fill=TEAL, outline=INK, width=lw)                   # cap
    for dx, dy in ((-34, 0), (34, 0), (0, -32), (0, 30), (0, 0)):                                     # a little rose on the body
        d.ellipse((290 + dx - 34, 395 + dy - 34, 290 + dx + 34, 395 + dy + 34), fill=CORAL, outline=INK, width=7)
    d.line((290, 440, 290, 500), fill=GREEN, width=10); d.ellipse((292, 455, 340, 480), fill=GREEN)
    if q: qmark(d, 470, 160)
    return im


def icon_clove(q=True):
    im = _tile(); d = ImageDraw.Draw(im); brown = (122, 74, 43)
    d.polygon([(278, 230), (322, 230), (306, 540), (294, 540)], fill=brown, outline=INK)               # tapered stem
    d.line([(278, 230), (294, 540)], fill=INK, width=10); d.line([(322, 230), (306, 540)], fill=INK, width=10)
    for ang in (45, 135, 225, 315):                                                                    # four sepals
        a = math.radians(ang); cx, cy = 300 + 62 * math.cos(a), 205 + 62 * math.sin(a)
        d.ellipse((cx - 46, cy - 46, cx + 46, cy + 46), fill=brown, outline=INK, width=10)
    d.ellipse((248, 153, 352, 257), fill=(150, 96, 58), outline=INK, width=10)                          # bud
    if q: qmark(d, 470, 160)
    return im


def icon_salt(q=True):
    im = _tile(); d = ImageDraw.Draw(im)
    d.pieslice((110, 230, 490, 470), 0, 180, fill=(255, 255, 255), outline=INK, width=12)              # bowl
    d.line((110, 350, 490, 350), fill=INK, width=12)
    d.chord((150, 250, 450, 420), 180, 360, fill=(250, 250, 250), outline=INK, width=10)               # mound of salt
    for x, y in ((210, 315), (260, 290), (300, 275), (345, 292), (385, 318), (240, 330), (330, 320), (290, 305)):
        d.rectangle((x - 7, y - 7, x + 7, y + 7), fill=(190, 190, 190))
    for x, y in ((270, 175), (320, 150), (300, 205)):                                                   # grains falling (a pinch)
        d.rectangle((x - 8, y - 8, x + 8, y + 8), fill=(170, 170, 170), outline=INK, width=3)
    if q: qmark(d, 470, 160)
    return im


def tara_badge():
    src = Image.open(HERE / "source" / "Dr. Tara.jpeg").convert("RGB")
    c = src.crop((384 - 98, 141 - 98, 384 + 98, 141 + 98)).resize((520, 520), Image.LANCZOS)
    im = _tile(); m = Image.new("L", (520, 520), 0); ImageDraw.Draw(m).ellipse((0, 0, 519, 519), fill=255)
    im.paste(c, (40, 40), m); ImageDraw.Draw(im).ellipse((34, 34, 566, 566), outline=TEAL, width=16)
    return im


def tick(d, cx, cy, s, col):
    d.line([(cx - s, cy), (cx - s * 0.3, cy + s * 0.7), (cx + s, cy - s * 0.8)], fill=col, width=int(s * 0.32), joint="curve")


def cross(d, cx, cy, s, col):
    w = int(s * 0.32); d.line([(cx - s, cy - s), (cx + s, cy + s)], fill=col, width=w); d.line([(cx - s, cy + s), (cx + s, cy - s)], fill=col, width=w)


def word_img(text, col, mark):
    f = font("georgiab.ttf", 118); tw = int(f.getlength(text)); im = Image.new("RGBA", (tw + 150, 170), (0, 0, 0, 0))
    d = ImageDraw.Draw(im); d.text((0, 85), text, font=f, fill=col, anchor="lm")
    (tick if mark == "tick" else cross)(d, tw + 80, 82, 38, col); return im


ICONS = [icon_rosewater().resize((360, 360), Image.LANCZOS), icon_clove().resize((360, 360), Image.LANCZOS),
         icon_salt().resize((360, 360), Image.LANCZOS)]
ICON_POS = [(0.20, 0.31), (0.50, 0.26), (0.80, 0.31)]
TARA = tara_badge().resize((330, 330), Image.LANCZOS)
KAAM = word_img("KAAM", GREEN, "tick"); NUK = word_img("NUKSAAN", RED, "cross")
YA = Image.new("RGBA", (160, 110), (0, 0, 0, 0)); ImageDraw.Draw(YA).text((80, 55), "ya", font=font("georgiai.ttf", 80), fill=INK, anchor="mm")
LOGO = Image.open(HERE / "brand" / "logo.png").convert("RGBA"); LOGO = LOGO.resize((int(W * 0.26), int(W * 0.26 * LOGO.height / LOGO.width)), Image.LANCZOS)


def place(canvas, img, cx, cy, scale=1.0, alpha=1.0):
    if scale <= 0.01 or alpha <= 0.01: return
    im = img.resize((max(1, int(img.width * scale)), max(1, int(img.height * scale))), Image.LANCZOS) if abs(scale - 1) > 1e-3 else img
    if alpha < 1: a = im.getchannel("A").point(lambda v: int(v * alpha)); im = im.copy(); im.putalpha(a)
    canvas.alpha_composite(im, (int(cx * W - im.width / 2), int(cy * H - im.height / 2)))


def wrap(text, f, maxw):
    """One line if it fits, else two lines split as evenly as possible."""
    if f.getlength(text) <= maxw: return [text]
    w_ = text.split(); best = None
    for i in range(1, len(w_)):
        a, b = " ".join(w_[:i]), " ".join(w_[i:]); m = max(f.getlength(a), f.getlength(b))
        if best is None or m < best[0]: best = (m, [a, b])
    return best[1]


def subs(canvas, t):
    for t0, t1, hi, en in SUBS:
        if not (t0 <= t < t1): continue
        a = min(1.0, (t - t0) / 0.12, (t1 - t) / 0.12)
        fh, fe = font("timesbd.ttf", 64), font("times.ttf", 46)
        lh, le = wrap(hi, fh, 1000), wrap(en, fe, 1000)
        y = 0.955 * H - len(lh) * 74 - len(le) * 54
        d = ImageDraw.Draw(canvas)
        for ln in lh: d.text((W / 2, y), ln, font=fh, fill=INK + (int(255 * a),), anchor="ma"); y += 74
        for ln in le: d.text((W / 2, y), ln, font=fe, fill=TEAL + (int(255 * a),), anchor="ma"); y += 54


BAKE = True   # False: leave the logo and subtitles to the CAST timeline (the full reel)


def frame(t):
    c = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    if BAKE: c.alpha_composite(LOGO, ((W - LOGO.width) // 2, int(0.03 * H)))
    out = 1 - ease_in(t, ICONS_OUT)
    for k, (img, (x, y), t0) in enumerate(zip(ICONS, ICON_POS, ICONS_AT)):
        s = pop(t, t0); bob = 0.004 * math.sin(2 * math.pi * 0.7 * (t - t0) + k)
        place(c, img, x, y + (bob if t > t0 + 0.3 else 0), s * (0.85 + 0.15 * out), ease_in(t, t0, 0.12) * out)
    place(c, TARA, 0.5, 0.30, pop(t, TARA_AT), ease_in(t, TARA_AT, 0.12) * (1 - ease_in(t, TARA_OUT, 0.2)))
    place(c, KAAM, 0.5, 0.22, pop(t, KAAM_AT), ease_in(t, KAAM_AT, 0.1))
    place(c, YA, 0.5, 0.295, pop(t, YA_AT, 0.2), ease_in(t, YA_AT, 0.1))
    place(c, NUK, 0.5, 0.37, pop(t, NUK_AT), ease_in(t, NUK_AT, 0.1))
    if BAKE: subs(c, t)
    return c


if __name__ == "__main__":
    if sys.argv[1] == "frames":
        d = OUT / "hook_ov"; d.mkdir(parents=True, exist_ok=True)
        for i in range(int(DUR * FPS)): frame(i / FPS).save(d / f"{i:04d}.png", compress_level=1)
        print("frames", int(DUR * FPS))
    else:
        t = float(sys.argv[2]); (HERE / "qc").mkdir(exist_ok=True)
        raw = subprocess.run([FFMPEG, "-v", "error", "-ss", str(t), "-i", str(OUT / "hook.mp4"), "-frames:v", "1", "-vf", f"scale={W}:{H}",
                              "-f", "rawvideo", "-pix_fmt", "rgba", "-"], capture_output=True, check=True).stdout
        bg = Image.frombytes("RGBA", (W, H), raw); bg.alpha_composite(frame(t)); bg.convert("RGB").save(HERE / "qc" / f"hook_still_{t}.png")
        print("still", t)
