"""Picture of the Axiona "which licence is yours" reel. 30 fps, 1080x1920, pure motion graphics, rendered frame by frame.
  0 - Q          HOOK: the five acronyms slam in on Ishan's words and pile up
  Q - BOARD      they fly to the right into dim chips; a gold "?" lands, then turns into a map pin
  BOARD - FOLD   board titled "Where do you want to work?": each place slides in, a gold line draws, its chip lights gold
  K1             "own exam" / "own process" tags
  FOLD - END     the board leaves, the Axiona logo forms (kit.draw_logo) and stays for the end card
The badge, "Which one is yours?", the bottom line and the end-card CTA/button/handle are CAST items (tl.py).
  python lic.py still <t>...      python lic.py render <name>"""
import math, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import kit
from kit import FF, FPS, W, H, OUT, QC, BG, ease, paste, GLOW

SANS = kit.FONT
SERIF = "d:/My Agent/CAST/src/assets/fonts/CastSerif-Regular.ttf"
GOLD = (219, 162, 51); NAVY_TXT = (3, 22, 52); DIM = (150, 165, 190); MUTED = (200, 212, 230)

# ── timing (seconds on the reel; from Ishan's word alignment, see tl.py AT) ──────────────────────────
SLAM = [0.50, 1.42, 2.46, 3.50, 4.58]           # DHA DOH MOH SCFHS OMSB said in the hook
Q = 5.70                                        # "Which one is yours?" - acronyms fly to the chip column
QMARK = 6.18                                    # gold "?" lands on "yours"
PIN = 8.23                                      # "one thing" - the ? becomes a pin
TITLE_AT = 9.06                                 # "where you want to work"
ROWS = [  # place, note, place appears, chip lights
    ("Dubai", None, 10.80, 11.94),
    ("Abu Dhabi", "formerly HAAD", 12.80, 13.88),
    ("Northern Emirates", None, 15.02, 16.39),
    ("Saudi Arabia", None, 17.45, 18.73),
    ("Oman", None, 20.98, 21.80),
]
ACR = ["DHA", "DOH", "MOH", "SCFHS", "OMSB"]
TAGS = [("Its own exam", 24.42), ("Its own process", 25.53)]
FOLD = 26.25                                    # board leaves
LOGO_AT = 26.55
END = 35.80

kit.LOGO = LOGO_AT; kit.LCY = 760                # the logo forms where the end card keeps it

# ── layout ───────────────────────────────────────────────────────────────────
TITLE_Y = 390; ROW_Y0 = 610; ROW_DY = 205
PLACE_X = 150                                    # left edge of the place names
CHIP_CX, CHIP_W, CHIP_H = 870, 300, 124
PIN_X = 88
HOOK_POS = [(330, 560), (750, 760), (320, 960), (720, 1170), (390, 1380)]
HOOK_TILT = [-4, 3, -2, 4, -3]


def sprite(txt, font, size, color=(255, 255, 255), shadow=0.0, angle=0.0):
    f = ImageFont.truetype(font, size); x0, y0, x1, y1 = f.getbbox(txt); pad = 40
    w, h = x1 - x0 + 2 * pad, y1 - y0 + 2 * pad
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).text((pad - x0, pad - y0), txt, font=f, fill=255)
    if angle: m = m.rotate(angle, resample=Image.BICUBIC, expand=True)
    a = np.asarray(m, np.float32) / 255
    rgba = np.zeros(a.shape + (4,), np.float32); rgba[..., :3] = np.array(color, np.float32); rgba[..., 3] = a
    if shadow:
        s = np.asarray(m.filter(ImageFilter.GaussianBlur(14)), np.float32) / 255 * shadow
        al = a + s * (1 - a); rgba[..., :3] = np.array(color, np.float32) * (a / np.maximum(al, 1e-4))[..., None]; rgba[..., 3] = al
    return rgba


