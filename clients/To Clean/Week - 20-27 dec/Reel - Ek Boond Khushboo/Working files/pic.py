"""Draws ToClean reel 3's picture (essential oil in every bottle): the AI hook drop, then a golden drop landing on each real bottle (client cut-outs).
No words or logo here (those are CAST items).
  python pic.py stills 1.2 3.4 ...      -> out/st_<t>.png
  python pic.py video <end> <out.mp4>   -> 1080x1920, 30 fps, with the hook clip's own sound
Needs numpy + pillow only (CAST's backend venv)."""
import math, os, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
HERE = Path(__file__).parent; OUT = HERE / "out"; CUT = HERE / "cut"; W, H, FPS = 1080, 1920, 30
FF = os.environ.get("FFMPEG") or str(Path(os.environ.get("CAST_BACKEND", "d:/My Agent/CAST/backend")) / "venv/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v9.0.2.exe")
HOOK_END = 3.0                                    # c1: the drop leaves the bottom of the frame at about 2.9 s
BURST_DROP, BURST_HIT, BURST_AT = 3.0, 3.34, (540, 760)
SLIDE = 0.26
# scenes: (start, end, bottles [(cut, height px, x centre)], impacts [(time, bottle index)])
ROW = [("floor_rose", 0), ("floor_lavender", 1), ("floor_lemon", 2), ("floor_tea_tree", 3)]
SCENES = [
    (4.72, 5.45, [("multipurpose", 1000, 540)], [(5.04, 0)]),
    (5.45, 6.17, [("tiles", 1000, 540)], [(5.74, 0)]),
    (6.17, 7.45, [("tap", 1000, 540)], [(6.50, 0)]),
    (7.45, 9.40, [(k, 450, 180 + 240 * i) for k, i in ROW], [(7.86, 0), (8.16, 1), (8.46, 2), (8.76, 3)]),
    (9.40, 11.40, [("handwash", 800, 540)], [(9.80, 0)]),
]
FLOOR_Y = 1520                                   # where the bottles stand (bottom edge)
# the line-up (11.45 s on): every bottle rises into one group, back row the floor cleaners, front row the sprays and the handwash.
# (cut, height, x centre, bottom y, delay). A last drop lands on the group at GROUP_HIT and lights every bottle at once.
GROUP = [("floor_rose", 400, 215, 960, 0.00), ("floor_lavender", 400, 430, 960, 0.06), ("floor_lemon", 400, 650, 960, 0.12), ("floor_tea_tree", 400, 865, 960, 0.18),
         ("tiles", 450, 190, 1415, 0.22), ("multipurpose", 450, 395, 1415, 0.28), ("handwash", 365, 640, 1415, 0.34), ("tap", 450, 885, 1415, 0.40)]
GROUP_T0, GROUP_RISE, GROUP_HIT, GROUP_DROP_AT = 11.45, 0.55, 13.25, (540, 535)
# where a drop lands on each bottle, as a fraction of its cut-out (x, y): the top of the cap or trigger head
HIT = {"multipurpose": (0.56, 0.015), "tiles": (0.55, 0.012), "tap": (0.56, 0.01), "handwash": (0.74, 0.01),
       "floor_rose": (0.5, 0.0), "floor_lavender": (0.5, 0.0), "floor_lemon": (0.5, 0.0), "floor_tea_tree": (0.5, 0.0)}
GOLD = np.array([255, 196, 70], np.float32)
FALL = 0.30                                       # seconds from the top of the frame to the impact


def ease(t): t = min(1.0, max(0.0, t)); return 1 - (1 - t) ** 3


