"""Creative Hands Gold Foil teaser v2: beat-cut edit on the owner's music (out/owner_music.mp3, 9.40 s).
Renders the picture locally (1080x1920, 30 fps, no audio) -> out/beat_edit.mp4 ; music is added in CAST.
  python render.py            (full)      python render.py 3.2 6.5   (preview stills at those times -> qc/still_<t>.png)

Music map (measured): silence to 0.52, hits 0.52 1.01 1.44 2.31 3.20 3.87 4.54 5.24, dip 6.00-6.30, DROP 6.30, hits 7.79 8.12 8.57."""
import subprocess, sys, math, random
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = Path(__file__).parent
WA = HERE.parents[2] / "Reel - Workshop Awareness" / "Working files" / "v2" / "out"     # earlier paid clips (pencil, glue, sheet, rub, brush, reveal)
GFX = HERE.parent / "graphics"
FF = "D:/My Agent/CAST/backend/venv/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v7.1.exe"
W, H, FPS, DUR = 1080, 1920, 30, 9.4
NF = round(DUR * FPS)
F = lambda n, s: ImageFont.truetype(f"C:/Windows/Fonts/{n}", s)

# ---------------- picture segments: (edit start, edit end, clip file, source start, source end)
SEG = [
    (0.00, 1.44, HERE / "out" / "phone.mp4", 0.03, 0.75),   # slow-mo flip, phone lands face down exactly on 1.44
    (1.44, 2.31, HERE / "out" / "phone.mp4", 0.75, 2.95),   # ramp: slides it away, hand reaches for the gold
    (2.31, 3.20, WA / "A.mp4", 0.6, 3.6),                   # pencil drawing
    (3.20, 3.87, WA / "B.mp4", 1.6, 3.6),                   # glue on the lines
    (3.87, 4.54, WA / "C.mp4", 1.2, 3.4),                   # gold sheet laid
    (4.54, 5.24, WA / "D.mp4", 3.0, 5.7),                   # rub + peel: the gold design appears
    (5.24, 6.00, WA / "E.mp4", 2.4, 4.9),                   # brush sweeps the dust
    (6.00, 6.30, WA / "F.mp4", 0.4, 1.9),                   # pull-back, darkening (anticipation)
]
KICKS = [0.52, 1.01, 1.44, 2.31, 3.20, 3.87, 4.54, 5.24]
DROP = 6.30

# ---------------- text
INK = (255, 255, 255)
def gold_fill(mask, t, sweep=True):
    w, h = mask.size; y = np.linspace(0, 1, h)[:, None]
    top, mid, bot = np.array([255, 240, 160.]), np.array([212, 160, 48.]), np.array([255, 222, 120.])
    col = np.where(y < 0.5, top + (mid - top) * (y / 0.5), mid + (bot - mid) * ((y - 0.5) / 0.5))   # (h, 3)
    g = np.broadcast_to(col[:, None, :], (h, w, 3)).copy()
    if sweep:                                              # moving diagonal shine
        xx = np.arange(w)[None, :] + np.arange(h)[:, None] * 0.4
        c = ((t * 1.1) % 1.6 - 0.3) * (w + h * 0.4)
        band = np.clip(1 - np.abs(xx - c) / (w * 0.08), 0, 1)[..., None]
        g = g + (255 - g) * band * 0.85
    im = Image.fromarray(np.clip(g, 0, 255).astype("uint8")).convert("RGBA"); im.putalpha(mask); return im


def text_sprite(text, font, gold=False, t=0.0):
    f = font; d = ImageDraw.Draw(Image.new("L", (1, 1))); bb = d.textbbox((0, 0), text, font=f)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]; pad = 40
    mask = Image.new("L", (tw + 2 * pad, th + 2 * pad), 0); ImageDraw.Draw(mask).text((pad - bb[0], pad - bb[1]), text, font=f, fill=255)
    sh = Image.new("RGBA", mask.size, (0, 0, 0, 0)); sh.putalpha(mask.filter(ImageFilter.GaussianBlur(10)).point(lambda v: int(v * 0.85)))
    fill = gold_fill(mask, t) if gold else Image.new("RGBA", mask.size, INK + (255,))
    if not gold: fill.putalpha(mask)
    out = Image.new("RGBA", (mask.width, mask.height + 8), (0, 0, 0, 0)); out.alpha_composite(sh, (0, 8)); out.alpha_composite(fill, (0, 0))
    if gold:                                                # thin dark edge so gold reads on gold footage
        edge = Image.new("RGBA", mask.size, (60, 20, 10, 0)); edge.putalpha(mask.filter(ImageFilter.MaxFilter(5)).point(lambda v: int(v * 0.9)))
        o2 = Image.new("RGBA", out.size, (0, 0, 0, 0)); o2.alpha_composite(sh, (0, 8)); o2.alpha_composite(edge, (0, 0)); o2.alpha_composite(fill, (0, 0)); out = o2
    return out


