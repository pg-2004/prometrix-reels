"""Draws the ToClean reel's picture: AI shots, mess overlays, real products, logo. No words (those are CAST overlays).
  python pic.py stills 1.2 3.4 ...      -> out/st_<t>.png
  python pic.py video <end> <out.mp4>   -> 1080x1920, 30 fps, with the clips' own sound
Run with the pwenv python (numpy, scipy, pillow)."""
import subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as ni
HERE = Path(__file__).parent; OUT = HERE / "out"; W, H, FPS = 1080, 1920, 30
# shot: (name, start on the reel, end, trim into the clip)
SHOTS = [("c1", 0.0, 2.5, 0.10), ("c2", 2.5, 4.5, 1.15), ("c3", 4.5, 6.0, 0.20), ("c4", 6.0, 10.0, 0.20)]   # cuts sit on the 120 bpm beat
LOGO_AT, LAND_AT = 7.95, 8.00
NAT = {"c1": 0.55, "c2": 0.9, "c3": 2.2, "c4": 5.0}                                     # level of each clip's own sound
_clips = {}


def clip(k):
    if k not in _clips:
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(OUT / f"{k}.mp4"), "-vf", f"fps={FPS},scale={W}:{H}:flags=lanczos,unsharp=5:5:0.5",
                              "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
        _clips[k] = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
    return _clips[k]


def ease(t): t = min(1.0, max(0.0, t)); return 1 - (1 - t) ** 3
def back(t): t = min(1.0, max(0.0, t)); c = 1.4; return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2


# ---- mess: what the messy still has that the clean last frame doesn't, split into separate drops / prints
def mess(m, last, x, box, hi):
    a = Image.open(HERE / f"{m}.png").convert("RGB").crop((x, 0, x + 864, 1536)).resize((W, H), Image.LANCZOS)
    b = Image.open(OUT / f"{last}.png").convert("RGB").resize((W, H), Image.LANCZOS); a = np.asarray(a).astype(np.float32); b = np.asarray(b).astype(np.float32)
    d = ni.gaussian_filter(np.abs(a - b).max(2), 1.0); d *= box; al = np.clip((d - hi * 0.45) / (hi * 0.55), 0, 1)
    lab, n = ni.label(ni.binary_dilation(al > 0.25, iterations=3)); idx = range(1, n + 1)
    sz = ni.sum(al > 0.25, lab, idx); com = ni.center_of_mass(np.ones_like(lab), lab, idx)
    sl = ni.find_objects(lab); return a, al, [(i, com[i - 1][0], com[i - 1][1], sz[i - 1], sl[i - 1]) for i in idx if sz[i - 1] > 14], lab


_mess = {}
def drops():
    if "d" not in _mess:
        yy, xx = np.mgrid[:H, :W]; box = (yy > 800).astype(np.float32)
        box[((xx - 420) / 330) ** 2 + ((yy - 620) / 215) ** 2 < 1] = 0                                           # not inside or on the kadhai
        box[(yy < 960) & (xx > 130) & (xx < 590) & (yy < 900)] = 0
        a, al, bl, lab = mess("mess1", "l1", 40, box, 46); rng = np.random.default_rng(4); fly = []
        for i, y, x, s, sl in bl:
            far = np.hypot(x - 420, y - 700) / 1200; fly.append((i, y, x, s, sl, 0.62 + 0.75 * far + rng.uniform(0, 0.55), rng.uniform(-150, 150)))
        _mess["d"] = (a, al, fly, lab); print("drops", len(fly))
    return _mess["d"]


def prints():
    if "p" not in _mess:
        yy, xx = np.mgrid[:H, :W]; box = ((yy > 770) & (yy < 1330)).astype(np.float32); _mess["p"] = mess("mess2", "l2", 130, box, 60); print("prints", len(_mess["p"][2]))
    return _mess["p"]


PAW = ([0, 1.0, 1.25, 1.5, 2.0, 2.4, 4.0], [770, 915, 960, 1085, 1170, 1240, 1400])       # the puppy's lowest paw (y) against clip time


def grad(im, a0=0.42, y0=0.72):                                                       # darken the bottom so white words read
    g = np.clip((np.arange(H) / H - y0) / (1 - y0), 0, 1) ** 1.2 * a0; return im * (1 - g[:, None, None])


