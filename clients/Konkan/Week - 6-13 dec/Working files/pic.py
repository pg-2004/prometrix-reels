"""Picture for the Andaaz E-Metro reel: AI shots + the title card (real cut-out) + the km card, 1080x1920 @ 30 fps.
  python pic.py still <t> [t...]      -> qc/still_<t>.jpg
  python pic.py render <end> <name>   -> out/<name>.mp4 (picture + the clips' own sound)"""
import math, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).parent; OUT = HERE / "out"; QC = HERE / "qc"; QC.mkdir(exist_ok=True)
FF = "d:/My Agent/CAST/backend/venv/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v7.1.exe"
FONTS = "d:/My Agent/CAST/src/assets/fonts/"
SANS = FONTS + "Poppins-SemiBold.ttf"; SERIF = FONTS + "CastSerif-Regular.ttf"
W, H, FPS = 1080, 1920, 30
NAVY = np.array([14, 42, 71], np.float32); TEAL = np.array([15, 158, 142], np.float32); LIME = (201, 242, 77)

# ---- the cut (reel seconds). (clip, reel start, reel end, offset into the clip)
SHOTS = [("cH", 0.00, 3.70, 0.80),
         ("card", 3.70, 8.70, 0.0),
         ("cM", 8.70, 12.10, 0.50),
         ("cC", 12.10, 15.60, 0.00),
         ("cB", 15.60, 19.20, 0.20),
         ("cE", 19.20, 22.70, 0.00),
         ("cN", 22.70, 27.70, 0.00),
         ("spec", 27.70, 35.10, 0.0),
         ("cF", 35.10, 38.80, 0.30),
         ("end", 38.80, 45.00, 0.0)]
TITLE_IN = 3.70                             # navy panel wipes in over the hook
NUM_AT, NUM_END = 6.50, 7.35                # "एक सौ अस्सी" (v1 at 3.85)
ONE_CHARGE_AT = 5.50                        # "एक चार्ज में"
KM_CARD_IN = 8.90
KM_CARD_OUT = 27.05                         # the day is over: the km card leaves before the spec card
KM_KEYS = [(0.0, 0), (10.70, 0), (12.10, 14), (12.20, 14), (15.60, 52), (19.20, 96), (21.20, 96), (22.70, 138)]   # cumulative km (illustrative)
CLOCK = [(0.0, "8:00 AM"), (12.10, "11:00 AM"), (15.60, "3:00 PM"), (19.20, "7:00 PM"), (22.70, "10:00 PM")]
SPEC_IN = 27.70; V7 = 28.00                 # v7 starts at 28.00: पचास 0.0, तीन 1.48, और 4.83
FACTS = [(V7 - 0.10, "50", 300, "km/h", "top speed"),
         (V7 + 1.38, "3 years", 230, "", "or 1 lakh km warranty"),
         (V7 + 4.73, "Easy finance", 150, "", "from leading banks")]
END_IN = 38.80


def ease(x): x = min(1.0, max(0.0, x)); return 1 - (1 - x) ** 3


def sprite(text, font, size, color=(255, 255, 255), track=0):
    f = ImageFont.truetype(font, size)
    if track:                                 # letter-spaced
        widths = [f.getlength(c) for c in text]; tw = int(sum(widths) + track * (len(text) - 1)); x0, y0, x1, y1 = f.getbbox(text)
        im = Image.new("L", (tw + 20, y1 + 20), 0); d = ImageDraw.Draw(im); x = 10
        for c, w in zip(text, widths): d.text((x, 10), c, font=f, fill=255); x += w + track
    else:
        x0, y0, x1, y1 = f.getbbox(text); im = Image.new("L", (x1 - x0 + 20, y1 - y0 + 20), 0)
        ImageDraw.Draw(im).text((10 - x0, 10 - y0), text, font=f, fill=255)
    a = np.asarray(im, np.float32) / 255; rgba = np.zeros(a.shape + (4,), np.float32)
    rgba[..., :3] = color; rgba[..., 3] = a; return rgba