# ---- background: deep forest green like the hook, a lighter centre and slow golden bokeh
_bg = {}
def background(t):
    if "base" not in _bg:
        yy, xx = np.mgrid[:H, :W].astype(np.float32); r = np.sqrt(((xx - 540) / 900) ** 2 + ((yy - 820) / 1150) ** 2)
        c0, c1 = np.array([46, 74, 46], np.float32), np.array([8, 20, 12], np.float32); k = np.clip(r, 0, 1)[..., None] ** 1.3
        _bg["base"] = c0 * (1 - k) + c1 * k
        rng = np.random.default_rng(3); _bg["dots"] = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(40, 95), rng.uniform(0.10, 0.28), rng.uniform(-12, 12), rng.uniform(-18, -6)) for _ in range(13)]
        s = {}
        for rad in (40, 60, 80, 95):
            n = int(rad * 3); y, x = np.mgrid[:n, :n].astype(np.float32); d = np.sqrt((x - n / 2) ** 2 + (y - n / 2) ** 2) / rad
            s[rad] = np.clip(1.15 - d, 0, 1) ** 0.8 * (d < 1.15)
        _bg["spr"] = s
    f = _bg["base"].copy()
    for x, y, rad, a, vx, vy in _bg["dots"]:
        rr = min(_bg["spr"], key=lambda k: abs(k - rad)); sp = _bg["spr"][rr]; n = sp.shape[0]
        cx, cy = int(x + vx * t) % (W + 200) - 100, int(y + vy * t) % (H + 200) - 100; x0, y0 = cx - n // 2, cy - n // 2
        xa, ya, xb, yb = max(0, x0), max(0, y0), min(W, x0 + n), min(H, y0 + n)
        if xa < xb and ya < yb: f[ya:yb, xa:xb] += (GOLD - f[ya:yb, xa:xb]) * (sp[ya - y0:yb - y0, xa - x0:xb - x0, None] * a)
    return f


# ---- the drop: a golden teardrop with a highlight, drawn at 3x
def drop_sprite(w=58):
    k = 3; W2, H2 = w * k, int(w * 1.55) * k; im = Image.new("RGBA", (W2, H2)); d = ImageDraw.Draw(im); r = W2 / 2
    d.ellipse((0, H2 - 2 * r, W2, H2), fill=(232, 160, 32, 255)); d.polygon([(r, 0), (r * 0.18, H2 - r * 1.25), (W2 - r * 0.18, H2 - r * 1.25)], fill=(232, 160, 32, 255))
    a = np.asarray(im).astype(np.float32); yy, xx = np.mgrid[:H2, :W2].astype(np.float32)
    light = np.clip(1 - np.sqrt(((xx - W2 * 0.62) / W2) ** 2 + ((yy - H2 * 0.72) / H2) ** 2) * 2.2, 0, 1)[..., None]
    a[..., :3] = np.array([196, 118, 14]) * (1 - light) + np.array([255, 226, 140]) * light
    im = Image.fromarray(a.clip(0, 255).astype("uint8")); d = ImageDraw.Draw(im)
    d.ellipse((W2 * 0.26, H2 * 0.56, W2 * 0.40, H2 * 0.68), fill=(255, 255, 240, 235))
    return im.resize((W2 // k, H2 // k), Image.LANCZOS)


def glow(size, color=(255, 200, 90)):
    y, x = np.mgrid[:size, :size].astype(np.float32); d = np.sqrt((x - size / 2) ** 2 + (y - size / 2) ** 2) / (size / 2)
    a = np.clip(1 - d, 0, 1) ** 2.2; im = np.zeros((size, size, 4), np.float32); im[..., :3] = color; im[..., 3] = a * 255
    return Image.fromarray(im.astype("uint8"))


_sp = {}
def sprite(k, h):
    key = (k, h)
    if key not in _sp:
        im = Image.open(CUT / f"{k}.png").convert("RGBA"); _sp[key] = im.resize((round(im.width * h / im.height), h), Image.LANCZOS)
    return _sp[key]


def add(out, im, x, y, alpha=1.0):
    """Paste an RGBA image with its top-left at (x, y), fading it by alpha."""
    if alpha <= 0: return
    if alpha < 1: im = im.copy(); im.putalpha(im.split()[3].point(lambda v: int(v * alpha)))
    out.alpha_composite(im, (int(round(x)), int(round(y)))) if 0 <= x and 0 <= y and x + im.width <= W and y + im.height <= H else out.paste(im, (int(round(x)), int(round(y))), im)


def sheen(sp, u):
    """A golden band of light that runs down the bottle after the drop lands (u 0 -> 1)."""
    a = np.asarray(sp).astype(np.float32); h = a.shape[0]; yb = -0.15 * h + 1.3 * h * u
    band = np.exp(-((np.arange(h) - yb) / (0.09 * h)) ** 2)[:, None] * (1 - u) ** 0.5 * 0.55
    out = np.zeros_like(a); out[..., :3] = GOLD; out[..., 3] = a[..., 3] * band
    return Image.fromarray(out.clip(0, 255).astype("uint8"))


def ring(d, cx, cy, rx, alpha, width=5):
    ry = rx * 0.28
    for k, w in ((1.0, width), (0.45, width * 3)):
        d.ellipse((cx - rx, cy - ry, cx + rx, cy + ry), outline=(255, 214, 120, int(255 * alpha * k)), width=int(w))


def sparks(d, cx, cy, u, n=10, reach=160, seed=1):
    rng = np.random.default_rng(seed)
    for i in range(n):
        ang = rng.uniform(math.pi * 1.05, math.pi * 1.95); sp = rng.uniform(0.5, 1.0) * reach; e = ease(u)
        x, y = cx + math.cos(ang) * sp * e, cy + math.sin(ang) * sp * e + 90 * u * u; r = 4.5 * (1 - u) + 1
        d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 236, 170, int(230 * (1 - u))))