def rounded(w, h, r, color, alpha=1.0, ring=0):
    m = Image.new("L", (w * 2, h * 2), 0); d = ImageDraw.Draw(m)
    d.rounded_rectangle((0, 0, w * 2 - 1, h * 2 - 1), radius=r * 2, fill=255)
    if ring: d.rounded_rectangle((ring * 2, ring * 2, w * 2 - 1 - ring * 2, h * 2 - 1 - ring * 2), radius=(r - ring) * 2, fill=0)
    a = np.asarray(m.resize((w, h), Image.LANCZOS), np.float32) / 255 * alpha
    rgba = np.zeros((h, w, 4), np.float32); rgba[..., :3] = np.array(color, np.float32); rgba[..., 3] = a; return rgba


def pin_sprite(size=96):
    s = size * 4; im = Image.new("L", (s, int(s * 1.35)), 0); d = ImageDraw.Draw(im)
    r = s * 0.42; cx, cy = s / 2, s * 0.46
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=255)
    d.polygon([(cx - r * 0.78, cy + r * 0.62), (cx + r * 0.78, cy + r * 0.62), (cx, s * 1.32)], fill=255)
    d.ellipse((cx - r * 0.42, cy - r * 0.42, cx + r * 0.42, cy + r * 0.42), fill=0)
    a = np.asarray(im.resize((size, int(size * 1.35)), Image.LANCZOS), np.float32) / 255
    rgba = np.zeros(a.shape + (4,), np.float32); rgba[..., :3] = np.array(GOLD, np.float32); rgba[..., 3] = a; return rgba


HOOK_SPR = [sprite(t, SANS, 170, shadow=0.55, angle=a) for t, a in zip(ACR, HOOK_TILT)]
CHIP_TXT_DIM = [sprite(t, SANS, 62, DIM) for t in ACR]
CHIP_TXT_ON = [sprite(t, SANS, 62, NAVY_TXT) for t in ACR]
CHIP_OFF = rounded(CHIP_W, CHIP_H, 34, DIM, 1.0, ring=4)
CHIP_ON = rounded(CHIP_W, CHIP_H, 34, GOLD)
QM = sprite("?", SERIF, 420, GOLD, shadow=0.4)
PIN_S = pin_sprite(96)
TITLE = sprite("Where do you want to work?", SERIF, 78)
PLACES = []
for name, note, _, _ in ROWS:
    size = 74
    while ImageFont.truetype(SERIF, size).getlength(name) > CHIP_CX - CHIP_W / 2 - PLACE_X - 70: size -= 2
    PLACES.append(sprite(name, SERIF, size))
NOTE = sprite("formerly HAAD", SANS, 34, MUTED)
TAG_SPR = [(sprite(t, SANS, 44, (255, 255, 255)), rounded(int(ImageFont.truetype(SANS, 44).getlength(t)) + 76, 92, 46, (255, 255, 255), 1.0, ring=3))
           for t, _ in TAGS]
TAG_Y = ROW_Y0 + 4 * ROW_DY + 175


def row_y(i): return ROW_Y0 + i * ROW_DY


def backdrop(t):
    img = BG.copy()
    yy = np.linspace(0, 1, H, dtype=np.float32)[:, None]; xx = np.linspace(0, 1, W, dtype=np.float32)[None, :]
    k = (t % 12) / 12
    glow = np.exp(-(((xx - (0.15 + 0.7 * k)) / 0.4) ** 2 + ((yy - 0.42) / 0.55) ** 2)) * 0.09
    return img + glow[..., None] * np.array([90, 120, 170], np.float32)


def back_out(x, s=1.7):
    x = min(1.0, max(0.0, x)); x -= 1; return 1 + (s + 1) * x ** 3 + s * x ** 2


def shake(t):
    """small decaying camera jolt after each slam"""
    dx = dy = 0.0
    for s in SLAM:
        u = t - s
        if 0 <= u < 0.35: a = 14 * (1 - u / 0.35) ** 2; dx += a * math.sin(u * 70); dy += a * math.cos(u * 55)
    return dx, dy


