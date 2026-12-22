"""Covers for the presenter reel: her hook frame from the clean picture (no CAST texts), the title in big white serif,
the RightStep logo. cover.jpg has the logo in its reel spot; cover 3x4-safe.jpg keeps logo + title inside Instagram's
centre 3:4 grid crop (y 240-1680 of 1920).
  python cover.py <frame_no>"""
import subprocess, sys
from cast_paths import FFMPEG
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).parent; OUT = HERE / "out"; REEL = HERE.parent; W, H = 1080, 1920
TB = "C:/Windows/Fonts/timesbd.ttf"


def frame(n):
    p = OUT / f"cover_src_{n}.png"
    subprocess.run([FFMPEG, "-y", "-loglevel", "error", "-i", str(OUT / "pic2_full.mp4"), "-vf", f"select=eq(n\\,{n})",
                    "-fps_mode", "passthrough", "-frames:v", "1", str(p)], check=True)
    return Image.open(p).convert("RGBA")


def title(img, y0):
    lines = [("Marks ne stream chuni…", 82), ("ya tumne?", 150)]
    shadow = Image.new("RGBA", img.size, (0, 0, 0, 0)); sd = ImageDraw.Draw(shadow); d = ImageDraw.Draw(img); y = y0
    for txt, size in lines:
        f = ImageFont.truetype(TB, size); w = f.getlength(txt); x = (W - w) / 2
        sd.text((x, y + 4), txt, font=f, fill=(0, 0, 0, 255), stroke_width=10, stroke_fill=(0, 0, 0, 255)); y += int(size * 1.12)
    soft = shadow.filter(ImageFilter.GaussianBlur(16))
    for _ in range(2): img.alpha_composite(soft)              # deep, soft shadow: the first line sits on her white tee
    y = y0
    for txt, size in lines:
        f = ImageFont.truetype(TB, size); w = f.getlength(txt); d.text(((W - w) / 2, y), txt, font=f, fill=(255, 255, 255, 255)); y += int(size * 1.12)


def logo(img, cx, cy, w):
    lg = Image.open(HERE / "brand" / "rs_logo.png").convert("RGBA")
    s = w / (lg.width * 760 / 840); lg = lg.resize((round(lg.width * s), round(lg.height * s)), Image.LANCZOS)
    img.alpha_composite(lg, (round(cx - lg.width / 2), round(cy - lg.height / 2)))


if __name__ == "__main__":
    base = frame(int(sys.argv[1]))
    # soft dark gradient at the bottom so the title reads on the trousers/backdrop
    grad = Image.new("L", (1, H)); grad.putdata([int(max(0, (y - 1150) / 770) ** 1.4 * 170) for y in range(H)])
    shade = Image.new("RGBA", (W, H), (0, 0, 0, 255)); shade.putalpha(grad.resize((W, H)))
    a = base.copy(); a.alpha_composite(shade); title(a, 1330); logo(a, 0.875 * W, 0.088 * H, 0.2 * W)
    a.convert("RGB").save(REEL / "cover.jpg", quality=92)
    b = base.copy(); b.alpha_composite(shade); title(b, 1330); logo(b, 0.875 * W, 262 + 0.1 * W, 0.2 * W)
    b.convert("RGB").save(REEL / "cover 3x4-safe.jpg", quality=92)
    print("covers saved")