def shot(name, t, trim):
    c = clip(name); ct = t + trim; f = c[min(len(c) - 1, int(round(ct * FPS)))].astype(np.float32)
    if name == "c1":
        a, al, fly, lab = drops(); m = np.zeros((H, W), np.float32); im = None; st = []
        for i, y, x, s, sl, at, vx in fly:
            if ct >= at:
                p = al[sl] * (lab[sl] == i)
                if sl[0].stop - sl[0].start > 90 and sl[1].stop - sl[1].start < 60:                        # a drip runs down
                    ys = np.arange(sl[0].start, sl[0].stop)[:, None]; p = p * np.clip((sl[0].start + (ct - at) * 170 - ys) / 6, 0, 1)
                m[sl] = np.maximum(m[sl], p)
            elif ct >= at - 0.34 and s > 130 and i % 2: st.append((y, x, s, (ct - at + 0.34) / 0.34, vx))
        f = f * (1 - m[..., None]) + a * m[..., None]
        if st:                                                                        # drops in the air, from the dal to where they land
            im = Image.fromarray(f.clip(0, 255).astype("uint8")); ov = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(ov)
            for y, x, s, u, vx in st:
                def pos(q): return 420 + vx + (x - 420 - vx) * q, 600 + (y - 600) * q - 230 * 4 * q * (1 - q)
                r = min(7.5, 2.6 + s ** 0.5 / 7)                                        # a small round drop, smeared a little along its path
                for j in range(18):
                    x1, y1 = pos(max(0, u - 0.0017 * j)); rr = r * (1 - 0.045 * j); d.ellipse((x1 - rr, y1 - rr, x1 + rr, y1 + rr), fill=(224, 172, 34, 240 - 12 * j))
                x1, y1 = pos(u); d.ellipse((x1 - r * .5, y1 - r * .6, x1, y1 - r * .1), fill=(255, 238, 170, 230))
            im.paste(ov, (0, 0), ov.filter(ImageFilter.GaussianBlur(0.8))); f = np.asarray(im).astype(np.float32)
        return grad(f)
    if name == "c2":
        a, al, bl, lab = prints(); plate = clip("c2")[-2].astype(np.float32)
        mv = ni.gaussian_filter((np.abs(f - plate).max(2) > 34).astype(np.float32), 5) > 0.30; mv = ni.gaussian_filter(ni.binary_dilation(mv, iterations=7).astype(np.float32), 3)
        py = np.interp(ct, *PAW); m = np.zeros((H, W), np.float32)
        for i, y, x, s, sl in bl:
            if y < py - 25: m[sl] = np.maximum(m[sl], al[sl] * (lab[sl] == i) * min(1.0, (py - 25 - y) / 14))
        m *= (1 - mv); return grad(f * (1 - m[..., None]) + a * m[..., None], 0.5)
    if name == "c3": return grad(f)
    return f


# ---- the family on the table: key, centre x, bottom y, height, landing order (seconds after LAND_AT)
FAMILY = [("floor_rose", 215, 1335, 660, 0.00), ("handwash", 800, 1335, 590, 0.125), ("multipurpose", 400, 1600, 510, 0.25), ("tiles", 668, 1612, 510, 0.375),
          ("tap", 935, 1600, 510, 0.50), ("filter", 128, 1604, 285, 0.625)]
_pr = {}; BACK = ("floor_rose", "handwash")
def product(k, h):
    if (k, h) not in _pr:
        im = Image.open(HERE / "cut" / f"{k}.png").convert("RGBA"); im = im.resize((round(im.width * h / im.height), h), Image.LANCZOS)
        if k in BACK:
            im = im.filter(ImageFilter.GaussianBlur(0.9))
            if k == "handwash":
                m = Image.new("L", im.size); ImageDraw.Draw(m).rectangle((int(im.width * .11), int(h * .605), int(im.width * .93), int(h * .85)), fill=255); soft = im.filter(ImageFilter.GaussianBlur(4.2))
                im = Image.composite(soft, im, m.filter(ImageFilter.GaussianBlur(5)))
        _pr[(k, h)] = im
    return _pr[(k, h)]


def family(im, t, items=FAMILY):
    """t = seconds since the landing starts. Each product drops in, squashes a little and settles; contact shadow + faint reflection."""
    for k, cx, by, h, at in items:
        u = (t - at) / 0.26
        if u <= 0: continue
        p = product(k, h); dy = -300 * (1 - min(1.0, u) ** 2); vis = min(1.0, u / 0.35)
        sq = 1 - 0.035 * np.exp(-9 * (u - 1)) * np.cos(14 * (u - 1)) if u >= 1 else 1.0
        q = p.resize((round(p.width * (2 - sq)), round(p.height * sq)), Image.LANCZOS) if abs(sq - 1) > 0.002 else p
        if vis < 1: q = q.copy(); q.putalpha(q.split()[3].point(lambda v: int(v * vis)))
        s = 1 - min(1.0, -dy / 260); bw = int(p.width * (0.86 if k != "filter" else 0.5))
        if s > 0.02:
            bx = cx + (9 if k in ("multipurpose", "tiles", "tap") else 0)
            wide = Image.new("L", (bw + 420, 200)); ImageDraw.Draw(wide).ellipse((60, 70, bw + 250, 132), fill=int(120 * s)); wide = wide.filter(ImageFilter.GaussianBlur(24))     # the window is on the right: shadow falls left
            im.paste((92, 50, 14), (int(bx - bw / 2 - 215), by - 112), wide)
            tight = Image.new("L", (bw + 80, 80)); ImageDraw.Draw(tight).ellipse((36, 24, bw + 44, 52), fill=int(215 * s)); tight = tight.filter(ImageFilter.GaussianBlur(6))
            im.paste((58, 30, 8), (int(bx - bw / 2 - 40), by - 46), tight)
            if u >= 1:
                rf = q.transpose(Image.FLIP_TOP_BOTTOM).crop((0, 0, q.width, 90)); fa = np.asarray(rf.split()[3]).astype(np.float32) * np.linspace(0.24, 0, 90)[:, None]
                rf.putalpha(Image.fromarray(fa.astype("uint8"))); rf = rf.filter(ImageFilter.GaussianBlur(3.5)); im.paste(rf, (round(cx - q.width / 2), by - 9), rf)
        im.paste(q, (round(cx - q.width / 2), round(by - q.height + dy)), q)
    return im