BIG = F("georgiab.ttf", 150); MID = F("georgiab.ttf", 104); ITAL = F("georgiaz.ttf", 96); HUGE = F("georgiab.ttf", 185)
# (start, end, [(text, font, gold, y_center)])
TEXT = [
    (0.52, 1.44, [("PUT", BIG, False, 1300)]),
    (1.01, 1.44, [("THAT PHONE", MID, False, 1440)]),
    (1.44, 2.31, [("DOWN.", HUGE, True, 1360)]),
    (2.31, 6.10, [("and make", ITAL, False, 1290)]),
    (3.20, 6.10, [("something", ITAL, False, 1400)]),
    (4.54, 6.10, [("that SHINES", MID, True, 1540)]),
]


def pop(dt):
    if dt < 0: return 0, 0
    s = 1 + 0.32 * max(0.0, 1 - dt / 0.14) ** 2
    return s, min(1.0, dt / 0.05)


# ---------------- poster section
POSTER = Image.open(GFX / "poster_no_slot.png").convert("RGB")
END_BG = Image.open(GFX / "end_frame.png").convert("RGB")
PW = W; PH = int(POSTER.height * PW / POSTER.width); PY0 = 40
BG_BLUR = END_BG.copy(); ImageDraw.Draw(BG_BLUR)
# background without the poster + details: rebuild from a blurred, darkened poster
sc = max(W / POSTER.width, H / POSTER.height)
BG_BLUR = POSTER.resize((int(POSTER.width * sc), int(POSTER.height * sc))).crop((0, 0, W, H)).filter(ImageFilter.GaussianBlur(36))
BG_BLUR = Image.eval(BG_BLUR, lambda v: int(v * 0.5))
POSTER_R = POSTER.resize((PW, PH), Image.LANCZOS)
random.seed(4)
GLITTER = [(random.uniform(0, W), random.uniform(0, PY0 + PH), random.uniform(1.5, 5.5), random.uniform(0, 6.28), random.uniform(10, 40)) for _ in range(170)]
YY = PY0 + PH + 28
ADDR = text_sprite("D-244, Vivek Vihar, Phase-1, Delhi 110095", F("times.ttf", 46))
LABEL = text_sprite("For enquiry and booking", F("timesi.ttf", 32))
AI = text_sprite("Some scenes in this video were made with AI", F("timesi.ttf", 26))