_drop = {}
def put_drop(out, x, y, scale=1.0):
    if scale not in _drop: base = drop_sprite(); _drop[scale] = (base.resize((round(base.width * scale), round(base.height * scale)), Image.LANCZOS), glow(int(160 * scale)))
    dr, gl = _drop[scale]; add(out, gl, x - gl.width / 2, y - gl.height * 0.62, 0.55); add(out, dr, x - dr.width / 2, y - dr.height)


def falling(out, d, t, hit_t, x, y, scale=1.0, burst=1.0, seed=1):
    """A drop falling from above the frame onto (x, y) at hit_t, then a ring of light and sparks."""
    if hit_t - FALL <= t < hit_t:
        u = (t - (hit_t - FALL)) / FALL; yy = -80 + (y + 80) * u * u; put_drop(out, x, yy, scale)
    elif hit_t <= t < hit_t + 0.7:
        u = (t - hit_t) / 0.7; ring(d, x, y, (30 + 150 * burst) * ease(u) * scale, (1 - u) ** 1.5); sparks(d, x, y, u, reach=150 * burst * scale, seed=seed)


def shadow(out, cx, w, fy=None):
    g = Image.new("RGBA", (int(w * 1.4), 90)); ImageDraw.Draw(g).ellipse((0, 20, g.width, 70), fill=(0, 0, 0, 120))
    add(out, g.filter(ImageFilter.GaussianBlur(14)), cx - g.width / 2, (fy or FLOOR_Y) - 45)


