"""Draws ToClean reel 2's picture (shower filter): AI shots + the client's real filter photo. No words or logo (those are CAST items).
  python pic.py stills 1.2 3.4 ...      -> out/st_<t>.png
  python pic.py video <end> <out.mp4>   -> 1080x1920, 30 fps, with the clips' own sound
Needs numpy + pillow only (CAST's backend venv)."""
import os, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image
HERE = Path(__file__).parent; OUT = HERE / "out"; W, H, FPS = 1080, 1920, 30
SRC = HERE.parents[2] / "Source images"
FF = os.environ.get("FFMPEG") or str(Path(os.environ.get("CAST_BACKEND", "d:/My Agent/CAST/backend")) / "venv/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v9.0.2.exe")
# shot: (name, start on the reel, end, trim into the clip)
SHOTS = [("c1", 0.0, 2.3, 0.15), ("c2", 2.3, 6.7, -0.4), ("filter", 6.7, 10.2, 0.0),          # c2: a negative trim holds its (dry) first frame a little longer
         ("d1", 10.2, 11.15, 0), ("d2", 11.15, 12.6, 0), ("d3", 12.6, 15.9, 0), ("box", 15.9, 21.4, 0), ("p1", 21.4, 24.1, 0), ("end", 24.1, 40.0, 0)]
BEECH = 14.33                                                                            # "bas… beech mein": the camera moves in on the filter between arm and head
NAT = {"c1": 0.5, "c2": 0.8}                                                              # level of each clip's own sound
_c = {}


