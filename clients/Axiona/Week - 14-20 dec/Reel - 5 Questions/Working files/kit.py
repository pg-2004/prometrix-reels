"""Shared drawing kit, copied from the Which Licence reel (its own docstring follows). Paths made machine-independent via cast_paths.
"""
"""Picture of the Axiona DHA reel's opening (30 fps, 1080x1920), rendered frame by frame:
  0 - B_AT          clip cA (break room, she scrolls and looks at the window)
  B_AT - WASH       clip cB (close-up, confused) under a slow darkening, while the jargon piles up above her head
  WASH - +0.6       the words scatter, the footage dissolves into Axiona navy
  LOGO -            the logo forms left to right along its swoosh, a gold shine passes, the star twinkles
Badge, subtitles and audio are added in CAST (tl.py). Clip sound is muxed into the picture file (volume set in CAST).
  python mid.py still <t> [t...]   -> out/qc/still_<t>.jpg
  python mid.py render <end> <name>"""
import math, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
HERE = Path(__file__).parent; OUT = HERE / "out"; QC = HERE / "qc"; QC.mkdir(parents=True, exist_ok=True)
from cast_paths import FFMPEG as FF, BACKEND
FONT = str(BACKEND.parent / "src/assets/fonts/Poppins-SemiBold.ttf")
FPS, W, H = 30, 1080, 1920
B_AT = 3.75                # cut to the close-up (just before "But") — timed to Ishan (v3); Irina v2 timing is in mid_irina_v2.py
B_OFF = 1.5                # shot B starts this far into its clip, so the forehead rub lands on "get stuck"
WASH = 11.90               # words scatter, navy comes in
LOGO = 12.35               # logo starts forming
DARK_AT = 5.65             # the room starts closing in at "DHA"
NAVY = np.array([3, 22, 52], np.float32); NAVY_HI = np.array([12, 44, 92], np.float32)

# jargon: (text, appear at, centre x, centre y, size px, opacity) — big = spoken by the narrator
WORDS = [("DHA", 5.65, 230, 330, 104, 1.0), ("DataFlow", 6.68, 745, 480, 92, 1.0), ("Exams", 7.50, 215, 600, 92, 1.0),
         ("Eligibility", 7.95, 860, 620, 54, 0.85), ("Prometric", 8.20, 190, 775, 54, 0.85), ("Sheryan", 8.42, 215, 465, 54, 0.85),
         ("Documents", 8.62, 700, 300, 92, 1.0), ("Good Standing", 8.98, 840, 790, 52, 0.85), ("Verification", 9.22, 190, 178, 52, 0.85),
         ("CBT", 9.46, 480, 178, 56, 0.85)]
POP = 0.24


def ease(x): x = min(1.0, max(0.0, x)); return 1 - (1 - x) ** 3


