"""Local cartoon effects for the Jugaadu Lal reel (free, no generation): rendered with PIL and piped to ffmpeg, 720x1280 at 24 fps with a silent track.
  python fx.py freeze   -> out/A_freeze.mp4  freeze-frame punch-in on A, then an iris closing on his face
  python fx.py irisB    -> out/B_iris.mp4    B's frames 0.5-1.0 s with an iris opening on him
  python fx.py phone    -> out/E_phone.mp4   his posted reel: '3 views', 'Mummy' comment
  python fx.py post     -> out/G_post.mp4    his post: blurry thumb photo, Mummy's comment
  python fx.py map      -> out/N_map.mp4     BEACON's work: pin drops on his shop, listing card
  python fx.py end      -> out/T_end.mp4     end-card base: the four bots bounce in on cream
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


def freeze(length=1.3, name="A_freeze.mp4"):
    """length 1.3 s (no narrator) or 2.0 s (narrator: the punchline lands as the iris closes); the iris takes the last 0.5 s."""
    src = frame_at("A.mp4", 3.6); cx, cy = 0.47, 0.30          # his face
    n = round(length * FPS); frames = []; i0 = length - 0.5
    for i in range(n):
        t = i / FPS
        z = 1 + 0.18 * ease_out_back(t / 0.22)
        f = zoom(src, z, cx, cy)
        if t < 2 / FPS: f = Image.blend(f, Image.new("RGB", (W, H), "white"), 0.55)   # camera-snap flash
        if t >= i0:                                                                   # iris closes over the last 0.5 s
            k = (t - i0) / 0.5; r = 900 * (1 - k) ** 1.6 if k < 0.98 else 0
            f = iris(f, r, 0.5, 0.36)
        frames.append(f)
    write(name, frames)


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
    n = round(4.0 * FPS); frames = []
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


def post():
    """His social post: a big blurry photo of his own thumb, 'Naya stock aa gaya!!!', then Mummy's comment."""
    n = round(2.4 * FPS); frames = []
    CW, CH = 600, 860; PHW, PHH = 552, 470
    th = Image.new("RGB", (PHW, PHH), (120, 160, 90)); d = ImageDraw.Draw(th)             # shelves behind, then the thumb
    for k in range(7): d.rectangle((k * 80, 0, k * 80 + 60, PHH), fill=[(230, 80, 60), (250, 200, 60), (70, 140, 220), (90, 190, 90)][k % 4])
    d.rounded_rectangle((110, 60, 470, 760), 180, fill=(226, 160, 128), outline=(150, 90, 70), width=10)       # thumb
    d.rounded_rectangle((180, 95, 400, 300), 100, fill=(250, 214, 200), outline=(190, 130, 110), width=6)      # nail
    for yy in (380, 410): d.arc((150, yy, 430, yy + 60), 200, 340, fill=(170, 105, 85), width=7)               # knuckle creases
    th = th.filter(ImageFilter.GaussianBlur(7))
    f_name = font("segoeuib.ttf", 30); f_t = font("segoeui.ttf", 22); f_cap = font("segoeuib.ttf", 34); f_mid = font("segoeuib.ttf", 28); f_sm = font("segoeuib.ttf", 26)
    for i in range(n):
        t = i / FPS
        bg = Image.new("RGB", (W, H), (70, 170, 240)); bd = ImageDraw.Draw(bg); cx, cy = W / 2, H * 0.46
        for k in range(18):
            a = t * 0.35 + k * math.pi / 9; b = a + math.pi / 18
            bd.polygon([(cx, cy), (cx + 1600 * math.cos(a), cy + 1600 * math.sin(a)), (cx + 1600 * math.cos(b), cy + 1600 * math.sin(b))], fill=(50, 140, 220))
        card = Image.new("RGBA", (CW, CH), (0, 0, 0, 0)); d = ImageDraw.Draw(card)
        d.rounded_rectangle((0, 0, CW - 1, CH - 1), 34, fill=(255, 255, 255), outline=(40, 22, 12), width=7)
        d.ellipse((24, 22, 94, 92), fill=(232, 178, 40), outline=(40, 22, 12), width=3)
        d.text((110, 24), "Lal General Store", font=f_name, fill=(25, 25, 25)); d.text((110, 62), "Just now", font=f_t, fill=(120, 120, 120))
        d.text((26, 110), "Naya stock aa gaya!!!", font=f_cap, fill=(25, 25, 25))
        card.paste(th, (24, 168))
        d.line((24, 660, CW - 24, 660), fill=(225, 225, 225), width=2)
        heart(d, 46, 694, 1.1, (232, 40, 70)); d.text((76, 676), "1", font=f_mid, fill=(60, 60, 60))
        if t >= 1.15:                                                                         # Mummy's comment
            k = ease_out_back((t - 1.15) / 0.3, 1.4)
            bub = Image.new("RGBA", (CW - 48, 110), (0, 0, 0, 0)); b2 = ImageDraw.Draw(bub)
            b2.rounded_rectangle((0, 0, CW - 49, 109), 24, fill=(240, 242, 245), outline=(40, 22, 12), width=3)
            b2.ellipse((14, 22, 76, 84), fill=(244, 150, 170))
            b2.text((92, 14), "Mummy", font=f_mid, fill=(30, 30, 30)); heart(b2, 92 + b2.textlength("Mummy", font=f_mid) + 24, 32, 0.9, (232, 40, 70))
            b2.text((92, 56), "Beta, ye kya hai?", font=f_sm, fill=(60, 60, 60))
            card.alpha_composite(bub, (24, round(730 + (1 - k) * 50)))
        s = max(0.05, 0.55 + 0.45 * ease_out_back(t / 0.28))
        cp = card.resize((max(1, round(CW * s)), max(1, round(CH * s))), Image.LANCZOS).rotate(3, expand=True, resample=Image.BICUBIC)
        sh = Image.new("RGBA", cp.size, (0, 0, 0, 0)); sh.putalpha(Image.eval(cp.getchannel("A"), lambda v: v // 3))
        x0 = (W - cp.width) // 2; y0 = round(H * 0.47 - cp.height / 2)
        bg = bg.convert("RGBA"); bg.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)), (x0 + 16, y0 + 22)); bg.alpha_composite(cp, (x0, y0))
        frames.append(bg)
    write("G_post.mp4", frames)


