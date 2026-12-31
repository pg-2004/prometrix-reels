"""Draws ToClean reel 4's picture (POV new-year checklist): the Omni clips, with a drawn checklist top-right whose ticks fill in as each job is done,
the client's real packshot for each step under it, and a "2-3 min" timer for the tiles. Subtitles and logo are CAST items.
  python pic.py stills 1.2 3.4 ...      -> out/st_<t>.png
  python pic.py video <end> <out.mp4>   -> 1080x1920, 30 fps, with the clips' own sound
Needs numpy + pillow only (CAST's backend venv)."""
import math, os, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
HERE = Path(__file__).parent; OUT = HERE / "out"; CUT = HERE / "cut"; W, H, FPS = 1080, 1920, 30
FF = os.environ.get("FFMPEG") or str(Path(os.environ.get("CAST_BACKEND", "d:/My Agent/CAST/backend")) / "venv/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v9.0.2.exe")
SANS = str(HERE.parents[2] / "Week - 14-20 dec" / "Reel - To Cook To Play ToClean" / "Working files" / "brand" / "Poppins-SemiBold.ttf")
# shot: (clip, start on the reel, end, trim into the clip)
SHOTS = [("c1", 0.0, 3.25, 0.0), ("c2", 3.25, 7.40, 0.0), ("c3", 7.40, 11.15, 0.0), ("c4", 11.15, 14.60, 0.0), ("c5", 14.60, 19.40, 0.0),
         ("c6", 19.40, 21.80, 0.0), ("c7", 21.80, 24.80, 0.0), ("end", 24.80, 99.0, 0.0)]       # c6: only the pour (the swirl turns odd after 2.4 s); "end" is the clean still
NAT = {"c1": 0.6, "c2": 0.9, "c3": 0.9, "c4": 0.9, "c5": 0.8, "c6": 0.9, "c7": 0.9}
# the checklist: rows, when the list slides in, when each row is ticked
ROWS = ["Hob", "Tiles", "Tap", "Floor"]; LIST_IN = 0.9; TICKS = {"Hob": 6.80, "Tiles": 14.20, "Tap": 19.00, "Floor": 24.40}; LIST_OUT = 27.30
LIST_X, LIST_Y, ROW_H = 745, 120, 88
# packshot cards under the list: (cut, start, end)
CARDS = [("multipurpose", 3.30, 7.30), ("tiles", 7.55, 14.45), ("tap", 14.75, 19.20), ("floor_lemon", 19.50, 24.60)]
CARD_H, CARD_CX, CARD_TOP = 380, 905, 540
TIMER = (9.70, 11.15)
END_IN = 27.60                                                                      # the end card: the three sprays of the 3-in-1 combo rise in
COMBO = [("tiles", 560, 300, 0.0), ("multipurpose", 560, 540, 0.08), ("tap", 560, 780, 0.16)]; COMBO_BASE = 1240                                                                 # "2-3 min" on the tiles
GOLD = (255, 212, 0)


def ease(t): t = min(1.0, max(0.0, t)); return 1 - (1 - t) ** 3