_logo = Image.open(HERE / "brand" / "logo.png").convert("RGBA"); STARS = [(0.642, 0.145, 58, 0.0), (0.575, 0.213, 34, 0.12), (0.702, 0.242, 28, 0.2)]
def glint(im, x, y, r, a):
    ov = Image.new("RGBA", (int(r * 4), int(r * 4))); d = ImageDraw.Draw(ov); c = r * 2; w = r * 0.13
    for ax in ((c - r * 1.8, c, c, c - w, c + r * 1.8, c, c, c + w), (c, c - r * 1.8, c + w, c, c, c + r * 1.8, c - w, c)): d.polygon(ax, fill=(255, 246, 214, int(255 * a)))
    ov = Image.alpha_composite(ov.filter(ImageFilter.GaussianBlur(7)), ov.filter(ImageFilter.GaussianBlur(1))); im.paste(ov, (int(x - c), int(y - c)), ov)


def logo(im, t, cx=540, cy=400, w=800):
    if t <= 0: return im
    s = 0.80 + 0.20 * back(t / 0.42); a = ease(t / 0.22); L = _logo.resize((round(w * s), round(w * s * _logo.height / _logo.width)), Image.LANCZOS)
    glow = Image.new("L", im.size); ImageDraw.Draw(glow).ellipse((cx - 560, cy - 330, cx + 560, cy + 330), fill=int(150 * a)); glow = glow.resize((270, 480)).filter(ImageFilter.GaussianBlur(28)).resize(im.size)
    im.paste((255, 250, 238), (0, 0), glow); L.putalpha(L.split()[3].point(lambda v: int(v * a))); x0, y0 = cx - L.width / 2, cy - L.height / 2; im.paste(L, (round(x0), round(y0)), L)
    for fx, fy, r, d in STARS:
        u = (t - 0.40 - d) / 0.55
        if 0 < u < 1: glint(im, x0 + fx * L.width, y0 + fy * L.height, r * (0.6 + 0.6 * u), np.sin(np.pi * u))
    return im


def frame(t):
    name, a, b, trim = next((s for s in SHOTS if s[1] <= t < s[2]), SHOTS[-1]); f = shot(name, t - a, trim)
    if name != "c4": return f.clip(0, 255).astype("uint8")
    im = Image.fromarray(f.clip(0, 255).astype("uint8")); im = logo(im, t - LOGO_AT); return np.asarray(family(im, t - LAND_AT))


def natural(end, wav):
    """The clips' own sound, cut like the picture, with 60 ms fades."""
    inp, fl, mix = [], [], []
    for n, (k, a, b, trim) in enumerate(SHOTS):
        d = min(b, end) - a; inp += ["-i", str(OUT / f"{k}.mp4")]; L = min(d, 2.0 if k == "c4" else 4.0 if k == "c2" else 2.95 - trim, b - a if k != "c3" else 1.25)
        fl.append(f"[{n}:a]atrim={trim}:{trim + L},asetpts=PTS-STARTPTS,afade=t=in:d=0.04,afade=t=out:st={L - 0.12}:d=0.12,volume={NAT[k]},adelay={int(a * 1000)}:all=1[a{n}]"); mix.append(f"[a{n}]")
    fl.append("".join(mix) + f"amix=inputs={len(mix)}:normalize=0,apad,atrim=0:{end},alimiter=limit=0.7:level=0[o]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", *inp, "-filter_complex", ";".join(fl), "-map", "[o]", "-ar", "48000", "-ac", "2", str(wav)], check=True)


if __name__ == "__main__":
    if sys.argv[1] == "stills":
        for t in map(float, sys.argv[2:]): Image.fromarray(frame(t)).save(OUT / f"st_{t:05.2f}.png")
    else:
        end, out = float(sys.argv[2]), Path(sys.argv[3]); natural(end, OUT / "nat.wav"); n = round(end * FPS)
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", str(OUT / "nat.wav"), "-c:v", "libx264", "-crf", "14",
                              "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(out)], stdin=subprocess.PIPE)
        for i in range(n): p.stdin.write(frame(i / FPS).tobytes())
        p.stdin.close(); p.wait(); print("wrote", out, n, "frames")
