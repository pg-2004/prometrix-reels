"""Covers: the full chat (all four messages + the half-typed reply) from the stage clip, the bottom line in big white serif,
the RightStep logo. cover.jpg = logo in its reel spot; cover 3x4-safe.jpg keeps logo + title inside Instagram's 3:4 crop (y 240-1680).
  python cover.py <frame_no>"""
import subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from cast_paths import FFMPEG
HERE = Path(__file__).parent; OUT = HERE / "out"; REEL = HERE.parent; W, H = 1080, 1920
TB = "C:/Windows/Fonts/timesbd.ttf"


def frame(n):
    p = OUT / f"cover_src_{n}.png"
    subprocess.run([FFMPEG, "-y", "-loglevel", "error", "-i", str(OUT / "stage_v2.mp4"), "-vf", f"select=eq(n\\,{n})",
                    "-fps_mode", "passthrough", "-frames:v", "1", str(p)], check=True)
    return Image.open(p).convert("RGBA")


def title(img, y0, size=84):
    lines = [("Sabne bata diya…", size), ("tumse kisi ne poocha?", size)]
    shadow = Image.new("RGBA", img.size, (0, 0, 0, 0)); sd = ImageDraw.Draw(shadow); d = ImageDraw.Draw(img); y = y0
    for txt, size in lines:
        f = ImageFont.truetype(TB, size); x = (W - f.getlength(txt)) / 2
        sd.text((x, y + 4), txt, font=f, fill=(0, 0, 0, 255), stroke_width=10, stroke_fill=(0, 0, 0, 255)); y += int(size * 1.15)
    soft = shadow.filter(ImageFilter.GaussianBlur(16))
    for _ in range(2): img.alpha_composite(soft)
    y = y0
    for txt, size in lines:
        f = ImageFont.truetype(TB, size); d.text(((W - f.getlength(txt)) / 2, y), txt, font=f, fill=(255, 255, 255, 255)); y += int(size * 1.15)


def logo(img, cx, cy, w):
    lg = Image.open(HERE / "brand" / "rs_logo.png").convert("RGBA")
    s = w / (lg.width * 760 / 840); lg = lg.resize((round(lg.width * s), round(lg.height * s)), Image.LANCZOS)
    img.alpha_composite(lg, (round(cx - lg.width / 2), round(cy - lg.height / 2)))


if __name__ == "__main__":
    base = frame(int(sys.argv[1]))
    a = base.copy(); title(a, 1640); logo(a, 0.875 * W, 0.075 * H, 0.17 * W); a.convert("RGB").save(REEL / "cover.jpg", quality=92)
    # 3:4-safe: the chat shrunk to 0.80 and lifted, so the phone, title and logo all sit inside y 240-1680
    b = base.filter(ImageFilter.GaussianBlur(40)); k = 0.80; sm = base.resize((round(W * k), round(H * k)), Image.LANCZOS)
    b.alpha_composite(sm, ((W - sm.width) // 2, 190))
    title(b, 1508, 72); logo(b, 0.885 * W, 330, 0.14 * W); b.convert("RGB").save(REEL / "cover 3x4-safe.jpg", quality=92)
    print("covers saved")