_gl = {}
def frame(t):
    if t < HOOK_END:
        return clip("c1")[min(len(clip("c1")) - 1, int(round(t * FPS)))]
    out = Image.fromarray(background(t).clip(0, 255).astype("uint8")).convert("RGBA"); fx = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(fx)
    if "big" not in _gl: _gl["big"] = glow(1000); _gl["mid"] = glow(700)
    # the burst: the drop falls into the middle and opens into light ("natural essential oil")
    if t < SCENES[0][0] + SLIDE:
        bx, by = BURST_AT
        if t >= BURST_HIT:
            u = t - BURST_HIT; a = 0.25 + 0.75 * math.exp(-u / 0.35)
            if t > SCENES[0][0]: a *= 1 - ease((t - SCENES[0][0]) / SLIDE)
            add(out, _gl["big"], bx - 500, by - 500, a * 1.4 if a < 0.7 else 1.0)
            if "core" not in _gl: _gl["core"] = glow(260, (255, 236, 180))
            pulse = (0.75 + 0.25 * math.sin(u * 5.0)) * min(1.0, u / 0.15) * (a / 1.0 if t > SCENES[0][0] else 1.0)   # a bright core where the drop opened
            add(out, _gl["core"], bx - 130, by - 130, min(1.0, pulse))
            if u < 1.0: ring(d, bx, by, 80 + 430 * ease(u / 1.0), (1 - u) ** 1.6, 6); sparks(d, bx, by, u, n=18, reach=380, seed=4)
            for i in range(14):                                                                   # a few slow motes rising in the light
                rng = np.random.default_rng(20 + i); x0, y0, sp = rng.uniform(220, 860), rng.uniform(500, 1100), rng.uniform(30, 70)
                y = y0 - sp * u; r = rng.uniform(2, 4.5); a2 = min(1.0, u / 0.4) * 0.8 * (1 - ease((t - SCENES[0][0]) / SLIDE) if t > SCENES[0][0] else 1)
                d.ellipse((x0 - r, y - r, x0 + r, y + r), fill=(255, 230, 160, int(200 * a2)))
        else:
            u = (t - BURST_DROP) / (BURST_HIT - BURST_DROP); put_drop(out, bx, -100 + (by + 100) * u * u, 1.4)
    # the bottles
    for n, (a, b, bottles, hits) in enumerate(SCENES):
        if not (a <= t < b + SLIDE): continue
        off = (1 - ease((t - a) / SLIDE)) * W if t < a + SLIDE else (-ease((t - b) / SLIDE) * W if t >= b else 0.0)
        for i, (k, h, cx) in enumerate(bottles):
            sp = sprite(k, h); x0 = cx + off - sp.width / 2; y0 = FLOOR_Y - h
            hit = next((ht for ht, j in hits if j == i), None); g = 0.22
            if hit is not None and t >= hit: g += 0.5 * math.exp(-(t - hit) / 0.45)
            gs = _gl["mid"] if h > 700 else _gl["mid"].resize((420, 420)); add(out, gs, cx + off - gs.width / 2, y0 + h * 0.45 - gs.height / 2, g)
            shadow(out, cx + off, sp.width); add(out, sp, x0, y0)
            if hit is not None and hit <= t < hit + 0.55: add(out, sheen(sp, (t - hit) / 0.55), x0, y0)
            if hit is not None:
                hx, hy = HIT[k]; falling(out, d, t, hit, x0 + hx * sp.width, y0 + hy * h, 1.0 if h > 700 else 0.7, 1.0 if h > 700 else 0.55, seed=n * 7 + i)
    if t >= GROUP_T0:
        add(out, _gl["big"], 40, 485, 0.30 + (0.45 * math.exp(-(t - GROUP_HIT) / 0.6) if t >= GROUP_HIT else 0.0) * 1.0)
        for i, (k, h, cx, by, dl) in enumerate(GROUP):
            u = (t - GROUP_T0 - dl) / GROUP_RISE
            if u <= 0: continue
            sp = sprite(k, h); e = ease(u); y0 = by - h + (1 - e) * 520; x0 = cx - sp.width / 2
            if i < 4:                                                                             # the back row a touch darker, for depth
                if ("dim", k) not in _sp: a = np.asarray(sp).astype(np.float32); a[..., :3] *= 0.86; _sp[("dim", k)] = Image.fromarray(a.astype("uint8"))
                im = _sp[("dim", k)]
            else: im = sp
            if e > 0.98: shadow(out, cx, sp.width, by)
            add(out, im, x0, y0, min(1.0, u * 2.5))
            if GROUP_HIT <= t < GROUP_HIT + 0.7: add(out, sheen(sp, min(1.0, (t - GROUP_HIT - 0.03 * i) / 0.6) if t > GROUP_HIT + 0.03 * i else 0.0), x0, y0)
        falling(out, d, t, GROUP_HIT, *GROUP_DROP_AT, 1.2, 1.8, seed=99)
    out.alpha_composite(fx)
    f = np.asarray(out.convert("RGB")).astype(np.float32)
    g = np.clip((np.arange(H) / H - 0.76) / 0.24, 0, 1) ** 1.2 * 0.5; f *= 1 - g[:, None, None]                  # darker bottom band for the words
    return f.clip(0, 255).astype("uint8")


_c = {}
def clip(k):
    if k not in _c:
        raw = subprocess.run([FF, "-v", "error", "-i", str(OUT / f"{k}.mp4"), "-vf", f"fps={FPS},scale={W}:{H}:flags=lanczos,unsharp=5:5:0.4",
                              "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
        _c[k] = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
    return _c[k]


def natural(end, wav):
    """The hook clip's own soft sound, faded out at the cut."""
    subprocess.run([FF, "-v", "error", "-y", "-i", str(OUT / "c1.mp4"), "-af", f"atrim=0:{HOOK_END},afade=t=out:st={HOOK_END - 0.3}:d=0.3,volume=0.8,apad,atrim=0:{end}",
                    "-ar", "48000", "-ac", "2", str(wav)], check=True)


if __name__ == "__main__":
    if sys.argv[1] == "stills":
        for t in map(float, sys.argv[2:]): Image.fromarray(frame(t)).save(OUT / f"st_{t:05.2f}.png")
    else:
        end, out = float(sys.argv[2]), Path(sys.argv[3]); natural(end, OUT / "nat.wav"); n = round(end * FPS)
        p = subprocess.Popen([FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", str(OUT / "nat.wav"), "-c:v", "libx264", "-crf", "14",
                              "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(out)], stdin=subprocess.PIPE)
        for i in range(n): p.stdin.write(frame(i / FPS).tobytes())
        p.stdin.close(); p.wait(); print("wrote", out, n, "frames")
