"""Picture for the Konkan NDuro 2.0 reel "Poora bazaar, ek dikki mein": AI shots + the 42 L card (real cut-out), 1080x1920 @ 30 fps.
Copied from the Andaaz E-Metro restaurant reel's pic.py; brand colours from the One Plug reel (palm green, sand).
  python pic.py still <t> [t...]      -> qc/still_<t>.jpg
  python pic.py render <end> <name>   -> out/<name>.mp4 (picture + the clips' own sound)"""
import subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from cast_paths import BACKEND, FFMPEG as FF

HERE = Path(__file__).parent; OUT = HERE / "out"; QC = HERE / "qc"; QC.mkdir(exist_ok=True)
FONTS = str(BACKEND.parent / "src/assets/fonts") + "/"
SANS = FONTS + "Poppins-SemiBold.ttf"; SERIF = FONTS + "CastSerif-Regular.ttf"
W, H, FPS = 1080, 1920, 30
GREEN = np.array([14, 59, 46], np.float32); SAND = (245, 240, 228); SAND_F = np.array(SAND, np.float32)

# ---- the cut (reel seconds). (clip, reel start, reel end, offset into the clip)
HOOK_OFF = 0.50                             # the seller's line runs 0.9-3.9 s in cHook
BOOT_IN = 3.50                              # (the first boot take, cBoot, was rejected: lettering on the panel, bags sticking out)
SHUT_IN = 7.50                              # cPack 0.15-4.15: bag, bread, coconut + bananas, all below the rim
CARD_IN = 9.30                              # cShut 0.70-2.50: the seat closes flush (thud at 1.4), two pats, she looks up and smiles
SAMPLE_END = 11.80
HILL_IN = 12.00                             # cHill: up the steep lane
JUNC_IN = 15.90                             # cJunc: stopped at the junction, pulls away (from 0.4 s in)
CHG_IN = 19.20                              # cCharge: evening, plugs in at the verandah socket
RIDE_IN = 24.00                             # cRide: rides out of her gate; "Poora bazaar, ek dikki mein."
END_IN = 27.00                              # end card
REEL_END = 33.00
SHOTS = [("cHook", 0.00, BOOT_IN, HOOK_OFF),
         ("cPack", BOOT_IN, SHUT_IN, 0.15),
         ("cShut", SHUT_IN, CARD_IN, 0.70),
         ("card", CARD_IN, HILL_IN, 0.0),
         ("cHill", HILL_IN, JUNC_IN, 0.0),
         ("cJunc", JUNC_IN, CHG_IN, 0.40),
         ("cCharge", CHG_IN, RIDE_IN, 0.0),
         ("cRide", RIDE_IN, END_IN, 0.20),
         ("end", END_IN, REEL_END, 0.0)]
V_NAME = BOOT_IN + 0.25                     # v_a "एनड्यूरो टू पॉइंट ओ की डिक्की में... सारा सामान आ जाता है।"
V_BOOT = CARD_IN + 0.30                     # v_b "पूरे बयालीस लीटर।"
NUM_AT, NUM_END = CARD_IN + 0.45, CARD_IN + 1.15   # 42 counts up as the voice says "बयालीस"
V_C = HILL_IN + 0.30                        # "सामान भरा हो... फिर भी चढ़ाई आराम से।"
V_D = JUNC_IN + 0.25                        # "रुककर चलना हो... तो एकदम झट से।"
V_E = CHG_IN + 0.35                         # "रात को घर पे चार्ज कर लो... एक चार्ज में निन्यानवे किलोमीटर।"
V_F = RIDE_IN + 0.25                        # "पूरा बाज़ार... एक डिक्की में।"
V_G = END_IN + 0.45                         # "कोंकण ग्रीनको, पनेलिम। फ्री टेस्ट राइड बुक कीजिए।"
BTN_AT = V_G + 2.40                         # the button lands on "फ्री टेस्ट राइड"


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