_c = {}
def clip(k):
    if k not in _c:
        raw = subprocess.run([FF, "-v", "error", "-i", str(OUT / f"{k}.mp4"), "-vf", f"fps={FPS},scale={W}:{H}:flags=lanczos,unsharp=5:5:0.4",
                              "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
        _c[k] = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
    return _c[k]


_f = {}
def font(n):
    if n not in _f: _f[n] = ImageFont.truetype(SANS, n)
    return _f[n]


def shadowed_text(lay, xy, txt, f, fill, anchor="lm"):
    sh = Image.new("RGBA", lay.size); ImageDraw.Draw(sh).text((xy[0] + 2, xy[1] + 3), txt, font=f, fill=(0, 0, 0, int(fill[3] * 0.75)), anchor=anchor)
    lay.alpha_composite(sh.filter(ImageFilter.GaussianBlur(3))); ImageDraw.Draw(lay).text(xy, txt, font=f, fill=fill, anchor=anchor)


def checklist(lay, t):
    if t < LIST_IN: return
    k = ease((t - LIST_IN) / 0.45) * (1 - ease((t - LIST_OUT) / 0.3)); dx = (1 - ease((t - LIST_IN) / 0.45)) * 320; a = int(255 * k)
    if a <= 0: return
    shadowed_text(lay, (LIST_X + dx, LIST_Y), "CHECKLIST", font(34), (255, 255, 255, int(a * 0.85)))
    d = ImageDraw.Draw(lay)
    for i, name in enumerate(ROWS):
        y = LIST_Y + 72 + i * ROW_H; cx = LIST_X + 26 + dx; r = 25; tt = TICKS.get(name)
        done = tt is not None and t >= tt; u = ease((t - tt) / 0.35) if done else 0.0
        sh = Image.new("RGBA", lay.size); ImageDraw.Draw(sh).ellipse((cx - r + 2, y - r + 3, cx + r + 2, y + r + 3), outline=(0, 0, 0, a // 2), width=4); lay.alpha_composite(sh.filter(ImageFilter.GaussianBlur(3)))
        if u > 0:                                                                     # the circle fills gold, then the tick draws itself
            rr = r * (0.6 + 0.4 * u); d.ellipse((cx - rr, y - rr, cx + rr, y + rr), fill=GOLD + (int(a * min(1, u * 1.5)),))
            p0, p1, p2 = (cx - 11, y + 1), (cx - 4, y + 10), (cx + 12, y - 10); v = min(1.0, max(0.0, (t - tt - 0.12) / 0.3))
            if v > 0:
                m = min(1.0, v * 2); q = (p0[0] + (p1[0] - p0[0]) * m, p0[1] + (p1[1] - p0[1]) * m); d.line([p0, q], fill=(20, 30, 20, a), width=5)
                if v > 0.5: m = (v - 0.5) * 2; q = (p1[0] + (p2[0] - p1[0]) * m, p1[1] + (p2[1] - p1[1]) * m); d.line([p1, q], fill=(20, 30, 20, a), width=5)
        d.ellipse((cx - r, y - r, cx + r, y + r), outline=(255, 255, 255, a), width=4)
        col = GOLD + (a,) if u > 0.5 else (255, 255, 255, a)
        shadowed_text(lay, (cx + 46, y), name, font(54), col)
        if u > 0:                                                                     # a soft strike through the done job
            w = font(54).getlength(name) * ease((t - tt - 0.25) / 0.3); d.line((cx + 46, y + 2, cx + 46 + w, y + 2), fill=(255, 255, 255, int(a * 0.8)), width=3)


_sp = {}
def card(lay, k, t, a0, b0):
    if not (a0 <= t < b0 + 0.3): return
    if k not in _sp:
        im = Image.open(CUT / f"{k}.png").convert("RGBA"); im = im.resize((round(im.width * CARD_H / im.height), CARD_H), Image.LANCZOS)
        sh = Image.new("RGBA", (im.width + 80, im.height + 80)); sh.paste((0, 0, 0, 150), (40, 48), im.split()[3]); _sp[k] = (im, sh.filter(ImageFilter.GaussianBlur(14)))
    im, sh = _sp[k]; k_in = ease((t - a0) / 0.35); k_out = ease((t - b0) / 0.3) if t >= b0 else 0.0
    x = CARD_CX - im.width / 2 + (1 - k_in) * 300 + k_out * 300; al = min(k_in, 1 - k_out)
    if al <= 0: return
    for src, ox in ((sh, -40), (im, 0)):
        s = src.copy(); s.putalpha(s.split()[3].point(lambda v: int(v * al))); lay.alpha_composite(s, (int(x + ox), int(CARD_TOP + ox)))


def timer(lay, t):
    a0, b0 = TIMER
    if not (a0 <= t < b0): return
    k = ease((t - a0) / 0.3); cx, cy, r = 540, 760, 92; d = ImageDraw.Draw(lay); a = int(255 * k)
    sh = Image.new("RGBA", lay.size); ImageDraw.Draw(sh).ellipse((cx - r, cy - r + 6, cx + r, cy + r + 6), fill=(0, 0, 0, int(a * 0.45))); lay.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12)))
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(255, 255, 255, a), width=7)
    sweep = 360 * min(1.0, (t - a0) / (b0 - a0 - 0.2)); d.pieslice((cx - r + 14, cy - r + 14, cx + r - 14, cy + r - 14), -90, -90 + sweep, fill=GOLD + (int(a * 0.85),))
    shadowed_text(lay, (cx, cy + r + 52), "2–3 min", font(58), (255, 255, 255, a), anchor="mm")


