"""Picture for the VIDYA opening sample (beats 1-4): split screen, 1080x1920, 30 fps, muted.
Upper half (0-960): the "show" window, drawn here frame by frame with PIL (render_upper).
Lower half (960-1920): Ananya. v3 (owner, 2 Jan): the hook is "Kya aap ek teacher ho... ya academy run karte ho?", a separate
5 s clip (out/h1.mp4, slight punch-in), then Take A (out/a2.mp4) from just before "Subah roll call". The cut lands where the
window changes from the hook words to the clock. Both are Omni 16:9 720p, cropped around her and scaled to 1080x960.
Every subtitle is a CAST text item (TEXTS, in sample time); the Prometrix logo is a CAST overlay.
  python pic.py frames         -> out/up/00000.png ...
  python pic.py still <t>      -> qc/still_<t>.jpg (upper + lower, for checking)
  python pic.py build          -> out/pic_sample.mp4"""
import math, random, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from cast_paths import FFMPEG, FONTS

HERE = Path(__file__).parent; OUT = HERE / "out"; UP = OUT / "up"
SRC = OUT / "a2.mp4"                 # Take A, the whole 22.04 s take (Clip 12 s + Extend); used from A0
HOOK = OUT / "h1.mp4"                # the new hook line (5.03 s)
H0, H1 = 0.70, 4.35                  # hook clip in/out (speech 0.86-3.77, then a small nod)
HOOK_LEN = round(H1 - H0, 3)         # 3.65 s
A0 = 4.15                            # Take A in-point, just before "Subah" (4.47)
DUR = round(HOOK_LEN + 22.0 - A0, 3) # 21.5 s
T0 = A0 - HOOK_LEN                   # sample t = clip time c - T0 once past the hook
def tA(c): return round(c - T0, 3)
FPS = 30
W, H = 1080, 960
CROP = "crop=810:720:235:0"          # her centred, full height (about 1.33x up to 1080x960)
CROP_H = "crop=738:656:271:0"        # the hook, 1.1x tighter (the framing change hides the cut)

# Speech in CLIP time (silencedetect on the take, checked by transcript)
HT = {"kya": 0.86, "teacher": 1.35, "academy": 2.45}   # hook words, in HOOK clip time
S = {"roll": 4.47, "parents": 5.97, "raat": 7.81, "paper": 9.74,
     "sting": 12.94, "sting_end": 14.37, "isiliye": 15.56, "vidya": 17.40, "aapki": 18.96, "end": 21.27}

F_SERIF_B = str(FONTS / "CastSerif-Bold.ttf"); F_SERIF_BI = str(FONTS / "CastSerif-BoldItalic.ttf")
F_SANS = str(FONTS / "Poppins-SemiBold.ttf")
_fc = {}
def font(p, s):
    k = (p, s)
    if k not in _fc: _fc[k] = ImageFont.truetype(p, s)
    return _fc[k]

LOGO = Image.open(HERE / "brand" / "vidya_logo_white.png").convert("RGB")


def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(x): x = clamp(x); return x * x * (3 - 2 * x)
def out_back(x, k=1.5): x = clamp(x) - 1; return 1 + x * x * ((k + 1) * x + k)
def lerp(a, b, t): return a + (b - a) * t
def mix(c1, c2, t): return tuple(int(lerp(a, b, t)) for a, b in zip(c1, c2))


def background(c):
    """Deep teal by day, navy by night (the pain), back to teal for the turn. Soft glow in the middle."""
    night = ease((c - S["roll"]) / (S["raat"] + 0.4 - S["roll"])) * (1 - ease((c - 14.4) / 1.1))
    top = mix((6, 58, 62), (5, 14, 34), night); bot = mix((16, 98, 98), (10, 30, 56), night)
    g = Image.new("RGB", (1, H))
    for y in range(H): g.putpixel((0, y), mix(top, bot, y / (H - 1)))
    img = g.resize((W, H))
    glow = Image.new("L", (W, H), 0); ImageDraw.Draw(glow).ellipse((140, 160, 940, 820), fill=70)
    glow = glow.filter(ImageFilter.GaussianBlur(160))
    img = Image.composite(Image.new("RGB", (W, H), mix((60, 170, 165), (50, 80, 140), night)), img, glow)
    if night > 0.05:                                                   # faint stars at night
        d = ImageDraw.Draw(img); rnd = random.Random(7)
        for _ in range(55):
            x, y, r = rnd.randrange(W), rnd.randrange(40, 900), rnd.choice((1, 1, 2))
            tw = 0.6 + 0.4 * math.sin(c * 2.3 + x)
            v = int(255 * night * tw * 0.55); base = mix(top, bot, y / H)
            d.ellipse((x - r, y - r, x + r, y + r), fill=mix(base, (255, 255, 255), v / 255))
    return img, night