def hook_and_fly(img, t):
    dx, dy = shake(t)
    fly = ease((t - Q) / 0.75) if t >= Q else 0.0
    for i, (s, (hx, hy)) in enumerate(zip(SLAM, HOOK_POS)):
        if t < s: continue
        k = back_out((t - s) / 0.22); sc = 1.55 - 0.55 * k
        a = min(1.0, (t - s) / 0.08)
        if i < len(SLAM) - 1 and t > SLAM[i + 1]: a *= 0.55 + 0.45 * math.exp(-(t - SLAM[i + 1]) * 3)   # older words step back a little
        cx, cy = hx + dx, hy + dy
        if fly <= 0:
            paste(img, HOOK_SPR[i], cx, cy, sc, a)
            if t - s < 0.25: paste(img, GLOW, cx, cy, 0.9, 0.55 * (1 - (t - s) / 0.25))
        else:   # fly to the chip column, shrinking; chips fade in under them
            f = ease((t - Q - 0.06 * i) / 0.7)
            x = hx + (CHIP_CX - hx) * f; y = hy + (row_y(i) - hy) * f
            paste(img, HOOK_SPR[i], x, y, 1 - 0.64 * f, a * (1 - ease(f / 0.45)), blur=int(4 * f))
            paste(img, CHIP_TXT_DIM[i], x, y, 1.0, ease((f - 0.55) / 0.45))


def chips(img, t, out=0.0):
    for i in range(5):
        y = row_y(i); on = ROWS[i][3]; x = CHIP_CX - 700 * out ** 2; fa = 1 - out
        fin = ease((t - Q - 0.06 * i - 0.35) / 0.45)
        if t < on:
            paste(img, CHIP_OFF, x, y, 1.0, fin * fa * 0.55)
            if t >= Q + 0.75 + 0.06 * i: paste(img, CHIP_TXT_DIM[i], x, y, 1.0, fa)
        else:
            p = ease((t - on) / 0.25); sc = 1 + 0.10 * math.sin(min(1, (t - on) / 0.32) * math.pi)
            paste(img, CHIP_OFF, x, y, 1.0, (1 - p) * 0.55 * fa); paste(img, CHIP_ON, x, y, sc, p * fa)
            paste(img, CHIP_TXT_DIM[i], x, y, 1.0, (1 - p) * fa); paste(img, CHIP_TXT_ON[i], x, y, sc, p * fa)
            paste(img, GLOW, x, y, 0.9, 0.6 * math.sin(min(1, (t - on) / 0.6) * math.pi) * fa)


def board(img, t, out=0.0):
    fa = 1 - out
    if t >= TITLE_AT:
        a = ease((t - TITLE_AT) / 0.5) * fa; paste(img, TITLE, 540, TITLE_Y - 30 * (1 - ease((t - TITLE_AT) / 0.5)) - 200 * out ** 2, 1.0, a)
    for i, (name, note, appear, on) in enumerate(ROWS):
        if t < appear: continue
        y = row_y(i); q = ease((t - appear) / 0.4); sx = -500 * out ** 2 * (1 + 0.15 * i)
        pw = PLACES[i].shape[1]
        paste(img, PLACES[i], PLACE_X + pw / 2 - 40 + 50 * (1 - q) + sx, y, 1.0, q * fa)
        # gold line from the place to its chip
        x_a = PLACE_X + pw - 80 + 24; x_b = CHIP_CX - CHIP_W / 2 - 18
        if t >= on - 0.30 and x_b > x_a:
            lp = ease((t - (on - 0.30)) / 0.30); xe = int(x_a + (x_b - x_a) * lp)
            ya, yb = int(y - 2), int(y + 3)
            x0, x1 = int(x_a + sx), int(xe + sx)
            if x1 > max(0, x0): img[ya:yb, max(0, x0):x1] = img[ya:yb, max(0, x0):x1] * (1 - 0.9 * fa) + np.array(GOLD, np.float32) * 0.9 * fa
        if note and t >= on:
            na = ease((t - on - 0.15) / 0.35) * fa; paste(img, NOTE, PLACE_X + NOTE.shape[1] / 2 - 40 + sx, y + 72, 1.0, na)