def mapcard():
    """BEACON's work: a cartoon map, a red pin bouncing onto his shop, and his listing card (name, open now, directions/call). No ratings or results."""
    n = round(2.6 * FPS); frames = []
    base = Image.new("RGB", (W, H), (246, 236, 210)); d = ImageDraw.Draw(base)
    d.ellipse((-120, 820, 300, 1180), fill=(176, 220, 150)); d.ellipse((480, 120, 900, 420), fill=(176, 220, 150))       # parks
    for x in (150, 400, 610): d.line((x, 0, x - 60, H), fill=(255, 255, 255), width=46)
    for y in (260, 560, 900): d.line((0, y, W, y + 40), fill=(255, 255, 255), width=46)
    d.line((0, 720, W, 640), fill=(255, 214, 110), width=60)                                                        # main road
    for x, y in ((90, 120), (300, 400), (520, 760), (240, 1000), (560, 1060)): d.rounded_rectangle((x, y, x + 90, y + 70), 12, fill=(222, 206, 176))
    sx, sy = 330, 600                                                                                               # his shop
    f_n = font("segoeuib.ttf", 40); f_s = font("segoeui.ttf", 28); f_b = font("segoeuib.ttf", 28)
    for i in range(n):
        t = i / FPS; img = base.copy().convert("RGBA"); d = ImageDraw.Draw(img)
        d.rounded_rectangle((sx - 55, sy - 40, sx + 55, sy + 40), 14, fill=(232, 178, 40), outline=(40, 22, 12), width=5)   # shop icon
        d.polygon([(sx - 65, sy - 38), (sx + 65, sy - 38), (sx, sy - 90)], fill=(214, 84, 52), outline=(40, 22, 12))
        k = min(1, t / 0.45); drop = (1 - ease_out_back(k, 2.4)) * -500; py = sy - 120 + drop                       # pin drops and bounces
        pr = 62
        d.ellipse((sx - pr, py - pr * 2.1, sx + pr, py - pr * 0.1), fill=(226, 40, 46), outline=(40, 22, 12), width=6)
        d.polygon([(sx - pr * 0.72, py - pr * 0.55), (sx + pr * 0.72, py - pr * 0.55), (sx, py + pr * 0.5)], fill=(226, 40, 46))
        d.ellipse((sx - 24, py - pr * 1.35, sx + 24, py - pr * 0.6), fill="white")
        if t > 0.45:                                                                                                  # glow rings
            for r_ in range(3):
                rr = 40 + ((t - 0.45) * 160 + r_ * 50) % 150
                d.ellipse((sx - rr, sy + 50 - rr * 0.35, sx + rr, sy + 50 + rr * 0.35), outline=(226, 40, 46, max(0, int(200 - rr))), width=4)
        if t >= 0.7:                                                                                                  # listing card slides up
            kk = ease_out_back((t - 0.7) / 0.35, 1.3); cy = 1270 - 420 * kk
            card = Image.new("RGBA", (640, 330), (0, 0, 0, 0)); cd = ImageDraw.Draw(card)
            cd.rounded_rectangle((0, 0, 639, 329), 34, fill=(255, 255, 255), outline=(40, 22, 12), width=6)
            cd.text((36, 30), "Lal General Store", font=f_n, fill=(25, 25, 25))
            cd.text((36, 88), "Kirana store", font=f_s, fill=(110, 110, 110))
            cd.text((36, 130), "Open now", font=f_b, fill=(30, 150, 70))
            for j, lab in enumerate(("Directions", "Call")):
                x0 = 36 + j * 300; cd.rounded_rectangle((x0, 210, x0 + 260, 286), 38, fill=(40, 120, 230) if j == 0 else (255, 255, 255), outline=(40, 120, 230), width=4)
                tw = cd.textlength(lab, font=f_b); cd.text((x0 + 130 - tw / 2, 230), lab, font=f_b, fill="white" if j == 0 else (40, 120, 230))
            img.alpha_composite(card, (40, round(cy)))
        frames.append(img)
    write("N_map.mp4", frames)