def clip(k):
    if k not in _c:
        raw = subprocess.run([FF, "-v", "error", "-i", str(OUT / f"{k}.mp4"), "-vf", f"fps={FPS},scale={W}:{H}:flags=lanczos,unsharp=5:5:0.4",
                              "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
        _c[k] = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
    return _c[k]


def ease(t): t = min(1.0, max(0.0, t)); return 1 - (1 - t) ** 3


def grad(im, a0=0.42, y0=0.72):                                                       # darken the bottom so white words read
    g = np.clip((np.arange(H) / H - y0) / (1 - y0), 0, 1) ** 1.2 * a0; return im * (1 - g[:, None, None])


def zoom(im, z, cx=0.5, cy=0.5):
    w, h = im.width / z, im.height / z; x, y = (im.width - w) * cx, (im.height - h) * cy; return im.resize((W, H), Image.BICUBIC, box=(x, y, x + w, y + h))


_flt = {}
def filter_photo():
    if "f" not in _flt:
        im = Image.open(SRC / "from website" / "Filter.png").convert("RGB"); s = max(W / im.width, H / im.height); im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
        x0, y0 = (im.width - W) // 2, (im.height - H) // 2; _flt["f"] = im.crop((x0, y0, x0 + W, y0 + H))
    return _flt["f"]


# ---- "eleven-layer": the filter opens into an exploded stack of 11 layers, numbered top to bottom (the way the water goes), then closes again.
# An illustration of the product's name only: the layers are not named, because their materials aren't confirmed by the client.
LAYER_T0, LAYER_GAP, LAYER_FLY, LAYER_CLOSE, LAYER_SHUT = 7.95, 0.085, 0.38, 9.72, 0.34
ORIGIN = (540, 800); SLOT_TOP, SLOT_BOT, RX, RY, TH = 330, 1490, 250, 44, 30
TONES = [(242, 242, 238), (190, 205, 216), (214, 196, 160), (58, 61, 66), (202, 205, 210), (214, 190, 124),
         (160, 166, 172), (232, 228, 214), (122, 142, 162), (72, 74, 79), (246, 246, 246)]
FONT = HERE.parents[1] / "Reel - To Cook To Play ToClean" / "Working files" / "brand" / "Poppins-SemiBold.ttf"


def disc(i):
    """One layer as a short shaded cylinder seen from a little above, drawn at 2x and scaled down (smooth edges)."""
    k = 2; rx, ry, th, p = RX * k, RY * k, TH * k, 8 * k; w, h = 2 * rx + 2 * p, 2 * ry + th + 2 * p
    yy, xx = np.mgrid[:h, :w].astype(np.float32); cx, cy = w / 2, p + ry; nx = (xx - cx) / rx
    top = ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2 <= 1
    side = ((np.abs(nx) <= 1) & (yy >= cy) & (yy <= cy + th)) | (((xx - cx) / rx) ** 2 + ((yy - cy - th) / ry) ** 2 <= 1); side &= ~top
    base = np.array(TONES[i], np.float32); rng = np.random.default_rng(i)
    grain = rng.normal(0, 1, (h // (2 + i % 3) + 1, w // (2 + i % 3) + 1)).repeat(2 + i % 3, 0).repeat(2 + i % 3, 1)[:h, :w, None] * (9 if i in (3, 9) else 13)
    shade = (0.62 + 0.38 * np.sqrt(np.clip(1 - nx ** 2, 0, 1)))[..., None]            # round side: dark at the edges, light in the middle
    lit = 0.92 + 0.14 * np.clip(1 - (yy - (cy - ry)) / (2 * ry), 0, 1)[..., None]       # top face: a little lighter at the back
    rim = np.abs(np.sqrt(((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2) - 0.985) < 0.02
    rgb = np.where(top[..., None], base * lit + grain, base * 0.72 * shade + grain * 0.6); rgb[rim] = np.minimum(255, rgb[rim] * 1.25 + 20)
    a = (top | side).astype(np.float32) * 255
    im = Image.fromarray(np.dstack([rgb.clip(0, 255), a]).astype("uint8")); return im.resize((w // k, h // k), Image.LANCZOS)


_lay = {}
def layers_on(im, t):
    """Draws the opening / open / closing stack on the filter shot. Returns the picture unchanged outside the animation."""
    if not (LAYER_T0 - 0.05 < t < LAYER_CLOSE + LAYER_SHUT + 0.20): return im
    from PIL import ImageDraw, ImageFilter, ImageFont
    if "d" not in _lay: _lay["d"] = [disc(i) for i in range(11)]; _lay["f"] = ImageFont.truetype(str(FONT), 44)
    shut = ease((t - LAYER_CLOSE) / LAYER_SHUT) if t > LAYER_CLOSE else 0.0
    k = ease((t - LAYER_T0 + 0.05) / 0.30) * (1 - ease((t - LAYER_CLOSE - 0.14) / LAYER_SHUT))   # how far the real photo has gone soft and dim; it clears after the layers have gone
    bg = im.filter(ImageFilter.GaussianBlur(14 * k)); bg = Image.blend(im, bg, k); bg = Image.fromarray((np.asarray(bg).astype(np.float32) * (1 - 0.5 * k)).astype("uint8"))
    out = bg.convert("RGBA"); lab = Image.new("RGBA", out.size); d = ImageDraw.Draw(lab)
    for i in reversed(range(11)):                                                       # the lowest layer first, so each layer above covers the one under it
        u = (t - (LAYER_T0 + LAYER_GAP * i)) / LAYER_FLY
        if u <= 0: continue
        e = ease(u) * (1 - shut); s = 0.35 + 0.65 * e; al = min(1.0, u / 0.4) * (1 - shut) ** 2
        y = ORIGIN[1] + (SLOT_TOP + (SLOT_BOT - SLOT_TOP) * i / 10 - ORIGIN[1]) * e
        sp = _lay["d"][i]; q = sp.resize((max(1, round(sp.width * s)), max(1, round(sp.height * s))), Image.BICUBIC)
        if al < 1: q.putalpha(q.split()[3].point(lambda v: int(v * al)))
        out.alpha_composite(q, (round(ORIGIN[0] - q.width / 2), round(y - RY * s - 8 * s)))
        if e > 0.6:                                                                     # its number at the side, a small label
            la = int(255 * min(1.0, (e - 0.6) / 0.3) * al); tx, ty = ORIGIN[0] + RX + 46, y - 4
            d.text((tx + 2, ty + 3), str(i + 1), font=_lay["f"], fill=(0, 0, 0, la // 2), anchor="lm"); d.text((tx, ty), str(i + 1), font=_lay["f"], fill=(255, 255, 255, la), anchor="lm")
            d.line((ORIGIN[0] + RX + 8, y, tx - 12, ty), fill=(255, 255, 255, la // 2), width=2)
    out.alpha_composite(lab); return out.convert("RGB")


_st = {}
def still(k):
    """A 2:3 gpt-image still cropped to 9:16, the same crop as crop916.py."""
    if k not in _st: _st[k] = Image.open(HERE / f"{k}.png").convert("RGB").crop((80, 0, 944, 1536)).resize((W, H), Image.LANCZOS)
    return _st[k]


def frame(t):
    name, a, b, trim = next((s for s in SHOTS if s[1] <= t < s[2]), SHOTS[-1]); u = t - a
    if name in ("d1", "d2"):                                                          # the install, step by step: a small push on each still
        im = zoom(still(name), 1.0 + 0.05 * ease(u / (b - a)), 0.5, 0.40); return grad(np.asarray(im).astype(np.float32)).clip(0, 255).astype("uint8")
    if name == "d3":
        z = 1.0 + 0.04 * ease(u / 1.7) + 0.16 * ease((t - BEECH) / 0.9) if t > BEECH else 1.0 + 0.04 * ease(u / 1.7)
        im = zoom(still(name), z, 0.5, 0.36); return grad(np.asarray(im).astype(np.float32), 0.5).clip(0, 255).astype("uint8")
    if name == "box":                                                                 # the real photo: close on the adapters and tape, then the whole filter
        e = ease((t - 18.0) / 0.9); z = 1.38 + (1.0 - 1.38) * e; cy = 0.86 + (0.5 - 0.86) * e
        im = zoom(filter_photo(), z, 0.5, cy); return grad(np.asarray(im).astype(np.float32), 0.55, 0.70).clip(0, 255).astype("uint8")
    if name == "p1":
        im = zoom(still(name), 1.0 + 0.07 * ease(u / (b - a)), 0.5, 0.40); return grad(np.asarray(im).astype(np.float32), 0.5).clip(0, 255).astype("uint8")
    if name == "end":                                                                 # end card on the real photo: logo, price and button are CAST items
        im = zoom(filter_photo(), 1.0 + 0.03 * ease(u / 4.0), 0.5, 0.45); f = np.asarray(im).astype(np.float32)
        top = np.clip(1 - np.arange(H) / (H * 0.2), 0, 1)[:, None, None] ** 1.5 * 0.55; f = f * (1 - top) + 250 * top        # a light veil at the top for the logo
        return grad(f, 0.82, 0.56).clip(0, 255).astype("uint8")
    if name == "filter":                                                              # the real product: a slow push-in on the filter body, the layers open on "eleven-layer"
        u = t - a; z = 1.0 + 0.10 * ease(u / 3.5); im = layers_on(zoom(filter_photo(), z, 0.5, 0.36), t)
        return grad(np.asarray(im).astype(np.float32), 0.55, 0.70).clip(0, 255).astype("uint8")
    c = clip(name); f = c[min(len(c) - 1, max(0, int(round((t - a + trim) * FPS))))].astype(np.float32)
    return grad(f).clip(0, 255).astype("uint8")


def natural(end, wav):
    """The clips' own sound, cut like the picture, with short fades."""
    inp, fl, mix = [], [], []
    for n, (k, a, b, trim) in enumerate([x for x in SHOTS if x[0] in NAT and x[1] < end]):
        L = min(b, end) - a; inp += ["-i", str(OUT / f"{k}.mp4")]
        if trim < 0: a, L, trim = a - trim, L + trim, 0.0
        fl.append(f"[{n}:a]atrim={trim}:{trim + L},asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st={L - 0.25}:d=0.25,volume={NAT[k]},adelay={int(a * 1000)}:all=1[a{n}]"); mix.append(f"[a{n}]")
    fl.append("".join(mix) + f"amix=inputs={len(mix)}:normalize=0,apad,atrim=0:{end},alimiter=limit=0.7:level=0[o]")
    subprocess.run([FF, "-v", "error", "-y", *inp, "-filter_complex", ";".join(fl), "-map", "[o]", "-ar", "48000", "-ac", "2", str(wav)], check=True)


if __name__ == "__main__":
    if sys.argv[1] == "stills":
        for t in map(float, sys.argv[2:]): Image.fromarray(frame(t)).save(OUT / f"st_{t:05.2f}.png")
    else:
        end, out = float(sys.argv[2]), Path(sys.argv[3]); natural(end, OUT / "nat.wav"); n = round(end * FPS)
        p = subprocess.Popen([FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", str(OUT / "nat.wav"), "-c:v", "libx264", "-crf", "14",
                              "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(out)], stdin=subprocess.PIPE)
        for i in range(n): p.stdin.write(frame(i / FPS).tobytes())
        p.stdin.close(); p.wait(); print("wrote", out, n, "frames")