def pin_and_q(img, t, out=0.0):
    if QMARK <= t < PIN + 0.3:
        k = back_out((t - QMARK) / 0.3); a = min(1, (t - QMARK) / 0.1) * (1 - ease((t - PIN) / 0.3))
        paste(img, QM, 330, 960, 0.6 + 0.4 * k, a)
    if t >= PIN:
        # the pin drops where the ? was, then steps down beside the row being named
        if t < ROWS[0][2]:
            d = ease((t - PIN) / 0.45); x, y = 330, 960 - 260 * (1 - d) - 18 * abs(math.sin(min(1, (t - PIN - 0.45) / 0.5) * math.pi)) * (t > PIN + 0.45)
            sc = 1.6
            if t > ROWS[0][2] - 0.5:   # glide to row 1
                g = ease((t - (ROWS[0][2] - 0.5)) / 0.5); x = 330 + (PIN_X - 330) * g; y = y + (row_y(0) - 8 - y) * g; sc = 1.6 - 0.6 * g
            paste(img, PIN_S, x, y, sc, min(1, (t - PIN) / 0.15))
        else:
            cur = max(i for i, r in enumerate(ROWS) if t >= r[2] - 0.35)
            y = row_y(cur) - 8
            if cur > 0:
                g = ease((t - (ROWS[cur][2] - 0.35)) / 0.35); y = row_y(cur - 1) - 8 + ROW_DY * g
            paste(img, PIN_S, PIN_X - 600 * out ** 2, y, 1.0, 1 - out)


def tags(img, t, out=0.0):
    widths = [b.shape[1] for _, b in TAG_SPR]; gap = 30; total = sum(widths) + gap; x = 540 - total / 2
    for (txt, box), (_, at), w in zip(TAG_SPR, TAGS, widths):
        if t >= at:
            k = back_out((t - at) / 0.3); a = min(1, (t - at) / 0.12) * (1 - out)
            paste(img, box, x + w / 2, TAG_Y + 20 * (1 - k) + 300 * out ** 2, 1.0, a * 0.9)
            paste(img, txt, x + w / 2, TAG_Y + 20 * (1 - k) + 300 * out ** 2, 1.0, a)
        x += w + gap


def frame(t):
    img = backdrop(t)
    out = ease((t - FOLD) / 0.55) if t >= FOLD else 0.0
    if out < 1:
        if t < Q + 1.0: hook_and_fly(img, t)
        if t >= Q + 0.35: chips(img, t, out)
        pin_and_q(img, t, out); board(img, t, out); tags(img, t, out)
    if t >= LOGO_AT - 0.01: kit.draw_logo(img, t)
    return np.clip(img, 0, 255).astype(np.uint8)


def render(name):
    N = int(round(END * FPS))
    ff = subprocess.Popen([FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-framerate", str(FPS), "-i", "-",
                           "-f", "lavfi", "-i", f"anullsrc=r=44100:cl=stereo", "-t", str(END),
                           "-c:v", "libx264", "-preset", "slow", "-crf", "14", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest",
                           "-movflags", "+faststart", str(OUT / f"{name}.mp4")], stdin=subprocess.PIPE)
    for i in range(N): ff.stdin.write(frame(i / FPS).tobytes())
    ff.stdin.close(); ff.wait(); print("wrote", OUT / f"{name}.mp4", N, "frames")


if __name__ == "__main__":
    if sys.argv[1] == "still":
        for x in sys.argv[2:]:
            t = float(x); Image.fromarray(frame(t)).save(QC / f"s_{t:05.2f}.jpg", quality=88)
        print("stills", sys.argv[2:])
    else: render(sys.argv[2])