# ---- the 42 L card: palm green, the real NDuro 2.0 cut-out slides in, 42 counts up
def _scooter(width, dark_edges=True):
    im = Image.open(HERE / "brand" / "nduro2_cutout.png").convert("RGBA"); im = im.crop(im.getchannel("A").point(lambda v: 255 if v > 20 else 0).getbbox())
    im = im.resize((width, int(im.height * width / im.width)), Image.LANCZOS)
    a = np.asarray(im, np.float32) * np.array([1, 1, 1, 1 / 255], np.float32)
    a[..., 3] = np.clip((a[..., 3] - 0.20) / 0.72, 0, 1)        # the official cut-out's background is ~2-10 % white, not clear: drop it
    soft = a[..., 3] < 0.75
    if dark_edges: a[soft, :3] *= 0.12                           # half-clear edge pixels are light grey: darken them on the green
    low = np.zeros(a.shape[:2], bool); low[int(a.shape[0] * 0.70):] = True
    a[soft & low, 3] = 0                                         # and drop the cut-out's own ground shadow (SHADOW is drawn instead)
    return a
SCOOTER = _scooter(860)
GROUND_Y = 1690
_yy = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]
_xx = np.linspace(-1, 1, W, dtype=np.float32)[None, :, None]
BG_CARD = (GREEN * (1.15 - 0.35 * _yy)).repeat(W, 1)
_glow = np.exp(-((_xx * 0.9) ** 2 + ((_yy - 0.66) * 3.0) ** 2) * 1.6)        # soft light behind the scooter
BG_CARD = BG_CARD * (1 - 0.30 * _glow) + np.array([40, 110, 86], np.float32) * 0.30 * _glow
BG_CARD[GROUND_Y:] = GREEN * 0.72
SHADOW = np.zeros((90, 900, 4), np.float32)
_sx = np.linspace(-1, 1, 900)[None, :]; _sy = np.linspace(-1, 1, 90)[:, None]; SHADOW[..., 3] = np.clip(1 - (_sx ** 2 + _sy ** 2), 0, 1) ** 1.5 * 0.6
LABEL = sprite("LECTRIX  NDURO 2.0", SANS, 44, SAND, track=7)
CAPTION = sprite("boot space", SERIF, 104, SAND)
UNIT = sprite("L", SANS, 150, SAND)
DIGITS = {}


def num_sprite(n, size=330):
    if (n, size) not in DIGITS: DIGITS[(n, size)] = sprite(str(n), SANS, size, SAND)
    return DIGITS[(n, size)]


def card(t):
    img = BG_CARD.copy(); u = t - CARD_IN
    paste(img, LABEL, W / 2, 250, alpha=ease((u - 0.25) / 0.35))
    if t >= NUM_AT - 0.15:
        n = int(round(42 * ease((t - NUM_AT) / (NUM_END - NUM_AT)))) if t >= NUM_AT else 0
        a = ease((t - NUM_AT + 0.15) / 0.2); ns = num_sprite(max(n, 0))
        pop = 1 + 0.08 * max(0.0, 1 - abs(t - NUM_END - 0.08) / 0.12) if t > NUM_END else 1.0
        cx = W / 2 - 70; paste(img, ns, cx, 480, alpha=a, scale=pop)
        if t >= NUM_END:
            q = ease((t - NUM_END) / 0.22); paste(img, UNIT, cx + ns.shape[1] / 2 + 20, 530, alpha=q, anchor="l", scale=0.8 + 0.2 * q)
            paste(img, CAPTION, W / 2, 730 + 20 * (1 - q), alpha=q)
    v = ease((u - 0.10) / 0.65); vx = W / 2 + 820 * (1 - v)
    paste(img, SHADOW, vx, GROUND_Y + 6, alpha=v); paste(img, SCOOTER, vx, GROUND_Y + 34, anchor="b")
    return img


# ---- end card: sand, the Konkan logo big, the cut-out; the name, specs, dealer line and button text are CAST texts (editable)
def rounded(w, h, r, color, alpha=1.0):
    im = Image.new("L", (w * 2, h * 2), 0); ImageDraw.Draw(im).rounded_rectangle((0, 0, w * 2 - 1, h * 2 - 1), r * 2, fill=255)
    a = np.asarray(im.resize((w, h), Image.LANCZOS), np.float32) / 255
    rgba = np.zeros((h, w, 4), np.float32); rgba[..., :3] = color; rgba[..., 3] = a * alpha; return rgba


def _logo(width):
    im = Image.open(HERE / "brand" / "konkan_full_logo.png").convert("RGBA"); im = im.crop(im.getchannel("A").getbbox())
    im = im.resize((width, int(width * im.height / im.width)), Image.LANCZOS)
    return np.asarray(im, np.float32) * np.array([1, 1, 1, 1 / 255], np.float32)