def pill(glint):
    bw, bh = 700, 104; im = Image.new("RGBA", (bw + 20, bh + 30), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle([10, 18, bw + 10, bh + 18], 52, fill=(0, 0, 0, 140)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
    d.rounded_rectangle([10, 8, bw + 10, bh + 8], 52, fill=(244, 200, 90, 255))
    f = F("timesbd.ttf", 72); t = "98106 42551"; tw = d.textlength(t, font=f); d.text((10 + (bw - tw) / 2, 8 + 12), t, font=f, fill=(70, 8, 18, 255))
    if glint is not None:
        g = Image.new("L", im.size, 0); gd = ImageDraw.Draw(g); x = -150 + glint * (bw + 300)
        gd.polygon([(x, 0), (x + 60, 0), (x - 20, im.height), (x - 80, im.height)], fill=170)
        m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rounded_rectangle([10, 8, bw + 10, bh + 8], 52, fill=255)
        from PIL import ImageChops
        g = ImageChops.multiply(g, m); white = Image.new("RGBA", im.size, (255, 255, 255, 0)); white.putalpha(g); im.alpha_composite(white)
    return im


def paste_center(base, spr, cx, cy, s=1.0, a=1.0):
    if s != 1.0: spr = spr.resize((max(1, int(spr.width * s)), max(1, int(spr.height * s))), Image.LANCZOS)
    if a < 1.0: spr = spr.copy(); spr.putalpha(spr.getchannel("A").point(lambda v: int(v * a)))
    base.alpha_composite(spr, (int(cx - spr.width / 2), int(cy - spr.height / 2)))


def poster_frame(t):
    dt = t - DROP; im = BG_BLUR.convert("RGBA")
    z = 1 + 0.10 * (1 - min(1.0, dt / 0.7)) ** 3
    pr = POSTER_R if z == 1 else POSTER_R.resize((int(PW * z), int(PH * z)), Image.LANCZOS)
    im.alpha_composite(pr.convert("RGBA"), (int(W / 2 - pr.width / 2), int(PY0 + PH / 2 - pr.height / 2)))
    if 0.25 < dt < 1.15:                                      # light sweep across the poster
        k = (dt - 0.25) / 0.9; x = -500 + k * (W + 1000)
        sw = Image.new("L", (W, H), 0); ImageDraw.Draw(sw).polygon([(x, PY0), (x + 140, PY0), (x - 260, PY0 + PH), (x - 400, PY0 + PH)], fill=95)
        sw = sw.filter(ImageFilter.GaussianBlur(30)); wl = Image.new("RGBA", (W, H), (255, 248, 220, 0)); wl.putalpha(sw); im.alpha_composite(wl)
    gl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(gl)   # drifting gold glitter
    for x, y, r, ph, sp in GLITTER:
        yy = (y + sp * dt) % (PY0 + PH); tw = 0.5 + 0.5 * math.sin(ph + dt * 7)
        if tw < 0.35: continue
        a = int(255 * tw * min(1.0, dt / 0.3)); rr = r * (0.6 + 0.6 * tw)
        gd.ellipse([x - rr, yy - rr, x + rr, yy + rr], fill=(255, 226, 140, a))
        if r > 4.2: gd.line([(x - rr * 3, yy), (x + rr * 3, yy)], fill=(255, 240, 190, a // 2), width=1); gd.line([(x, yy - rr * 3), (x, yy + rr * 3)], fill=(255, 240, 190, a // 2), width=1)
    im.alpha_composite(gl)
    for at, spr, y in ((7.79, ADDR, YY + 30), (7.79, LABEL, YY + 86)):     # details on the beats
        d2 = t - at
        if d2 >= 0: paste_center(im, spr, W / 2, y + 30 * max(0.0, 1 - d2 / 0.25) ** 2, 1.0, min(1.0, d2 / 0.2))
    d3 = t - 8.12
    if d3 >= 0:
        g = (t - 8.35) / 0.45 if 8.35 <= t <= 8.80 else None
        s, a = pop(d3); paste_center(im, pill(g), W / 2, YY + 118 + 60, s, a)
    paste_center(im, AI, W / 2, H - 40, 1.0, min(1.0, max(0.0, dt / 0.3)))
    if dt < 0.28:                                              # white flash on the drop
        fl = Image.new("RGBA", (W, H), (255, 255, 255, int(255 * (1 - dt / 0.28) ** 1.5))); im.alpha_composite(fl)
    return im.convert("RGB")


# ---------------- montage
LOGO = Image.open(GFX / "logo_box.png").convert("RGBA")
LOGO = LOGO.resize((int(W * 0.257), int(LOGO.height * W * 0.257 / LOGO.width)), Image.LANCZOS)
_cache = {}
def clip_frames(p):
    if p not in _cache:
        _cache.clear()
        raw = subprocess.run([FF, "-v", "error", "-i", str(p), "-vf", "scale=1080:1920:flags=lanczos", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
        _cache[p] = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
    return _cache[p]


def montage_frame(t):
    s0, s1, p, a, b = next(sg for sg in SEG if sg[0] <= t < sg[1])
    fr = clip_frames(p); k = (t - s0) / (s1 - s0); src = a + (b - a) * k
    img = Image.fromarray(fr[min(len(fr) - 1, int(round(src * 24)))])
    last = max([kk for kk in KICKS if kk <= t] or [0]); dk = t - last
    z = 1 + 0.07 * math.exp(-dk / 0.12) if dk >= 0 else 1                   # punch-in on every hit
    ox = oy = 0
    if 1.44 <= t < 1.80:                                                   # shake on "DOWN."
        e = math.exp(-(t - 1.44) / 0.09); ox = int(18 * e * math.sin(t * 170)); oy = int(14 * e * math.cos(t * 150))
    if z != 1 or ox or oy:
        cw, ch = W / z, H / z; x0 = (W - cw) / 2 - ox; y0 = (H - ch) / 2 - oy
        img = img.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((W, H), Image.BILINEAR)
    if t >= 6.0:
        img = Image.eval(img, lambda v, f=1 - 0.65 * (t - 6.0) / 0.3: int(v * f))
    im = img.convert("RGBA")
    if 1.44 <= t < 1.52:                                                   # tiny white hit-flash on DOWN
        im.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(150 * (1 - (t - 1.44) / 0.08)))))
    im.alpha_composite(LOGO, (int(0.16 * W - LOGO.width / 2), int(0.10 * H - LOGO.height / 2)))
    for st, en, items in TEXT:
        if st <= t < en:
            fade = 1.0 if t < en - 0.1 or en in (1.44, 2.31) else max(0.0, (en - t) / 0.1)
            for txt, font, gold, y in items:
                s, a = pop(t - st); paste_center(im, text_sprite(txt, font, gold, t), W / 2, y, s, a * fade)
    return im.convert("RGB")


def frame(i):
    t = i / FPS
    return poster_frame(t) if t >= DROP else montage_frame(t)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        for x in sys.argv[1:]:
            frame(int(round(float(x) * FPS))).save(HERE / "qc" / f"still_{x}.png"); print("still", x)
        sys.exit()
    enc = subprocess.Popen([FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                            "-c:v", "libx264", "-crf", "15", "-preset", "medium", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(HERE / "out" / "beat_edit.mp4")], stdin=subprocess.PIPE)
    for i in range(NF):
        enc.stdin.write(frame(i).tobytes())
        if i % 30 == 0: print("frame", i, flush=True)
    enc.stdin.close(); enc.wait(); print("done", NF, "frames")