def clip_frames(name, n):
    raw = subprocess.run([FF, "-v", "error", "-i", str(OUT / f"{name}.mp4"), "-vf", "fps=30,scale=1080:1920:flags=lanczos",
                          "-frames:v", str(n), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    a = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
    if len(a) < n: a = np.concatenate([a, np.repeat(a[-1:], n - len(a), 0)])
    return a


def word_sprite(text, size, opacity):
    f = ImageFont.truetype(FONT, size); x0, y0, x1, y1 = f.getbbox(text); pad = 40
    w, h = x1 - x0 + 2 * pad, y1 - y0 + 2 * pad
    sh = Image.new("L", (w, h), 0); ImageDraw.Draw(sh).text((pad - x0, pad - y0 + 3), text, font=f, fill=200)
    sh = sh.filter(ImageFilter.GaussianBlur(9))
    tx = Image.new("L", (w, h), 0); ImageDraw.Draw(tx).text((pad - x0, pad - y0), text, font=f, fill=255)
    rgba = np.zeros((h, w, 4), np.float32)
    a_sh = np.asarray(sh, np.float32) / 255 * 0.75; a_tx = np.asarray(tx, np.float32) / 255
    a = a_tx + a_sh * (1 - a_tx)
    col = (np.array([255, 255, 255], np.float32) * a_tx[..., None]) / np.maximum(a, 1e-4)[..., None]
    rgba[..., :3] = col; rgba[..., 3] = a * opacity
    return rgba


SPRITES = [word_sprite(t, s, o) for t, _, _, _, s, o in WORDS]


def paste(img, rgba, cx, cy, scale=1.0, alpha=1.0, blur=0):
    if alpha <= 0.003: return
    sp = rgba
    if abs(scale - 1) > 0.004 or blur:
        h, w = sp.shape[:2]; nw, nh = max(2, int(w * scale)), max(2, int(h * scale))
        chans = [Image.fromarray(sp[..., k].astype(np.float32), "F").resize((nw, nh), Image.BICUBIC) for k in range(4)]
        if blur:   # float images can't be Gaussian-blurred in Pillow: down and up again
            f = 1 + blur / 2; sw, shh = max(2, int(nw / f)), max(2, int(nh / f))
            chans = [c.resize((sw, shh), Image.BILINEAR).resize((nw, nh), Image.BICUBIC) for c in chans]
        sp = np.stack([np.asarray(c) for c in chans], -1)
    h, w = sp.shape[:2]; x0, y0 = int(round(cx - w / 2)), int(round(cy - h / 2))
    xa, ya, xb, yb = max(0, x0), max(0, y0), min(W, x0 + w), min(H, y0 + h)
    if xa >= xb or ya >= yb: return
    s = sp[ya - y0:yb - y0, xa - x0:xb - x0]; a = np.clip(s[..., 3:4] * alpha, 0, 1)
    img[ya:yb, xa:xb] = img[ya:yb, xa:xb] * (1 - a) + s[..., :3] * a


def draw_words(img, t):
    for (text, at, cx, cy, size, op), sp in zip(WORDS, SPRITES):
        if t < at: continue
        k = ease((t - at) / POP); scale = 1.22 - 0.22 * k; alpha = k
        dy = -(t - at) * 7 + 3 * math.sin((t - at) * 1.3 + cx)          # slow float upward
        x, y = cx, cy + dy
        blur = 0
        if t >= WASH:                                                   # scatter outward from her head
            q = ease((t - WASH) / 0.55) ; vx, vy = cx - 540, cy - 640; n = max(1, math.hypot(vx, vy))
            x += vx / n * 700 * q * q; y += vy / n * 700 * q * q; alpha *= 1 - q; scale *= 1 + 0.35 * q; blur = int(6 * q)
        paste(img, sp, x, y, scale, alpha, blur)


# ── logo ─────────────────────────────────────────────────────────────────────
LOGO_IMG = np.asarray(Image.open(HERE / "brand" / "logo_alpha_from_ig.png").convert("RGBA"), np.float32)
LW = 880; LS = LW / LOGO_IMG.shape[1]
LOGO_S = np.stack([np.asarray(Image.fromarray(LOGO_IMG[..., k], "F").resize((LW, int(LOGO_IMG.shape[0] * LS)), Image.LANCZOS)) for k in range(4)], -1)
LOGO_S[..., 3] /= 255.0
LH = LOGO_S.shape[0]; LCX, LCY = 540, 900
STAR = (958 * LS, 88 * LS)      # star tip centre in the scaled logo


def background():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt(((xx - 540) / 900) ** 2 + ((yy - 880) / 1100) ** 2); k = np.clip(1 - r, 0, 1)[..., None] ** 1.6
    return NAVY * (1 - k) + NAVY_HI * k


BG = background()


def glow_sprite(radius):
    yy, xx = np.mgrid[-radius:radius + 1, -radius:radius + 1].astype(np.float32); d = np.sqrt(xx ** 2 + yy ** 2) / radius
    core = np.exp(-d ** 2 * 18); rays = (np.exp(-(xx / radius * 30) ** 2) + np.exp(-(yy / radius * 30) ** 2)) * np.clip(1 - d, 0, 1)
    a = np.clip(core + 0.7 * rays, 0, 1)
    rgba = np.zeros(a.shape + (4,), np.float32); rgba[..., :3] = np.array([255, 226, 150], np.float32); rgba[..., 3] = a
    return rgba


GLOW = glow_sprite(120)


def draw_logo(img, t):
    if t < LOGO: return
    s = 0.955 + 0.045 * ease((t - LOGO) / 3.4)
    lw, lh = int(LW * s), int(LH * s)
    L = np.stack([np.asarray(Image.fromarray(LOGO_S[..., k], "F").resize((lw, lh), Image.BICUBIC)) for k in range(4)], -1) if abs(s - 1) > 0.002 else LOGO_S
    lw, lh = L.shape[1], L.shape[0]
    # reveal sweeps left -> right with a soft edge (follows the swoosh); tagline rows fade in after
    p = ease((t - LOGO) / 0.85); edge = 170
    xs = np.arange(lw, dtype=np.float32); front = -edge + (lw + 2 * edge) * p
    m = np.clip((front - xs) / edge, 0, 1)[None, :]
    rows = np.arange(lh, dtype=np.float32)[:, None] / lh
    tag = rows > 0.60; m = np.where(tag, np.clip((t - LOGO - 0.55) / 0.6, 0, 1), m)
    a = np.clip(L[..., 3] * m, 0, 1)
    col = L[..., :3].copy()
    # gold shine band passing across once the logo has formed
    sp = (t - LOGO - 0.95) / 0.75
    if 0 <= sp <= 1:
        bx = -200 + (lw + 400) * sp; band = np.exp(-((xs[None, :] - bx - (rows * lh - lh / 2) * 0.35) / 60) ** 2)
        col = np.clip(col + band[..., None] * np.array([120, 95, 40], np.float32), 0, 255)
    x0, y0 = int(LCX - lw / 2), int(LCY - lh / 2)
    img[y0:y0 + lh, x0:x0 + lw] = img[y0:y0 + lh, x0:x0 + lw] * (1 - a[..., None]) + col * a[..., None]
    # star twinkle
    tw = t - LOGO - 0.70
    if 0 <= tw <= 1.2:
        g = math.sin(min(1, tw / 1.2) * math.pi); paste(img, GLOW, x0 + STAR[0] * s, y0 + STAR[1] * s, 0.5 + 0.7 * g, 0.9 * g)


def frame(t, cA, cB):
    i = int(round(t * FPS))
    if t < B_AT: img = cA[min(i, len(cA) - 1)].astype(np.float32)
    else:
        img = cB[min(i - int(round(B_AT * FPS)) + int(round(B_OFF * FPS)), len(cB) - 1)].astype(np.float32)
        dark = 0.34 * ease((t - DARK_AT) / 5.5) if t > DARK_AT else 0.0          # the room closes in as the words pile up
        if dark: img = img * (1 - dark) + np.array([4, 10, 24], np.float32) * dark
    if B_AT <= t < WASH + 0.8: draw_words(img, t)
    if t >= WASH:
        q = ease((t - WASH) / 0.6)
        img = img * (1 - q) + BG * q
        draw_logo(img, t)
    return np.clip(img, 0, 255).astype(np.uint8)


def load(end):
    cA = clip_frames("cA", int(round(B_AT * FPS)))
    cB = clip_frames("cB", int(round((min(end, WASH + 0.8) - B_AT + B_OFF) * FPS)) + 2)
    return cA, cB


def render(end, name):
    N = int(round(end * FPS)); cA, cB = load(end)
    ff = subprocess.Popen([FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-framerate", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "slow", "-crf", "14", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
                           str(OUT / f"{name}_v.mp4")], stdin=subprocess.PIPE)
    for i in range(N): ff.stdin.write(frame(i / FPS, cA, cB).tobytes())
    ff.stdin.close(); ff.wait()
    # clip sound: cA under shot A, cB under shot B, faded into the logo
    subprocess.run([FF, "-v", "error", "-y", "-i", str(OUT / f"{name}_v.mp4"), "-i", str(OUT / "cA.mp4"), "-i", str(OUT / "cB.mp4"),
                    "-filter_complex",
                    f"[1:a]atrim=0:{B_AT},afade=t=out:st={B_AT - 0.08}:d=0.08[a];"
                    f"[2:a]atrim={B_OFF}:{WASH + 0.6 - B_AT + B_OFF},asetpts=PTS-STARTPTS,afade=t=in:d=0.06,afade=t=out:st={WASH - B_AT}:d=0.6,adelay={int(B_AT * 1000)}|{int(B_AT * 1000)}[b];"
                    f"[a][b]amix=inputs=2:normalize=0,apad=whole_dur={end}[m]",
                    "-map", "0:v", "-map", "[m]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", str(OUT / f"{name}.mp4")], check=True)
    print("wrote", OUT / f"{name}.mp4", N, "frames")


if __name__ == "__main__":
    if sys.argv[1] == "still":
        ts = [float(x) for x in sys.argv[2:]]; cA, cB = load(max(ts) + 0.1)
        for t in ts: Image.fromarray(frame(t, cA, cB)).save(QC / f"still_{t:05.2f}.jpg", quality=90)
        print("stills", ts)
    else: render(float(sys.argv[2]), sys.argv[3])
