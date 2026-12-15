"""Covers for "Ask before you pay": cover.jpg (the exported frame at 3.1 s: four fingers + hook card) and
cover 3x4-safe.jpg (the same raw frame rebuilt so the logo and hook sit inside Instagram's 3:4 grid crop, y 0.125-0.875).
Run with CAST's venv python from this folder; needs ffmpeg (CAST's bundled one)."""
import subprocess
from pathlib import Path
from PIL import Image

HERE = Path(__file__).parent; REEL = HERE.parent; G = HERE / "graphics" / "gfx"
FF = r"C:/Users/ryash/OneDrive/Documents/GitHub/CAST/backend/venv/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v9.0.2.exe"
T = 3.1  # take time = timeline time here (before the first cut)


def grab(src, dst):
    subprocess.run([FF, "-v", "error", "-y", "-ss", str(T), "-i", str(src), "-frames:v", "1", "-vf", "scale=1080:1920", str(dst)], check=True)


def place(im, name, cx, cy, w):
    o = Image.open(G / f"{name}.png"); W = int(w * 1080); o = o.resize((W, int(o.height * W / o.width)), Image.LANCZOS)
    im.alpha_composite(o, (int(cx * 1080 - W / 2), int(cy * 1920 - o.height / 2)))


grab(REEL / "EDU_Reel2_full_v1.mp4", HERE / "cover_full.png")
Image.open(HERE / "cover_full.png").convert("RGB").save(REEL / "cover.jpg", quality=92)

grab(HERE / "out" / "ext2.mp4", HERE / "cover_raw.png")
im = Image.open(HERE / "cover_raw.png").convert("RGBA")
place(im, "logo_box", 0.86, 0.19, 0.12)                                   # logo moved down into the 3:4 area
place(im, "hook", 0.5, 0.80, Image.open(G / "hook.png").width / 2 / 1080)  # hook card raised above y 0.875
im.convert("RGB").save(REEL / "cover 3x4-safe.jpg", quality=92)
for p in ("cover_full.png", "cover_raw.png"): (HERE / p).unlink()
print("covers ok")