def rounded(w, h, r, color, alpha=1.0):
    im = Image.new("L", (w * 2, h * 2), 0); ImageDraw.Draw(im).rounded_rectangle((0, 0, w * 2 - 1, h * 2 - 1), r * 2, fill=255)
    a = np.asarray(im.resize((w, h), Image.LANCZOS), np.float32) / 255
    rgba = np.zeros((h, w, 4), np.float32); rgba[..., :3] = color; rgba[..., 3] = a * alpha; return rgba


def paste(img, rgba, cx, cy, alpha=1.0, scale=1.0, anchor="c"):
    if alpha <= 0.003: return
    sp = rgba
    if abs(scale - 1) > 0.004:
        h, w = sp.shape[:2]; nw, nh = max(2, int(w * scale)), max(2, int(h * scale))
        sp = np.stack([np.asarray(Image.fromarray(sp[..., k], "F").resize((nw, nh), Image.BICUBIC)) for k in range(4)], -1)
    h, w = sp.shape[:2]
    x0 = int(round(cx - w / 2)) if anchor in "cb" else int(round(cx)) if anchor == "l" else int(round(cx - w))
    y0 = int(round(cy - h)) if anchor == "b" else int(round(cy - h / 2))
    xa, ya, xb, yb = max(0, x0), max(0, y0), min(W, x0 + w), min(H, y0 + h)
    if xa >= xb or ya >= yb: return
    s = sp[ya - y0:yb - y0, xa - x0:xb - x0]; a = np.clip(s[..., 3:4] * alpha, 0, 1)
    img[ya:yb, xa:xb] = img[ya:yb, xa:xb] * (1 - a) + s[..., :3] * a


# ---- title card pieces
def _vehicle():
    im = Image.open(HERE / "brand" / "emetro_cutout.png").convert("RGBA"); bb = im.getchannel("A").point(lambda v: 255 if v > 20 else 0).getbbox()
    im = im.crop(bb); s = 900 / im.width; im = im.resize((900, int(im.height * s)), Image.LANCZOS)
    return np.asarray(im, np.float32) * np.array([1, 1, 1, 1 / 255], np.float32)
VEH = _vehicle()
GROUND_Y = 1650
_yy = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]
_xx = np.linspace(-1, 1, W, dtype=np.float32)[None, :, None]
BG_CARD = (NAVY * (1.08 - 0.25 * _yy)).repeat(W, 1)
_glow = np.exp(-((_xx * 0.9) ** 2 + ((_yy - 0.62) * 3.2) ** 2) * 1.6)
BG_CARD = BG_CARD * (1 - 0.35 * _glow) + TEAL * 0.35 * _glow
BG_CARD[GROUND_Y:] = TEAL * 0.62 + NAVY * 0.38
BG_CARD[GROUND_Y:GROUND_Y + 6] = TEAL
SHADOW = np.zeros((86, 960, 4), np.float32)
_sx = np.linspace(-1, 1, 960)[None, :]; _sy = np.linspace(-1, 1, 86)[:, None]; SHADOW[..., 3] = np.clip(1 - (_sx ** 2 + _sy ** 2), 0, 1) ** 1.5 * 0.55
LABEL = sprite("ANDAAZ  E-METRO", SANS, 42, LIME, track=7)
ONE_CHARGE = sprite("on one charge", SERIF, 96)
KM_BIG = sprite("km", SANS, 96)
PLUS = sprite("+", SANS, 230, LIME)
DIGITS = {}


def num_sprite(n, size=300, color=LIME):
    k = (n, size)
    if k not in DIGITS: DIGITS[k] = sprite(str(n), SANS, size, color)
    return DIGITS[k]