def text_layer(img, txt, f, cx, cy, alpha, fill=(255, 255, 255), shadow=True):
    if alpha <= 0: return
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    tw = d.textlength(txt, font=f); x = cx - tw / 2
    if shadow:
        sh = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).text((x, cy + 5), txt, font=f, fill=(0, 0, 0, int(150 * alpha)), anchor="lm")
        lay = Image.alpha_composite(lay, sh.filter(ImageFilter.GaussianBlur(9)))
        d = ImageDraw.Draw(lay)
    d.text((x, cy), txt, font=f, fill=fill + (int(255 * alpha),), anchor="lm")
    img.paste(lay, (0, 0), lay)


def chip(txt, dot):
    f = font(F_SANS, 42); tw = int(ImageDraw.Draw(Image.new("RGB", (1, 1))).textlength(txt, font=f))
    w, h = tw + 120, 84
    im = Image.new("RGBA", (w + 40, h + 40), (0, 0, 0, 0))
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((24, 28, w + 20, h + 24), 42, fill=(0, 0, 0, 110))
    im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(10)))
    d = ImageDraw.Draw(im); d.rounded_rectangle((20, 20, w + 20, h + 20), 42, fill=(255, 255, 255, 255))
    d.ellipse((50, 20 + h / 2 - 11, 72, 20 + h / 2 + 11), fill=dot)
    d.text((92, 20 + h / 2), txt, font=f, fill=(16, 35, 58), anchor="lm")
    return im


CHIPS = [("Roll call", (42, 157, 159), S["roll"]), ("Parents ke phone", (240, 166, 40), S["parents"]),
         ("Question paper", (226, 74, 74), S["paper"])]
_chip_img = {}


def clock_time(c):
    """Hours on the day clock: 9:00 -> 19:00 -> 23:30, each jump a quick 0.5 s spin; racing during the sting."""
    keys = [(S["roll"], 9.0), (S["parents"], 19.0), (S["raat"], 23.5)]
    h = keys[0][1]
    for t, v in keys:
        if c >= t: h = v if c >= t + 0.5 else lerp(h, v, ease((c - t) / 0.5))
    if c > S["sting"]: h += (c - S["sting"]) * 5.0                          # time running out
    return h


def label(h):
    hh = int(h) % 24; mm = int(round((h - int(h)) * 60)) % 60
    return f"{(hh % 12) or 12}:{mm:02d} {'AM' if hh < 12 else 'PM'}"


def draw_clock(img, c, dx, alpha):
    if alpha <= 0: return
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    cx, cy, r = 540 + dx, 285, 118; a = int(255 * alpha)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(255, 255, 255, int(26 * alpha)), outline=(255, 255, 255, a), width=8)
    for k in range(12):
        ang = k * math.pi / 6; r1 = r - 18 if k % 3 else r - 30
        d.line((cx + r1 * math.sin(ang), cy - r1 * math.cos(ang), cx + (r - 10) * math.sin(ang), cy - (r - 10) * math.cos(ang)), fill=(255, 255, 255, a), width=5 if k % 3 == 0 else 3)
    h = clock_time(c); hang = (h % 12) / 12 * 2 * math.pi; mang = (h % 1) * 2 * math.pi
    d.line((cx, cy, cx + 58 * math.sin(hang), cy - 58 * math.cos(hang)), fill=(255, 255, 255, a), width=11)
    d.line((cx, cy, cx + 90 * math.sin(mang), cy - 90 * math.cos(mang)), fill=(255, 255, 255, a), width=7)
    d.ellipse((cx - 11, cy - 11, cx + 11, cy + 11), fill=(255, 212, 0, a))
    d.text((cx, cy + r + 52), label(h if c < S["sting"] else 23.5 + (c - S["sting"]) * 0.0), font=font(F_SANS, 52), fill=(255, 255, 255, a), anchor="mm")
    img.paste(lay, (0, 0), lay)