def grad(f, a0=0.45, y0=0.74):
    g = np.clip((np.arange(H) / H - y0) / (1 - y0), 0, 1) ** 1.2 * a0; f = f * (1 - g[:, None, None])
    top = np.clip(1 - np.arange(H) / (H * 0.30), 0, 1) ** 1.6 * 0.30; return f * (1 - top[:, None, None])     # a little darker at the top for the list


_st = {}
def still(k):
    if k not in _st: _st[k] = Image.open(HERE / f"{k}_916.png").convert("RGB")
    return _st[k]


def zoom(im, z, cx=0.5, cy=0.5):
    w, h = im.width / z, im.height / z; x, y = (im.width - w) * cx, (im.height - h) * cy; return im.resize((W, H), Image.BICUBIC, box=(x, y, x + w, y + h))


def combo(lay, t):
    if t < END_IN: return
    for k, h, cx, dl in COMBO:
        u = ease((t - END_IN - dl) / 0.5)
        if u <= 0: continue
        key = ("combo", k)
        if key not in _sp:
            im = Image.open(CUT / f"{k}.png").convert("RGBA"); _sp[key] = im.resize((round(im.width * h / im.height), h), Image.LANCZOS)
        im = _sp[key]; y0 = COMBO_BASE - h + (1 - u) * 400; x0 = cx - im.width / 2
        g = Image.new("RGBA", (int(im.width * 1.5), 90)); ImageDraw.Draw(g).ellipse((0, 20, g.width, 70), fill=(0, 0, 0, int(140 * u)))
        lay.alpha_composite(g.filter(ImageFilter.GaussianBlur(14)), (int(cx - g.width / 2), COMBO_BASE - 45))
        s2 = im.copy(); s2.putalpha(s2.split()[3].point(lambda v: int(v * min(1.0, u * 1.6)))); lay.alpha_composite(s2, (int(x0), int(y0)))


def frame(t):
    name, a, b, trim = next((s for s in SHOTS if s[1] <= t < s[2]), SHOTS[-1])
    if name == "end":                                                                 # the clean kitchen, a slow push-in, darker under the end card
        im = zoom(still("s_end"), 1.0 + 0.06 * ease((t - a) / 5.5), 0.6, 0.45); f = np.asarray(im).astype(np.float32)
        e = ease((t - END_IN + 0.2) / 0.6); f = f * (1 - 0.45 * e); f = grad(f, 0.45 + 0.25 * e, 0.62)
        f = f.clip(0, 255).astype("uint8")
    else:
        c = clip(name); f = grad(c[min(len(c) - 1, max(0, int(round((t - a + trim) * FPS))))].astype(np.float32)).clip(0, 255).astype("uint8")
    lay = Image.new("RGBA", (W, H)); checklist(lay, t)
    for k, a0, b0 in CARDS: card(lay, k, t, a0, b0)
    timer(lay, t); combo(lay, t)
    out = Image.fromarray(f).convert("RGBA"); out.alpha_composite(lay); return np.asarray(out.convert("RGB"))


def natural(end, wav):
    inp, fl, mix = [], [], []
    for n, (k, a, b, trim) in enumerate([x for x in SHOTS if x[0] in NAT and x[1] < end]):       # the end still has no sound
        L = min(b, end) - a; inp += ["-i", str(OUT / f"{k}.mp4")]
        fl.append(f"[{n}:a]atrim={trim}:{trim + L},asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st={L - 0.2}:d=0.2,volume={NAT[k]},adelay={int(a * 1000)}:all=1[a{n}]"); mix.append(f"[a{n}]")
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