def card(t):
    img = BG_CARD.copy(); u = t - TITLE_IN
    paste(img, LABEL, W / 2, 250, alpha=ease((u - 0.25) / 0.35))
    n = int(round(180 * ease((t - NUM_AT) / (NUM_END - NUM_AT)) if t >= NUM_AT else 0))
    if t >= NUM_AT - 0.15:
        a = ease((t - NUM_AT + 0.15) / 0.2); ns = num_sprite(n); nw = ns.shape[1]
        pop = 1 + 0.08 * max(0.0, 1 - abs(t - NUM_END - 0.08) / 0.12) if t > NUM_END else 1.0
        cx = W / 2 - 40
        paste(img, ns, cx, 450, alpha=a, scale=pop)
        if t >= NUM_END:
            q = ease((t - NUM_END) / 0.22)
            paste(img, PLUS, cx + nw / 2 + 62, 410, alpha=q, scale=0.7 + 0.3 * q)
            paste(img, KM_BIG, cx + nw / 2 + 70, 535, alpha=q)
    oa = ease((t - ONE_CHARGE_AT) / 0.35); paste(img, ONE_CHARGE, W / 2, 680 + 20 * (1 - oa), alpha=oa)
    v = ease((u - 0.15) / 0.65); vx = W / 2 + 760 * (1 - v)
    paste(img, SHADOW, vx, GROUND_Y + 8, alpha=v)
    paste(img, VEH, vx, GROUND_Y + 30, anchor="b")
    return img


# ---- spec card: one fact at a time, said by the voice
FACT_SPR = [(num_sprite(big, size), sprite(unit, SANS, 96) if unit else None, sprite(cap, SERIF, 88)) for _, big, size, unit, cap in FACTS]


def spec(t):
    img = BG_CARD.copy(); u = t - SPEC_IN
    paste(img, LABEL, W / 2, 250, alpha=ease((u - 0.2) / 0.3))
    for k, ((t0, *_), (big, unit, cap)) in enumerate(zip(FACTS, FACT_SPR)):
        t1 = FACTS[k + 1][0] if k + 1 < len(FACTS) else 1e9
        if not (t0 <= t < t1 + 0.15): continue
        a = ease((t - t0) / 0.25) * (1 - ease((t - t1) / 0.15)); dy = 30 * (1 - ease((t - t0) / 0.25))
        cx = W / 2 - (unit.shape[1] / 2 + 7 if unit is not None else 0)
        paste(img, big, cx, 450 + dy, alpha=a)
        if unit is not None: paste(img, unit, cx + big.shape[1] / 2 + 14, 535 + dy, alpha=a, anchor="l")
        paste(img, cap, W / 2, 680 + dy, alpha=a * ease((t - t0 - 0.1) / 0.25))
    v = ease((u - 0.1) / 0.6); vx = W / 2 - 760 * (1 - v)
    paste(img, SHADOW, vx, GROUND_Y + 8, alpha=v); paste(img, VEH, vx, GROUND_Y + 30, anchor="b")
    return img


# ---- end card: light, the brand's own colours, logo big; the line, dealer line and call button are CAST texts
def _logo():
    im = Image.open(HERE / "brand" / "konkan_full_logo.png").convert("RGBA"); im = im.crop(im.getchannel("A").getbbox())
    im = im.resize((860, int(860 * im.height / im.width)), Image.LANCZOS)
    return np.asarray(im, np.float32) * np.array([1, 1, 1, 1 / 255], np.float32)
LOGO = _logo()
VEH_S = np.stack([np.asarray(Image.fromarray(VEH[..., k], "F").resize((700, int(700 * VEH.shape[0] / VEH.shape[1])), Image.LANCZOS)) for k in range(4)], -1)
BG_END = (np.array([255, 255, 255], np.float32) * (1 - _yy * 0.6) + np.array([226, 240, 237], np.float32) * _yy * 0.6).repeat(W, 1)
SHADOW_S = SHADOW[:, ::1] * np.array([1, 1, 1, 0.55], np.float32)
END_GROUND = 1080
BTN_AT, BTN_Y = 40.70, 0.785 * H
BTN = rounded(760, 128, 64, tuple(TEAL.astype(int)))


