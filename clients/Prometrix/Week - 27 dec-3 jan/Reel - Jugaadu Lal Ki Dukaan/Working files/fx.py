"""Local cartoon effects for the Jugaadu Lal reel (free, no generation): rendered with PIL and piped to ffmpeg, 720x1280 at 24 fps with a silent track.
  python fx.py freeze   -> out/A_freeze.mp4  freeze-frame punch-in on A, then an iris closing on his face
  python fx.py irisB    -> out/B_iris.mp4    B's frames 0.5-1.0 s with an iris opening on him
  python fx.py phone    -> out/E_phone.mp4   his posted reel: '3 views', 'Mummy' comment
  python fx.py bursts   -> graphics/burst_*.png  comic sound-word bursts (overlays)"""
import math, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import cast_paths

HERE = Path(__file__).parent; OUT = HERE / "out"; G = HERE / "graphics"; G.mkdir(exist_ok=True)
W, H, FPS = 720, 1280, 24
FONT = "C:/Windows/Fonts/"


def font(name, size): return ImageFont.truetype(FONT + name, size)


def frame_at(clip, t):
    raw = subprocess.run([cast_paths.FFMPEG, "-v", "error", "-ss", f"{t:.3f}", "-i", str(OUT / clip), "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         capture_output=True, check=True).stdout
    return Image.frombytes("RGB", (W, H), raw)


def frames_between(clip, a, b):
    raw = subprocess.run([cast_paths.FFMPEG, "-v", "error", "-ss", f"{a:.3f}", "-t", f"{b - a:.3f}", "-i", str(OUT / clip), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         capture_output=True, check=True).stdout
    n = len(raw) // (W * H * 3)
    return [Image.frombytes("RGB", (W, H), raw[i * W * H * 3:(i + 1) * W * H * 3]) for i in range(n)]


def write(name, frames):
    p = subprocess.Popen([cast_paths.FFMPEG, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-shortest", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "16",
                          "-c:a", "aac", "-b:a", "128k", str(OUT / name)], stdin=subprocess.PIPE)
    for f in frames: p.stdin.write(f.convert("RGB").tobytes())
    p.stdin.close(); p.wait(); print(name, len(frames), "frames", round(len(frames) / FPS, 3), "s")


def ease_out_back(x, s=1.9):
    x = min(max(x, 0), 1); x -= 1; return x * x * ((s + 1) * x + s) + 1


def zoom(img, z, cx, cy):
    """Scale img by z around the point (cx, cy) given as shares of the frame, keeping that point fixed."""
    big = img.resize((round(W * z), round(H * z)), Image.LANCZOS)
    x0 = min(max(cx * W * z - cx * W, 0), big.width - W); y0 = min(max(cy * H * z - cy * H, 0), big.height - H)
    return big.crop((round(x0), round(y0), round(x0) + W, round(y0) + H))


def iris(img, r, cx, cy):
    """Classic cartoon iris: black everywhere outside a circle of radius r (px) at (cx, cy) shares, with a thin dark ring."""
    m = Image.new("L", (W, H), 0); d = ImageDraw.Draw(m)
    X, Y = cx * W, cy * H
    if r > 0: d.ellipse((X - r, Y - r, X + r, Y + r), fill=255)
    out = Image.composite(img, Image.new("RGB", (W, H), (12, 8, 6)), m)
    return out


def freeze():
    src = frame_at("A.mp4", 3.6); cx, cy = 0.47, 0.30          # his face
    n = round(1.3 * FPS); frames = []
    for i in range(n):
        t = i / FPS
        z = 1 + 0.18 * ease_out_back(t / 0.22)
        f = zoom(src, z, cx, cy)
        if t < 2 / FPS: f = Image.blend(f, Image.new("RGB", (W, H), "white"), 0.55)   # camera-snap flash
        if t >= 0.8:                                                                  # iris closes 0.8-1.3 s
            k = (t - 0.8) / 0.5; r = 900 * (1 - k) ** 1.6 if k < 0.98 else 0
            f = iris(f, r, 0.5, 0.36)
        frames.append(f)
    write("A_freeze.mp4", frames)


def iris_b():
    src = frames_between("B.mp4", 0.5, 1.0); out = []
    for i, f in enumerate(src):
        k = i / max(len(src) - 1, 1); r = 40 + 1000 * k ** 1.4
        out.append(iris(f, r, 0.35, 0.55))
    write("B_iris.mp4", out)


def burst_bg(t):
    """Yellow-orange cartoon sunburst, rays turning slowly."""
    img = Image.new("RGB", (W, H), (255, 196, 40)); d = ImageDraw.Draw(img)
    cx, cy, n = W / 2, H * 0.46, 18; R = 1600; a0 = t * 0.35
    for k in range(n):
        a = a0 + k * 2 * math.pi / n; b = a + math.pi / n
        d.polygon([(cx, cy), (cx + R * math.cos(a), cy + R * math.sin(a)), (cx + R * math.cos(b), cy + R * math.sin(b))], fill=(255, 168, 28))
    return img


def heart(d, x, y, s, fill):
    pts = []
    for k in range(60):
        a = k / 60 * 2 * math.pi
        hx = 16 * math.sin(a) ** 3; hy = -(13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a))
        pts.append((x + hx * s, y + hy * s))
    d.polygon(pts, fill=fill)


def phone():
    shot = frame_at("D.mp4", 0.4)                        # his proud pose, as the posted reel's picture
    n = round(2.8 * FPS); frames = []
    PW, PH = 480, 880; sw, sh_ = PW - 36, PH - 36; k = max(sw / W, sh_ / H); scr = shot.resize((round(W * k), round(H * k)), Image.LANCZOS); scr = scr.crop(((scr.width - sw) // 2, 0, (scr.width - sw) // 2 + sw, sh_))
    f_big = font("segoeuib.ttf", 44); f_mid = font("segoeuib.ttf", 30); f_sm = font("segoeuib.ttf", 26)
    for i in range(n):
        t = i / FPS
        bg = burst_bg(t)
        ph = Image.new("RGBA", (PW, PH), (0, 0, 0, 0)); d = ImageDraw.Draw(ph)
        d.rounded_rectangle((0, 0, PW - 1, PH - 1), 54, fill=(34, 30, 38), outline=(40, 22, 12), width=8)
        ph.paste(scr, (18, 18), None)
        d = ImageDraw.Draw(ph)
        d.rounded_rectangle((0, 0, PW - 1, PH - 1), 54, outline=(40, 22, 12), width=8)
        d.rounded_rectangle((PW / 2 - 60, 30, PW / 2 + 60, 52), 11, fill=(20, 18, 22))            # notch
        # bottom shade + views counter
        shade = Image.new("RGBA", (PW - 36, 170), (0, 0, 0, 0)); sd = ImageDraw.Draw(shade)
        for yy in range(170): sd.line((0, yy, PW, yy), fill=(0, 0, 0, int(170 * yy / 170)))
        ph.alpha_composite(shade, (18, PH - 18 - 170))
        views = 0 if t < 0.35 else 1 if t < 0.6 else 2 if t < 0.85 else 3
        ex, ey = 44, PH - 92                                                                  # eye icon
        d.ellipse((ex, ey, ex + 46, ey + 28), outline="white", width=5); d.ellipse((ex + 15, ey + 6, ex + 31, ey + 22), fill="white")
        d.text((ex + 60, ey - 14), f"{views} view" + ("" if views == 1 else "s"), font=f_big, fill="white")
        # comment bubble slides up from 1.0 s
        if t >= 1.0:
            k = ease_out_back((t - 1.0) / 0.3, 1.4); by = PH - 250 - 0 * k + (1 - k) * 60
            bub = Image.new("RGBA", (PW - 70, 96), (0, 0, 0, 0)); bd = ImageDraw.Draw(bub)
            bd.rounded_rectangle((0, 0, PW - 71, 95), 26, fill=(255, 255, 255, 240), outline=(40, 22, 12), width=4)
            bd.ellipse((14, 18, 74, 78), fill=(244, 150, 170))                                    # avatar
            bd.text((88, 10), "Mummy", font=f_mid, fill=(30, 30, 30)); heart(bd, 88 + bd.textlength("Mummy", font=f_mid) + 26, 30, 1.0, (232, 40, 70))
            bd.text((88, 48), "Bahut badhiya beta!", font=f_sm, fill=(60, 60, 60))
            bub.putalpha(Image.eval(bub.getchannel("A"), lambda v: int(v * min(1, (t - 1.0) / 0.12))))
            ph.alpha_composite(bub, (35, round(by)))
        # pop-in scale and a slight tilt
        s = 0.55 + 0.45 * ease_out_back(t / 0.28); s = max(s, 0.05)
        php = ph.resize((max(1, round(PW * s)), max(1, round(PH * s))), Image.LANCZOS).rotate(-4, expand=True, resample=Image.BICUBIC)
        sh = Image.new("RGBA", php.size, (0, 0, 0, 0)); sh.putalpha(Image.eval(php.getchannel("A"), lambda v: v // 3))
        x0 = (W - php.width) // 2; y0 = round(H * 0.46 - php.height / 2)
        bg = bg.convert("RGBA"); bg.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)), (x0 + 16, y0 + 22)); bg.alpha_composite(php, (x0, y0))
        frames.append(bg)
    write("E_phone.mp4", frames)


def bursts():
    for name, word, rot in (("dhad", "DHAD!", -8), ("dhamm", "DHAMM!", 6), ("bonk", "TAKK!", -6)):
        S = 620; img = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
        pts = []; n = 14
        for k in range(n * 2):
            a = k * math.pi / n; r = (S * 0.48 if k % 2 == 0 else S * 0.33) * (1 + 0.06 * math.sin(k * 2.3))
            pts.append((S / 2 + r * math.cos(a), S / 2 + r * 0.72 * math.sin(a)))
        d.polygon(pts, fill=(255, 222, 40), outline=(40, 22, 12)); d.line(pts + [pts[0]], fill=(40, 22, 12), width=10, joint="curve")
        f = font("impact.ttf", 128); tw = d.textlength(word, font=f)
        d.text(((S - tw) / 2, S / 2 - 80), word, font=f, fill=(226, 36, 28), stroke_width=8, stroke_fill=(40, 22, 12))
        img = img.rotate(rot, resample=Image.BICUBIC); bb = img.getbbox(); img.crop(bb).save(G / f"burst_{name}.png"); print("burst", name)


if __name__ == "__main__":
    {"freeze": freeze, "irisB": iris_b, "phone": phone, "bursts": bursts}[sys.argv[1]]()