def endcard():
    """End card base: cream like the bot sheet, slow soft rays, the four bots (cut from bot_sheet.png's top row) bounce in one by one, then bob.
    Logo, button text, URL and the AI label go on top as CAST items."""
    sheet = Image.open(HERE / "bot_sheet.png").convert("RGB"); bgc = sheet.getpixel((10, 10))
    cols = [(40, 250), (262, 492), (502, 738), (742, 1004)]; top, bot = 185, 705
    bots = []
    for x0, x1 in cols:
        b = sheet.crop((x0, top, x1, bot)).convert("RGBA"); a = np.array(b).astype(int)
        diff = np.abs(a[:, :, :3] - np.array(bgc)).sum(axis=2); alpha = np.clip((diff - 18) * 6, 0, 255).astype(np.uint8)
        b.putalpha(Image.fromarray(alpha)); bots.append(b.resize((round(b.width * 0.66), round(b.height * 0.66)), Image.LANCZOS))
    n = round(5.0 * FPS); frames = []
    total_w = sum(b.width for b in bots) + 3 * 14; base_y = round(H * 0.60)
    for i in range(n):
        t = i / FPS
        img = Image.new("RGB", (W, H), bgc); d = ImageDraw.Draw(img); cx, cy = W / 2, H * 0.40
        for k in range(16):
            a = t * 0.12 + k * math.pi / 8; b2 = a + math.pi / 16
            d.polygon([(cx, cy), (cx + 1600 * math.cos(a), cy + 1600 * math.sin(a)), (cx + 1600 * math.cos(b2), cy + 1600 * math.sin(b2))], fill=tuple(max(0, c - 8) for c in bgc))
        img = img.convert("RGBA"); x = (W - total_w) // 2
        for j, b in enumerate(bots):
            t0 = 0.25 + j * 0.18; k = (t - t0) / 0.35
            if k > 0:
                s = 0.3 + 0.7 * ease_out_back(k, 2.2); bob = math.sin((t - t0) * 4 + j) * 6 if k >= 1 else 0
                bb = b.resize((max(1, round(b.width * s)), max(1, round(b.height * s))), Image.LANCZOS)
                img.alpha_composite(bb, (round(x + (b.width - bb.width) / 2), round(base_y - bb.height + bob)))
            x += b.width + 14
        frames.append(img)
    write("T_end.mp4", frames)


def bursts():
    for name, word, rot in (("dhad", "DHAD!", -8), ("dhamm", "DHAMM!", 6), ("bonk", "TAKK!", -6), ("chapak", "CHAPAK!", 7)):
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
    {"freeze": freeze, "freeze2": lambda: freeze(2.0, "A_freeze2.mp4"), "irisB": iris_b, "phone": phone, "post": post, "map": mapcard, "end": endcard, "bursts": bursts}[sys.argv[1]]()