def endcard(t):
    img = BG_END.copy(); u = t - END_IN
    la = ease((u - 0.05) / 0.4); paste(img, LOGO, W / 2, 235, alpha=la, scale=0.94 + 0.06 * la)
    v = ease((u - 0.15) / 0.55); vx = W / 2 + 700 * (1 - v)
    paste(img, SHADOW_S, vx, END_GROUND + 6, alpha=v, scale=0.75); paste(img, VEH_S, vx, END_GROUND + 26, anchor="b")
    if t >= BTN_AT:                                                  # the call button (its text is a CAST item, so the number stays editable)
        q = ease((t - BTN_AT) / 0.2); paste(img, BTN, W / 2, BTN_Y, alpha=q, scale=0.92 + 0.08 * q)
    return img


CARDS = {"card": card, "spec": spec, "end": endcard}


# ---- km card (top-left, sans: it's data)
KM_BOX = rounded(330, 205, 30, tuple(NAVY.astype(int)), 0.92)
KM_NOTE = sprite("illustrative", SANS, 21, (150, 175, 195))
KM_UNIT = sprite("km", SANS, 40, LIME)
CLOCKS = {c: sprite(c, SANS, 34, (180, 214, 222), track=2) for _, c in CLOCK}


def km_at(t):
    for (t0, k0), (t1, k1) in zip(KM_KEYS, KM_KEYS[1:]):
        if t0 <= t < t1: return int(round(k0 + (k1 - k0) * (t - t0) / (t1 - t0)))
    return KM_KEYS[-1][1]


def km_card(img, t):
    if t < KM_CARD_IN or t > KM_CARD_OUT + 0.3: return
    a = ease((t - KM_CARD_IN) / 0.3) * (1 - ease((t - KM_CARD_OUT) / 0.3)); x = 46 - 60 * (1 - a); y = 70
    paste(img, KM_BOX, x, y + 102, alpha=a, anchor="l")
    clock = [c for t0, c in CLOCK if t >= t0][-1]
    paste(img, CLOCKS[clock], x + 26, y + 42, alpha=a, anchor="l"); paste(img, KM_NOTE, x + 28, y + 176, alpha=a, anchor="l")
    ns = num_sprite(km_at(t), 84, (255, 255, 255))
    paste(img, ns, x + 28, y + 112, alpha=a, anchor="l"); paste(img, KM_UNIT, x + 40 + ns.shape[1], y + 122, alpha=a, anchor="l")


# ---- footage
SHADE = np.clip((_yy - 0.72) / 0.26, 0, 1) ** 1.4 * 0.55          # soft dark film gradient behind the bottom subtitles
CACHE = {}


