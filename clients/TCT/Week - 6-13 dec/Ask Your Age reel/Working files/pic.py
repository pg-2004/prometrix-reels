"""Picture for the TCT "Ask Your Age" reel: the record card is drawn here frame by frame (exact text, numerals, ticks,
stamp, page flips) over the Omni clips of Blinky and Smiley. The logo, voice, subtitles and bed are added in CAST.
  python pic.py sample|full [--from S --to S]   -> out/pic_<name>.mp4 (30 fps, CRF 14, the clips' own sound muxed in)
  python pic.py still <t> [...]                 -> qc/still_<t>.png"""
import subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = Path(__file__).parent; OUT = HERE / "out"; QC = HERE / "qc"
FF = "d:/My Agent/CAST/backend/venv/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v7.1.exe"
FONTS = Path("d:/My Agent/CAST/src/assets/fonts")
W, H, FPS = 1080, 1920, 30
PAPER = (244, 241, 234); INK = (26, 26, 24); TEAL = (23, 133, 126); CORAL = (226, 86, 63); GREY = (138, 134, 124)


def font(name, size):
    return ImageFont.truetype(str(FONTS / {"serif": "CastSerif-Regular.ttf", "serif_i": "CastSerif-Italic.ttf",
                                            "serif_b": "CastSerif-Bold.ttf", "sans": "Poppins-SemiBold.ttf"}[name]), size)


# ---- the reel's sections, in order; a clip shorter than its section holds its last frame (the resting pose) -----------
LEN = {"hook": 5.6, "intro": 7.04, "d20": 8.04, "d40": 9.02, "d50": 7.3, "d60": 9.1, "d70": 7.04, "share": 4.4, "welcome": 6.5, "end": 6.2}
CLIPKEYS = {"intro", "d20", "d40", "d50", "d60", "d70", "welcome"}
CLIPFILE = {"welcome": "welcome4"}          # welcome2 (Blinky speaking) + welcome3b (3 s more waving, silent)
XFADE = {"welcome": 0.35, "end": 0.35}          # sections that crossfade in from the frame before them
SECTIONS = []
_t = 0.0
for k in LEN:
    SECTIONS.append((k, round(_t, 3), CLIPFILE.get(k, k) if k in CLIPKEYS else None)); _t += LEN[k]
FULL_END = round(_t, 3)
AT = {k: t0 for k, t0, _ in SECTIONS}
HOOK_END = AT["intro"]
SAMPLE_END = AT["d50"]

# ---- what the card says at each decade --------------------------------------------------------------------------
DECADES = {
    # rows appear when the column is spoken, ticks land when the check is said (seconds into the section)
    "d20": dict(num="20s", name="your twenties",
                eyes=["One complete eye exam", "Screen-time eye strain"], teeth=["Wisdom teeth", "Cleaning & check-up"],
                eyes_in=1.14, eyes_ticks=(2.98, 3.60), teeth_in=4.71, teeth_ticks=(5.79, 7.06)),
    "d40": dict(num="40s", name="your forties",
                eyes=["First eye-pressure check", "Reading vision changing"], teeth=["Gum health", "Grinding & wear"],
                eyes_in=1.20, eyes_ticks=(3.45, 4.10), teeth_in=4.85, teeth_ticks=(7.60, 8.20)),
    "d50": dict(num="50s", name="your fifties",
                eyes=["Eye-pressure monitoring", "Dryness"], teeth=["Gum recession", "Tooth wear"],
                eyes_in=1.10, eyes_ticks=(2.16, 3.29), teeth_in=4.25, teeth_ticks=(5.14, 6.63)),
    "d60": dict(num="60s", name="your sixties",
                eyes=["Cataract assessment", "Retinal exam"], teeth=["Denture fit", "Dry mouth from medication"],
                eyes_in=1.20, eyes_ticks=(2.84, 4.36), teeth_in=5.30, teeth_ticks=(6.40, 8.12)),
    "d70": dict(num="70+", name="and beyond",
                eyes=["Current prescription", "Regular review"], teeth=["Chewing comfort", "Denture review"],
                eyes_in=1.30, eyes_ticks=(2.60, 3.30), teeth_in=4.05, teeth_ticks=(4.90, 5.90)),
}
HOOK_NUMS = [(0.0, "34"), (1.0, "41"), (1.7, "52"), (2.25, "63")]
STAMP_AT = 4.75
INTRO_POPS = (4.55, 5.6)                          # the eyes / teeth column heads pop up in the intro
FLIP = 0.22                                       # each half of a page flip


