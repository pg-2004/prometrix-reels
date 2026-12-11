"""Picture for the Andaaz E-Metro restaurant reel: AI shots + the title card (real cut-out) + the run chip, 1080x1920 @ 30 fps.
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
R4B = 22.40; R5 = 23.65                     # run 4 is two angles: Omni cross-dissolved between them at 2.17-2.71 s, so those frames are cut out
J0 = round(R5 + 3.20, 2)                            # run 5 stops before the shop's printed rice sack comes into view (3.25 s)
J_OFF = 0.25; J1 = round(J0 + 4.35, 2)              # joke: her line 0.40-1.70, his 2.40-3.60, her laugh and the tea to 4.6 (clip seconds)
N1 = round(J1 + 4.30, 2)                            # the first reel's night clip cN, its first 4.3 s
SPEC_IN = N1; SPEC_OUT = round(SPEC_IN + 7.40, 2)
END_IN = SPEC_OUT; REEL_END = round(END_IN + 6.20, 2)
SHOTS = [("cK", 0.00, 4.50, 0.00),          # hook: the owner's list ends at 4.15 s
         ("card", 4.50, 9.50, 0.0),
         ("cR1", 9.50, 13.10, 0.10),        # run 1: milk
         ("cR2", 13.10, 16.70, 0.00),       # run 2: bread
         ("cR3", 16.70, 20.30, 0.00),       # run 3: vegetables
         ("cR4", 20.30, R4B, 0.00),         # run 4: catering, she takes the first container
         ("cR4", R4B, R5, 2.75),            #        the second angle: he hands the next one to her colleague
         ("cR5", R5, J0, 0.00),             # run 5: stock, taps the canopy, drives off
         ("cJ", J0, J1, J_OFF),             # "Kya hua? Charge khatam?" / "Gaadi ka nahi... mera!"
         ("cN", J1, N1, 0.00),              # night: plugs in at home
         ("spec", SPEC_IN, SPEC_OUT, 0.0),
         ("end", END_IN, REEL_END, 0.0)]
TITLE_IN = 4.50                             # navy panel wipes in over the hook
V1 = 4.65                                   # the first reel's v1 take; it started 0.15 s after the card, as there
NUM_AT, NUM_END = V1 + 2.65, V1 + 3.50      # "एक सौ अस्सी"
ONE_CHARGE_AT = V1 + 1.65                   # "एक चार्ज में"
RUNS = [(9.50, "6:30 AM", 1), (13.10, "7:15 AM", 2), (16.70, "8:30 AM", 3), (20.30, "1:00 PM", 4), (R5, "5:00 PM", 5)]
N_RUNS = 5
CHIP_IN, CHIP_OUT = 9.70, J0 - 0.35         # the day's runs are over before the joke
V7 = round(SPEC_IN + 0.30, 2)                        # the first reel's v7 take: पचास 0.0, तीन 1.48, और 4.83
FACTS = [(V7 - 0.10, "50", 300, "km/h", "top speed"),
         (V7 + 1.38, "3 years", 230, "", "or 1 lakh km warranty"),
         (V7 + 4.73, "Easy finance", 150, "", "from leading banks")]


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
FACT_SPR = [(num_sprite(big, size), sprite(unit, SANS, 96) if unit else None, sprite(cap, SERIF, 88)) for _, big, size, unit, cap in FACTS]  # noqa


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
BTN_AT, BTN_Y = END_IN + 2.60, 0.80 * H                # the button lands on "कोंकण ग्रीनको" (end VO at END_IN + 0.40)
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


# ---- run chip (top-left, sans: it's data): the clock, "Run N", and five dots that fill as the runs go by
CHIP = rounded(252, 170, 30, tuple(NAVY.astype(int)), 0.92)
CLOCKS = {c: sprite(c, SANS, 34, (180, 214, 222), track=2) for _, c, _ in RUNS}
RUN_TXT = {n: sprite(f"Run {n}", SANS, 64) for _, _, n in RUNS}
DOT_ON = rounded(22, 22, 11, LIME); DOT_OFF = rounded(22, 22, 11, (90, 115, 140))


def run_chip(img, t):
    if t < CHIP_IN or t > CHIP_OUT + 0.3: return
    a = ease((t - CHIP_IN) / 0.3) * (1 - ease((t - CHIP_OUT) / 0.3)); x = 46 - 60 * (1 - a); y = 70
    paste(img, CHIP, x, y + 85, alpha=a, anchor="l")
    t0, clock, n = [r for r in RUNS if t >= r[0]][-1]
    pop = 1 + 0.10 * max(0.0, 1 - abs(t - t0 - 0.12) / 0.12) if t0 > CHIP_IN else 1.0
    paste(img, CLOCKS[clock], x + 26, y + 38, alpha=a, anchor="l")
    paste(img, RUN_TXT[n], x + 26, y + 92, alpha=a, anchor="l")
    for k in range(N_RUNS):
        on = k < n; dot = DOT_ON if on else DOT_OFF
        paste(img, dot, x + 37 + k * 34, y + 144, alpha=a, scale=pop if k == n - 1 else 1.0)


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
    run_chip(img, t)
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