def clip_frames(name):
    if name not in CACHE:
        raw = subprocess.run([FF, "-v", "error", "-i", str(OUT / f"{name}.mp4"), "-vf", "fps=30,scale=1080:1920:flags=lanczos",
                              "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
        CACHE[name] = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
    return CACHE[name]


def shot_img(sh, t):
    name, a, b, off = sh
    if name in CARDS: return CARDS[name](t)
    fr = clip_frames(name); i = min(len(fr) - 1, int((t - a + off) * FPS + 1e-6))
    a = fr[i].astype(np.float32)
    if name == "cM": a = clean_sticker(a)
    if name == "cB": a = dof(a)
    return a * (1 - SHADE)


WIPE = 0.35
EDGE = np.array(LIME, np.float32)


def wipe(img, other, p):
    """`other` slides in from the right over `img`, a thin lime edge in front."""
    x = int(W * (1 - ease(p)))
    if x < W: img[:, x:] = other[:, x:]; img[:, max(0, x - 8):x] = EDGE
    return img


def _run(hist, thr):
    """the contiguous run of bins above thr around the peak"""
    k = int(np.argmax(hist)); lo = hi = k
    while lo > 0 and hist[lo - 1] > thr: lo -= 1
    while hi < len(hist) - 1 and hist[hi + 1] > thr: hi += 1
    return lo, hi


def clean_sticker(a):
    """cM: the model drew a yellow sticker with made-up characters on the side panel; fill it from the panel around it."""
    Y0, X1 = 900, 260
    r = a[Y0:1080, 0:X1]; m = (r[..., 0] > 170) & (r[..., 1] > 140) & (r[..., 2] < 110)
    if m.sum() < 120: return a
    x0, x1 = _run(m.sum(0), 2); y0, y1 = _run(m[:, x0:x1 + 1].sum(1), 1)
    x0, x1, y0, y1 = max(0, x0 - 6), min(X1 - 1, x1 + 6), Y0 + y0 - 6, Y0 + y1 + 6
    a = a.copy(); top, bot = a[y0 - 3:y0 - 1].mean(0), a[y1 + 1:y1 + 3].mean(0)      # rows above and below the sticker
    k = np.linspace(0, 1, y1 - y0)[:, None, None]
    a[y0:y1, x0:x1] = (top[None, x0:x1] * (1 - k) + bot[None, x0:x1] * k)
    return a


def _dof_mask():
    """cB: 1 = keep sharp (the vehicle and the road), 0 = background with made-up shop signs, blurred like shallow focus"""
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    keep = np.clip((yy - 612) / 12 + 0.5, 0, 1) * np.clip((1000 - xx) / 14 + 0.5, 0, 1)
    keep = np.maximum(keep, np.clip((yy - 900) / 30 + 0.5, 0, 1))
    return keep[..., None]
DOF = _dof_mask()


def dof(a):
    im = Image.fromarray(a.astype(np.uint8)); s = im.resize((W // 11, H // 11), Image.BILINEAR).resize((W, H), Image.BICUBIC)
    return a * DOF + np.asarray(s, np.float32) * (1 - DOF)


def frame(t):
    cur = next((s for s in SHOTS if s[1] <= t < s[2]), SHOTS[-1]); i = SHOTS.index(cur)
    img = shot_img(cur, t)
    nxt = SHOTS[i + 1] if i + 1 < len(SHOTS) else None
    if nxt and nxt[0] in CARDS and t > cur[2] - WIPE:               # a card wipes in over the footage
        img = wipe(img, CARDS[nxt[0]](t), (t - cur[2] + WIPE) / WIPE)
    elif cur[0] in CARDS and nxt and t > cur[2] - WIPE:             # the footage wipes in over the card
        img = wipe(img, shot_img(nxt, t), (t - cur[2] + WIPE) / WIPE)
    km_card(img, t)
    return np.clip(img, 0, 255).astype(np.uint8)


def render(end, name):
    N = int(round(end * FPS))
    ff = subprocess.Popen([FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-framerate", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "slow", "-crf", "14", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
                           str(OUT / f"{name}_v.mp4")], stdin=subprocess.PIPE)
    for i in range(N): ff.stdin.write(frame(i / FPS).tobytes())
    ff.stdin.close(); ff.wait()
    ins, parts, labels = [], [], []
    for k, (nm, a, b, off) in enumerate(s for s in SHOTS if s[0] not in CARDS and s[1] < end):
        b = min(b, end); ins += ["-i", str(OUT / f"{nm}.mp4")]; ms = int(a * 1000)
        parts.append(f"[{k + 1}:a]atrim={off}:{off + b - a},asetpts=PTS-STARTPTS,afade=t=in:d=0.04,afade=t=out:st={b - a - 0.12}:d=0.12,adelay={ms}|{ms}[s{k}]")
        labels.append(f"[s{k}]")
    fc = ";".join(parts) + f";{''.join(labels)}amix=inputs={len(labels)}:normalize=0,apad=whole_dur={end}[m]"
    subprocess.run([FF, "-v", "error", "-y", "-i", str(OUT / f"{name}_v.mp4"), *ins, "-filter_complex", fc,
                    "-map", "0:v", "-map", "[m]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", str(OUT / f"{name}.mp4")], check=True)
    print("wrote", OUT / f"{name}.mp4", N, "frames")


if __name__ == "__main__":
    if sys.argv[1] == "still":
        for t in map(float, sys.argv[2:]): Image.fromarray(frame(t)).save(QC / f"still_{t:05.2f}.jpg", quality=90)
    else: render(float(sys.argv[2]), sys.argv[3])