def spaced(d, xy, text, f, fill, spacing, anchor="la"):
    """letter-spaced caps; anchor la or ra"""
    widths = [d.textlength(c, font=f) for c in text]; total = sum(widths) + spacing * (len(text) - 1)
    x, y = xy
    if anchor == "ra": x -= total
    if anchor == "ma": x -= total / 2
    for c, w in zip(text, widths):
        d.text((x, y), c, font=f, fill=fill); x += w + spacing


def wrap(d, text, f, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        nxt = (cur + " " + w).strip()
        if d.textlength(nxt, font=f) <= width or not cur: cur = nxt
        else: lines.append(cur); cur = w
    return lines + [cur]


def header(d):
    d.line([(70, 262), (1010, 262)], fill=INK, width=2)
    f = font("sans", 26)
    spaced(d, (70, 278), "ASK YOUR AGE", f, INK, 6)
    spaced(d, (1010, 278), "EYES & TEETH", f, INK, 6, anchor="ra")


def ease(x):
    x = min(1.0, max(0.0, x)); return 1 - (1 - x) ** 3


def layer():
    return Image.new("RGBA", (W, H), (0, 0, 0, 0))


# ---- hook ---------------------------------------------------------------------------------------------------------
def stamp_img():
    f = font("sans", 66); txt = "SAME LIST?"
    tmp = ImageDraw.Draw(Image.new("L", (10, 10))); tw = tmp.textlength(txt, font=f)
    w, h = int(tw + 90), 150
    im = Image.new("RGBA", (w + 40, h + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([20, 20, 20 + w, 20 + h], radius=18, outline=CORAL + (255,), width=8)
    d.text((20 + w / 2, 20 + h / 2 + 4), txt, font=f, fill=CORAL + (255,), anchor="mm")
    rng = np.random.default_rng(7); a = np.asarray(im).copy()
    grain = rng.random(a.shape[:2]); a[..., 3] = (a[..., 3] * np.where(grain < 0.16, 0.35, 0.93)).astype(np.uint8)
    return Image.fromarray(a).rotate(7, resample=Image.BICUBIC, expand=True)


STAMP = None


def hook_layer(t):
    global STAMP
    L = layer(); d = ImageDraw.Draw(L)
    spaced(d, (540, 500), "YOUR AGE", font("sans", 30), GREY, 8, anchor="ma")
    num = [n for t0, n in HOOK_NUMS if t >= t0][-1]
    i = [k for k, (t0, _) in enumerate(HOOK_NUMS) if t >= t0][-1]
    t0 = HOOK_NUMS[i][0]; fnum = font("serif", 430)
    if i > 0 and t - t0 < 0.16:                    # a quick roll: the old number slides up, the new one comes from below
        p = ease((t - t0) / 0.16); prev = HOOK_NUMS[i - 1][1]
        roll = layer(); rd = ImageDraw.Draw(roll)
        rd.text((540, 920 - 300 * p), prev, font=fnum, fill=INK + (int(255 * (1 - p)),), anchor="ms")
        rd.text((540, 920 + 300 * (1 - p)), num, font=fnum, fill=INK + (int(255 * p),), anchor="ms")
        clip = Image.new("L", (W, H), 0); ImageDraw.Draw(clip).rectangle([0, 550, W, 970], fill=255)
        L.paste(roll, (0, 0), Image.fromarray(np.minimum(np.asarray(roll)[..., 3], np.asarray(clip))))
    else:
        d.text((540, 920), num, font=fnum, fill=INK, anchor="ms")
    d.line([(170, 1005), (910, 1005)], fill=INK, width=2)
    spaced(d, (540, 1045), "YOUR CHECK-UP LIST", font("sans", 30), GREY, 8, anchor="ma")
    fr = font("serif", 58)
    for k, item in enumerate(("Teeth cleaning", "New glasses")):
        y = 1135 + k * 105
        d.rectangle([300, y, 344, y + 44], outline=GREY, width=3)
        d.line([(308, y + 22), (320, y + 35), (340, y + 6)], fill=GREY, width=5, joint="curve")
        d.text((372, y + 40), item, font=fr, fill=INK, anchor="ls")
    if t >= STAMP_AT:
        STAMP = STAMP or stamp_img(); p = min(1.0, (t - STAMP_AT) / 0.10); s = 1.35 - 0.35 * ease(p)
        st = STAMP.resize((int(STAMP.width * s), int(STAMP.height * s)), Image.BICUBIC)
        a = np.asarray(st).copy(); a[..., 3] = (a[..., 3] * min(1.0, p * 2)).astype(np.uint8); st = Image.fromarray(a)
        L.alpha_composite(st, (int(600 - st.width / 2), int(1220 - st.height / 2)))
    return L


# ---- intro title + columns + decades ---------------------------------------------------------------------------------
def title_layer():
    L = layer(); d = ImageDraw.Draw(L); f = font("serif", 92)
    d.text((540, 450), "Ask your age", font=f, fill=INK, anchor="ms")
    d.text((540, 560), "what it needs checking.", font=font("serif_i", 92), fill=INK, anchor="ms")
    return L


def decade_top(key):
    D = DECADES[key]; L = layer(); d = ImageDraw.Draw(L); fn = font("serif", 330)
    d.text((58, 590), D["num"], font=fn, fill=INK, anchor="ls")
    x = 58 + d.textlength(D["num"], font=fn) + 34
    d.text((x, 586), D["name"], font=font("serif_i", 64), fill=INK, anchor="ls")
    return L


def columns(d, eyes_on, teeth_on):
    d.line([(70, 640), (1010, 640)], fill=INK, width=2)
    if eyes_on or teeth_on: d.line([(540, 668), (540, 1010)], fill=INK + (90,), width=2)
    f = font("sans", 36)
    if eyes_on: spaced(d, (70, 668), "EYES", f, TEAL + (int(255 * eyes_on),), 7)
    if teeth_on: spaced(d, (572, 668), "TEETH", f, CORAL + (int(255 * teeth_on),), 7)


def tick(d, x, y, s, colour, p):
    pts = [(x + 0.16 * s, y + 0.50 * s), (x + 0.40 * s, y + 0.78 * s), (x + 0.98 * s, y - 0.10 * s)]
    seg1 = np.hypot(pts[1][0] - pts[0][0], pts[1][1] - pts[0][1]); seg2 = np.hypot(pts[2][0] - pts[1][0], pts[2][1] - pts[1][1])
    L = (seg1 + seg2) * ease(p)
    if L <= 0: return
    if L <= seg1:
        q = L / seg1; d.line([pts[0], (pts[0][0] + (pts[1][0] - pts[0][0]) * q, pts[0][1] + (pts[1][1] - pts[0][1]) * q)], fill=colour, width=8)
    else:
        q = (L - seg1) / seg2
        d.line([pts[0], pts[1], (pts[1][0] + (pts[2][0] - pts[1][0]) * q, pts[1][1] + (pts[2][1] - pts[1][1]) * q)], fill=colour, width=8, joint="curve")


def rows(L, key, ts):
    D = DECADES[key]; d = ImageDraw.Draw(L); fr = font("serif", 46)
    for col, x, colour in (("eyes", 70, TEAL), ("teeth", 572, CORAL)):
        t_in = D[f"{col}_in"]
        for k, item in enumerate(D[col]):
            a = ease((ts - t_in - 0.12 * k) / 0.35)
            if a <= 0: continue
            y = 740 + k * 132 + 14 * (1 - a)
            d.rectangle([x, y, x + 42, y + 42], outline=INK + (int(255 * a),), width=3)
            for j, line in enumerate(wrap(d, item, fr, 380)):
                d.text((x + 64, y + 38 + j * 54), line, font=fr, fill=INK + (int(255 * a),), anchor="ls")
            tick(d, x, y, 42, colour + (255,), (ts - D[f"{col}_ticks"][k]) / 0.22)


def flip(old, new, p, yc, band):
    """a card flip: the old layer squashes to a line at yc, then the new one opens from it. p in 0..1"""
    y0, y1 = band; out = layer()
    src, f = (old, 1 - p * 2) if p < 0.5 else (new, p * 2 - 1)
    if src is None: return out
    f = ease(f) if p >= 0.5 else 1 - ease(1 - f)
    h = max(1, int((y1 - y0) * f))
    part = src.crop((0, y0, W, y1)).resize((W, h), Image.BICUBIC)
    out.alpha_composite(part, (0, int(yc - h * (yc - y0) / (y1 - y0))))
    return out


def decade_full(key):
    L = decade_top(key); d = ImageDraw.Draw(L); columns(d, 1.0, 1.0); rows(L, key, 99); return L


MINI = [("20s", -10), ("40s", -5), ("50s", 0), ("60s", 5), ("70+", 10)]
LIFT = {"60s": 1.05, "70+": 1.80}            # lifted and ringed in coral when the voice says sixties / seventies
SEND_AT = 2.70


def mini_card(num, ring):
    im = Image.new("RGBA", (200, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([6, 6, 194, 254], radius=14, fill=(252, 250, 245, 255), outline=(CORAL if ring else INK) + (255,), width=7 if ring else 3)
    d.text((100, 150), num, font=font("serif", 104), fill=INK, anchor="ms")
    for k, w in enumerate((1.0, 0.7)):
        y = 186 + k * 22
        d.rounded_rectangle([34, y, 34 + 58 * w, y + 9], radius=4, fill=TEAL); d.rounded_rectangle([108, y, 108 + 58 * w, y + 9], radius=4, fill=CORAL)
    return im


def share_layer(ts):
    L = layer(); d = ImageDraw.Draw(L)
    for k, (num, ang) in enumerate(MINI):
        p = ease((ts - 0.25 - 0.1 * k) / 0.3)
        if p <= 0: continue
        lifted = num in LIFT and ts >= LIFT[num]; up = 30 * ease((ts - LIFT[num]) / 0.2) if lifted else 0
        im = mini_card(num, lifted).rotate(-ang, resample=Image.BICUBIC, expand=True)
        sc = (0.85 + 0.15 * p) * 0.9; im = im.resize((int(im.width * sc), int(im.height * sc)), Image.BICUBIC)
        a = np.asarray(im).copy(); a[..., 3] = (a[..., 3] * p).astype(np.uint8); im = Image.fromarray(a)
        cx = 152 + 194 * k; cy = 560 + abs(ang) * 3 - up + 20 * (1 - p)
        L.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))
    a = ease((ts - SEND_AT) / 0.35)
    if a > 0: d.text((540, 905 + 12 * (1 - a)), "Send this to your parents.", font=font("serif", 88), fill=INK + (int(255 * a),), anchor="ms")
    return L


def welcome_layer(tw):
    L = layer(); d = ImageDraw.Draw(L); a = ease((tw - 0.35) / 0.4)
    if a > 0:
        d.text((540, 470), "Dental & Eye Care", font=font("serif", 84), fill=INK + (int(255 * a),), anchor="ms")
        d.text((540, 548), "New Rajinder Nagar · New Delhi", font=font("serif_i", 46), fill=INK + (int(255 * a),), anchor="ms")
    return L


LOGO = None
DISCLOSURE = ["[Dr. Neeraj — qualifications · registration no.]", "[Dr. Payal — qualifications · registration no.]",
              "Health awareness only, not a diagnosis. Animation made with AI."]


def end_layer(te):
    global LOGO
    L = layer(); d = ImageDraw.Draw(L)
    if LOGO is None:
        lg = Image.open(HERE / "brand" / "logo.png").convert("RGBA"); LOGO = lg.crop(lg.getbbox())
    p = ease((te - 0.1) / 0.45); w = int(540 * (0.92 + 0.08 * p)); lg = LOGO.resize((w, int(LOGO.height * w / LOGO.width)), Image.LANCZOS)
    a = np.asarray(lg).copy(); a[..., 3] = (a[..., 3] * p).astype(np.uint8)
    L.alpha_composite(Image.fromarray(a), (int(540 - w / 2), int(520 - lg.height / 2)))
    a = ease((te - 0.3) / 0.4)
    if a > 0:
        d.text((540, 905), "Ask your age", font=font("serif", 84), fill=INK + (int(255 * a),), anchor="ms")
        d.text((540, 1000), "what it needs checking.", font=font("serif_i", 84), fill=INK + (int(255 * a),), anchor="ms")
    a = ease((te - 0.55) / 0.35)
    if a > 0:
        f = font("sans", 38); txt = "Save this for your next check-up"; tw = d.textlength(txt, font=f)
        y = 1080 + 14 * (1 - a)
        d.rounded_rectangle([540 - tw / 2 - 48, y, 540 + tw / 2 + 48, y + 92], radius=46, fill=INK + (int(255 * a),))
        d.text((540, y + 47), txt, font=f, fill=PAPER + (int(255 * a),), anchor="mm")
    a = ease((te - 0.8) / 0.4)
    if a > 0:
        for k, line in enumerate(DISCLOSURE):
            d.text((540, 1520 + k * 40), line, font=font("sans", 24), fill=GREY + (int(255 * a),), anchor="ms")
    return L


def card(t):
    """the drawn layer for reel time t"""
    L = layer(); d = ImageDraw.Draw(L)
    if t < HOOK_END:
        header(d); L.alpha_composite(hook_layer(t)); return L
    header(d)
    ti = t - AT["intro"]
    if ti < 2 * FLIP:                               # hook -> title
        L.alpha_composite(flip(hook_layer(HOOK_END - 0.001), title_layer(), ti / (2 * FLIP), 640, (300, 1400)))
        return L
    if t < AT[next(iter(DECADES))]:
        L.alpha_composite(title_layer())
        eyes = ease((ti - INTRO_POPS[0]) / 0.3); teeth = ease((ti - INTRO_POPS[1]) / 0.3)
        columns(d, eyes, teeth); return L
    if t >= AT["end"]: return end_layer(t - AT["end"])
    if t >= AT["welcome"]:
        header(d); L.alpha_composite(welcome_layer(t - AT["welcome"])); return L
    if t >= AT["share"]:
        ts = t - AT["share"]
        if ts < 2 * FLIP: L.alpha_composite(flip(decade_full("d70"), share_layer(ts), ts / (2 * FLIP), 650, (300, 1020)))
        else: L.alpha_composite(share_layer(ts))
        return L
    keys = [k for k in DECADES if t >= AT[k]]; key = keys[-1]; ts = t - AT[key]
    prev_top = title_layer() if len(keys) == 1 else decade_top(keys[-2])
    if ts < 2 * FLIP: L.alpha_composite(flip(prev_top, decade_top(key), ts / (2 * FLIP), 470, (300, 630)))
    else: L.alpha_composite(decade_top(key))
    columns(d, 1.0, 1.0); rows(L, key, ts)
    return L


# ---- background: plain paper for the hook, the colour-matched clip elsewhere ------------------------------------
def _edge_mask(band=34, feather=70):
    """1 at the frame's edges, fading to 0 inwards: Omni sometimes draws the paper as a sheet on a desk"""
    yy = np.arange(H)[:, None]; xx = np.arange(W)[None, :]
    dist = np.minimum(np.minimum(yy, H - 1 - yy), np.minimum(xx, W - 1 - xx)).astype(float)
    return np.clip(1 - (dist - band) / feather, 0, 1)[..., None]


EDGE = _edge_mask()


class ClipReader:
    def __init__(self, key):
        src = OUT / f"{key}.mp4"
        raw = subprocess.run([FF, "-v", "error", "-ss", "0.3", "-i", str(src), "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                             capture_output=True).stdout
        a = np.frombuffer(raw, np.uint8).reshape(1280, 720, 3)
        self.gain = np.array(PAPER) / np.median(a[60:520].reshape(-1, 3), 0)
        self.p = subprocess.Popen([FF, "-v", "error", "-i", str(src), "-vf", f"fps={FPS},scale={W}:{H}:flags=lanczos",
                                   "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        self.last = None

    def next(self):
        b = self.p.stdout.read(W * H * 3)
        if len(b) == W * H * 3:
            f = np.clip(np.frombuffer(b, np.uint8).reshape(H, W, 3) * self.gain, 0, 255)
            self.last = (f * (1 - EDGE) + np.array(PAPER) * EDGE).astype(np.uint8)
        return self.last


SPRITES = {}


def sprites_bg(t_rel, small=False):
    """paper with the cut-out characters standing in their resting pose; Blinky hops, Smiley bobs"""
    import make_base as mb
    if not SPRITES:
        SPRITES["blinky"] = Image.open(HERE / "brand" / "blinky_cut.png"); SPRITES["smiley"] = Image.open(HERE / "brand" / "smiley_cut.png")
    im = Image.new("RGBA", (W, H), PAPER + (255,))
    for name in ("blinky", "smiley"):
        cx, h = mb.POS[name]; feet = mb.FEET
        if small: cx, h, feet = (330 if name == "blinky" else 750), int(h * 0.42), 1420
        sp = SPRITES[name]; sp = sp.resize((round(sp.width * h / sp.height), h), Image.LANCZOS)
        if name == "blinky":
            hop = max(0.0, np.sin(np.pi * (t_rel - 0.35) / 0.45)) if 0.35 <= t_rel <= 0.8 else 0.0
            hop = hop or (max(0.0, np.sin(np.pi * (t_rel - 2.75) / 0.45)) if 2.75 <= t_rel <= 3.2 else 0.0)
            hop = hop or (max(0.0, np.sin(np.pi * (t_rel - 5.0) / 0.45)) if 5.0 <= t_rel <= 5.45 else 0.0)
            dy = -34 * hop * (0.42 if small else 1); lift = 0
        else:
            dy = -7 * np.sin(2 * np.pi * t_rel / 1.4) * (0.5 if small else 1); lift = 26 * (0.42 if small else 1)
        sh = Image.new("L", (W, H), 0); rw = sp.width * 0.42 * (1 - 0.15 * (dy < 0) * abs(dy) / 34)
        ImageDraw.Draw(sh).ellipse([cx - rw, feet - 14, cx + rw, feet + 14], fill=70)
        shadow = Image.new("RGBA", (W, H), (120, 112, 98, 0)); shadow.putalpha(sh.filter(ImageFilter.GaussianBlur(9)))
        im.alpha_composite(shadow); im.alpha_composite(sp, (round(cx - sp.width / 2), round(feet - h - lift + dy)))
    return im.convert("RGB")


def frames(t_from, t_to):
    readers = {}; prev_last = {}; last_im = None
    for n in range(int(round(t_from * FPS)), int(round(t_to * FPS))):
        t = n / FPS
        sec = [s for s in SECTIONS if t >= s[1]][-1]
        if sec[0] == "share": bg = sprites_bg(t - sec[1])
        elif sec[0] == "end": bg = sprites_bg(t - sec[1], small=True)
        elif sec[2] is None: bg = Image.new("RGB", (W, H), PAPER)
        else:
            r = readers.get(sec[0])
            if r is None:
                r = readers[sec[0]] = ClipReader(sec[2])
                for _ in range(int(round((max(t_from, sec[1]) - sec[1]) * FPS))): r.next()
            bg = Image.fromarray(r.next())
        im = bg.convert("RGBA"); im.alpha_composite(card(t)); im = im.convert("RGB")
        x = XFADE.get(sec[0])
        if x and t - sec[1] < x:
            if sec[0] not in prev_last:
                prev_last[sec[0]] = last_im if last_im is not None and t_from < sec[1] else next(frames(sec[1] - 1 / FPS, sec[1]))[1]
            im = Image.blend(prev_last[sec[0]], im, ease((t - sec[1]) / x))
        last_im = im
        yield t, im


# Blinky's two lines are dubbed with one ElevenLabs voice (Teddy) so he sounds the same at the start and the end:
# clip -> (mute from, mute to, file, where in the clip the file starts)
DUB = {"intro": [(4.35, 5.62, "teddy_b_eyes2_1.mp3", 4.10)],
       "welcome4": [(1.75, 3.95, "teddy_b_welcome_3.mp3", 1.70)]}


# ---- v4: Vanishree's voice (retime.py writes out/retime_v4.json; without it this file renders v3) --------------------
RETIMED = (OUT / "retime_v4.json").exists()
if RETIMED:
    import json as _json
    _R = _json.loads((OUT / "retime_v4.json").read_text(encoding="utf-8"))
    LEN = _R["LEN"]; CLIPFILE = _R["CLIPFILE"]; HOOK_NUMS = [tuple(x) for x in _R["HOOK_NUMS"]]; STAMP_AT = _R["STAMP_AT"]
    INTRO_POPS = tuple(_R["INTRO_POPS"]); LIFT = _R["LIFT"]; SEND_AT = _R["SEND_AT"]
    DUB = {**{k: [tuple(x) for x in v] for k, v in _R["DUB"].items()}, "welcome4": DUB["welcome4"]}
    for _k, _d in _R["DECADES"].items():
        DECADES[_k].update({c: (tuple(v) if isinstance(v, list) else v) for c, v in _d.items()})
    SECTIONS = []; _t = 0.0
    for k in LEN:
        SECTIONS.append((k, round(_t, 3), CLIPFILE.get(k, k) if k in CLIPKEYS else None)); _t += LEN[k]
    FULL_END = round(_t, 3); AT = {k: t0 for k, t0, _ in SECTIONS}; HOOK_END = AT["intro"]; SAMPLE_END = AT["d50"]


def render(name, t_from, t_to, video=True):
    tmp = OUT / f"pic_{name}_v.mp4"
    if video: render_video(tmp, t_from, t_to)
    mux_sound(name, tmp, t_from, t_to)


def render_video(tmp, t_from, t_to):
    enc = subprocess.Popen([FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                            "-c:v", "libx264", "-crf", "14", "-preset", "medium", "-pix_fmt", "yuv420p", str(tmp)], stdin=subprocess.PIPE)
    for t, im in frames(t_from, t_to):
        enc.stdin.write(im.tobytes())
        if int(t * FPS) % 60 == 0: print(f"{t:.1f}s", flush=True)
    enc.stdin.close(); enc.wait()


def mux_sound(name, tmp, t_from, t_to):
    # the clips' own sound (pop-ups, the two lines, the gag's effects) at their places
    ins, flt, mix = [], [], []
    for k, t0, clip in SECTIONS:
        if clip and t0 < t_to:
            ins += ["-i", str(OUT / f"{clip}.mp4")]; i = len(ins) // 2
            ms = int(round((t0 - t_from) * 1000)); vol = 1.0 if clip in ("intro", "intro_v4", "welcome2", "welcome4") else 0.7
            mutes = "".join(f",volume=enable='between(t,{a},{b})':volume=0" for a, b, _, _ in DUB.get(clip, []))
            flt.append(f"[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={vol}{mutes},adelay={ms}|{ms}[a{i}]"); mix.append(f"[a{i}]")
            for a, b, f, at in DUB.get(clip, []):
                ins += ["-i", str(OUT / "vo" / f)]; j = len(ins) // 2; md = int(round((t0 + at - t_from) * 1000))
                flt.append(f"[{j}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume=0.9,adelay={md}|{md}[a{j}]"); mix.append(f"[a{j}]")
    fc = ";".join(flt) + ";" + "".join(mix) + f"amix=inputs={len(mix)}:normalize=0,apad,atrim=0:{t_to - t_from:.3f}[a]"
    subprocess.run([FF, "-v", "error", "-y", "-i", str(tmp), *ins, "-filter_complex", fc, "-map", "0:v", "-map", "[a]",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", str(OUT / f"pic_{name}.mp4")], check=True)
    print("wrote", OUT / f"pic_{name}.mp4")


if __name__ == "__main__":
    c = sys.argv[1]
    if c == "still":
        for ts in sys.argv[2:]:
            n = int(round(float(ts) * FPS)); im = next(frames(n / FPS, (n + 1) / FPS))[1]; im.save(QC / f"still_{ts}.png"); print("still", ts)
    else:
        a = sys.argv[2:]; t_from = float(a[a.index("--from") + 1]) if "--from" in a else 0.0
        t_to = float(a[a.index("--to") + 1]) if "--to" in a else (FULL_END if c == "full" else SAMPLE_END)
        render(c, t_from, t_to, video="--sound-only" not in a)