def draw_chips(img, c, dx, alpha):
    for i, (txt, dot, t) in enumerate(CHIPS):
        if c < t or alpha <= 0: continue
        if txt not in _chip_img: _chip_img[txt] = chip(txt, dot)
        im = _chip_img[txt]; p = clamp((c - t) / 0.35)
        x = 540 - im.width / 2 + (1 - out_back(p)) * 380 + dx; y = 520 + i * 104 - 20
        ang = 0.0
        if c > S["sting"]:                                              # the pile wobbles, tilts and sags
            q = ease((c - S["sting"]) / 1.2)
            ang = q * (-5, 7, -9)[i] + math.sin(c * 17 + i) * 1.6 * q
            x += math.sin(c * 21 + i * 2) * 6 * q; y += q * (12, 4, -6)[i]
        lay = im.rotate(ang, resample=Image.BICUBIC, expand=True) if ang else im
        if p < 1 or alpha < 1:
            lay = lay.copy(); a = lay.getchannel("A").point(lambda v: int(v * min(p * 1.4, 1) * alpha)); lay.putalpha(a)
        img.paste(lay, (int(x - (lay.width - im.width) / 2), int(y - (lay.height - im.height) / 2)), lay)


def draw_logo(img, c):
    p = clamp((c - (S["vidya"] - 0.55)) / 0.6)
    if p <= 0: return
    cw, ch = 780, 300; cx = 540; cy = 400 + (1 - out_back(p, 1.2)) * 70
    card = Image.new("RGBA", (cw + 80, ch + 80), (0, 0, 0, 0))
    sh = Image.new("RGBA", card.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((40, 56, cw + 40, ch + 56), 46, fill=(0, 0, 0, 120))
    card = Image.alpha_composite(card, sh.filter(ImageFilter.GaussianBlur(20)))
    face = Image.new("RGB", (cw, ch), (255, 255, 255))
    lg = LOGO.resize((640, int(LOGO.height * 640 / LOGO.width)), Image.LANCZOS); face.paste(lg, ((cw - lg.width) // 2, (ch - lg.height) // 2))
    q = (c - (S["vidya"] + 0.1)) / 0.7                                  # a soft light sweep across the card
    if 0 < q < 1:
        band = Image.new("L", (cw, ch), 0); bx = int(lerp(-300, cw + 300, ease(q)))
        ImageDraw.Draw(band).polygon([(bx - 60, 0), (bx + 30, 0), (bx - 60 + 30 - 160, ch), (bx - 150 - 160, ch)], fill=120)
        face = Image.composite(Image.new("RGB", (cw, ch), (255, 255, 255)), face, band.filter(ImageFilter.GaussianBlur(14)))
        face = Image.blend(face, face, 1)
    m = Image.new("L", (cw, ch), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, cw - 1, ch - 1), 46, fill=255)
    card.paste(face, (40, 40), m)
    a = card.getchannel("A").point(lambda v: int(v * min(1, p * 1.6))); card.putalpha(a)
    img.paste(card, (int(cx - card.width / 2), int(cy - card.height / 2)), card)
    text_layer(img, "by Prometrix", font(F_SANS, 44), 540, cy + ch / 2 + 62, ease((c - (S["vidya"] + 0.35)) / 0.5))
    text_layer(img, "AI  ACADEMY  AGENT", font(F_SANS, 34), 540, cy + ch / 2 + 124, ease((c - S["aapki"]) / 0.5) * 0.9, fill=(170, 236, 228))


def render_upper(t):
    c = t + T0
    img, night = background(c)
    # HOOK: "Kya aap ek..." / "Teacher ho..." / "ya academy / run karte ho?" (hook clip time h), out at the cut
    h = t + H0; out = ease((t - (HOOK_LEN - 0.3)) / 0.3)
    if t < HOOK_LEN + 0.05:
        for txt, fnt, size, tt, y in (("Kya aap ek\u2026", F_SERIF_BI, 74, HT["kya"] - 0.05, 220),
                                      ("Teacher ho\u2026", F_SERIF_B, 160, HT["teacher"] - 0.1, 370),
                                      ("ya academy", F_SERIF_BI, 116, HT["academy"] - 0.05, 535),
                                      ("run karte ho?", F_SERIF_BI, 116, HT["academy"] + 0.35, 660)):
            p = ease((h - tt) / 0.35)
            text_layer(img, txt, font(fnt, size), 540, y + (1 - p) * 30 - out * 50, p * (1 - out) * (0.88 if size < 100 else 1))
    # PAIN: day clock + chips, swept left after the sting
    sweep = ease((c - 14.45) / 0.75); dx = -sweep * 1250
    ca = ease((c - (S["roll"] - 0.35)) / 0.35) * (1 - sweep)
    draw_clock(img, c, dx, ca); draw_chips(img, c, dx, 1 - sweep)
    if 0 < sweep < 1:                                                   # a thin light bar leads the sweep
        d = ImageDraw.Draw(img); bx = int(W - sweep * (W + 200)) + 100
        bar = Image.new("L", (W, H), 0); ImageDraw.Draw(bar).rectangle((bx - 6, 0, bx + 6, H), fill=200)
        img = Image.composite(Image.new("RGB", (W, H), (190, 245, 238)), img, bar.filter(ImageFilter.GaussianBlur(12)))
    # TURN: the VIDYA logo card
    draw_logo(img, c)
    return img


# CAST text items (sample time). Subtitles sit on the seam between the halves (y 0.5); the hook and pain words are already
# in the window (big serif / chips), so they are not repeated as subtitles.
def st(a): return tA(a)
TEXTS = [
    ("Padhane ka time kab bachta hai?", st(S["sting"] - 0.1), st(S["sting_end"] + 0.45)),
    ("Isiliye Prometrix ne banaya hai\u2026", st(S["isiliye"] - 0.1), st(S["vidya"] + 0.5)),
    ("aapki academy ka AI assistant.", st(S["aapki"] - 0.1), DUR),
]


def frames():
    UP.mkdir(parents=True, exist_ok=True)
    n = int(round(DUR * FPS))
    for i in range(n):
        render_upper(i / FPS).save(UP / f"{i:05d}.png", compress_level=1)
        if i % 60 == 0: print(i, "/", n, flush=True)


def lower_at(t):
    p = OUT / "tmp_lower.png"
    src, at, crop = (HOOK, t + H0, CROP_H) if t < HOOK_LEN else (SRC, t + T0, CROP)
    subprocess.run([FFMPEG, "-v", "error", "-y", "-ss", f"{at:.3f}", "-i", str(src), "-frames:v", "1", "-vf", f"{crop},scale=1080:960", str(p)], check=True)
    return Image.open(p).convert("RGB")


def still(t):
    t = float(t); im = Image.new("RGB", (1080, 1920)); im.paste(render_upper(t), (0, 0)); im.paste(lower_at(t), (0, 960))
    (HERE / "qc").mkdir(exist_ok=True); im.save(HERE / "qc" / f"still_{t:05.2f}.jpg", quality=90); print("still", t)


def build():
    n = int(round(DUR * FPS)); out = OUT / "pic_sample.mp4"
    subprocess.run([FFMPEG, "-v", "error", "-y", "-framerate", str(FPS), "-i", str(UP / "%05d.png"),
                    "-i", str(HOOK), "-i", str(SRC),
                    "-filter_complex", f"[1:v]trim={H0}:{H1},setpts=PTS-STARTPTS,{CROP_H},scale=1080:960:flags=lanczos,fps={FPS},setsar=1[h];"
                                       f"[2:v]trim={A0}:22.04,setpts=PTS-STARTPTS,{CROP},scale=1080:960:flags=lanczos,tpad=stop_mode=clone:stop_duration=0.3,fps={FPS},setsar=1[a];"
                                       f"[h][a]concat=n=2:v=1:a=0[lo];[0:v]fps={FPS}[up];[up][lo]vstack=inputs=2,format=yuv420p[v]",
                    "-map", "[v]", "-frames:v", str(n), "-an", "-c:v", "libx264", "-crf", "14", "-preset", "medium", "-r", str(FPS), str(out)], check=True)
    print("built", out, n, "frames")


if __name__ == "__main__":
    c = sys.argv[1]
    if c == "frames": frames()
    elif c == "still": [still(x) for x in sys.argv[2:]]
    elif c == "build": build()