LOGO = _logo(880)
SCOOTER_END = _scooter(740, dark_edges=False)
BG_END = (SAND_F * (1.02 - 0.08 * _yy)).repeat(W, 1)
END_GROUND = 1100
BTN_Y = 0.815 * H
BTN = rounded(900, 190, 95, tuple(GREEN.astype(int)))


def endcard(t):
    img = BG_END.copy(); u = t - END_IN
    la = ease((u - 0.05) / 0.4); paste(img, LOGO, W / 2, 250, alpha=la, scale=0.94 + 0.06 * la)
    v = ease((u - 0.15) / 0.55); vx = W / 2 + 760 * (1 - v)
    paste(img, SHADOW, vx, END_GROUND + 4, alpha=v * 0.45, scale=0.72); paste(img, SCOOTER_END, vx, END_GROUND + 26, anchor="b")
    if t >= BTN_AT:                                                  # the button (its text is a CAST item, so the number stays editable)
        q = ease((t - BTN_AT) / 0.2); paste(img, BTN, W / 2, BTN_Y, alpha=q, scale=0.92 + 0.08 * q)
    return img


CARDS = {"card": card, "end": endcard}

# ---- data labels on the proof shots: small, sans, top-left (the logo is top-right), a soft shadow instead of a box
from PIL import ImageFilter                                         # noqa: E402


def shadowed(text, size, color):
    sp = sprite(text, SANS, size, color); pad = 24
    a = np.pad(sp[..., 3], pad); blur = np.asarray(Image.fromarray((a * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(9)), np.float32) / 255
    out = np.zeros(a.shape + (4,), np.float32); out[..., 3] = np.clip(blur * 0.85, 0, 1)
    fa = np.pad(sp[..., 3], pad)[..., None]; out[..., :3] = np.pad(sp[..., :3], ((pad, pad), (pad, pad), (0, 0))) * fa
    out[..., 3] = np.maximum(out[..., 3], fa[..., 0]); return out
LABELS = [(HILL_IN, JUNC_IN, shadowed("16°", 104, (255, 255, 255)), shadowed("gradeability", 40, SAND)),
          (JUNC_IN, CHG_IN, shadowed("0–40 km/h", 84, (255, 255, 255)), shadowed("in 5.1 seconds", 40, SAND)),
          (CHG_IN, RIDE_IN, shadowed("99 km", 104, (255, 255, 255)), shadowed("on one charge*", 40, SAND))]


TL_SHADE = np.exp(-(((_xx + 1) / 1.05) ** 2 + (_yy / 0.16) ** 2))           # soft dark corner behind the label, no box


def labels(img, t):
    for a, b, big, cap in LABELS:
        if not (a + 0.25 <= t < b): continue
        q = ease((t - a - 0.25) / 0.3) * (1 - ease((t - b + 0.25) / 0.2)); dx = -30 * (1 - q)
        img *= 1 - 0.55 * q * TL_SHADE
        paste(img, big, 40 + dx, 170, alpha=q, anchor="l"); paste(img, cap, 44 + dx, 170 + big.shape[0] / 2 + 6, alpha=q * ease((t - a - 0.35) / 0.3), anchor="l")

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
    return fr[i].astype(np.float32) * (1 - SHADE)


WIPE = 0.35
EDGE = SAND_F


def wipe(img, other, p):
    """`other` slides in from the right over `img`, a thin sand edge in front."""
    x = int(W * (1 - ease(p)))
    if x < W: img[:, x:] = other[:, x:]; img[:, max(0, x - 8):x] = EDGE
    return img


def frame(t):
    cur = next((s for s in SHOTS if s[1] <= t < s[2]), SHOTS[-1]); i = SHOTS.index(cur)
    img = shot_img(cur, t)
    nxt = SHOTS[i + 1] if i + 1 < len(SHOTS) else None
    if nxt and nxt[0] in CARDS and t > cur[2] - WIPE:               # a card wipes in over the footage
        img = wipe(img, CARDS[nxt[0]](t), (t - cur[2] + WIPE) / WIPE)
    elif cur[0] in CARDS and nxt and t > cur[2] - WIPE:             # the footage wipes in over the card
        img = wipe(img, shot_img(nxt, t), (t - cur[2] + WIPE) / WIPE)
    labels(img, t)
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
