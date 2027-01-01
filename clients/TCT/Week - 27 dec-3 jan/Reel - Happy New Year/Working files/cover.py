"""Covers: cover.jpg (full 9:16 frame of the reel at COVER_T with the logo, as in the video) and cover 3x4-safe.jpg
(logo, "Happy New Year 2027" and both mascots inside Instagram's 3:4 grid crop, y 240-1680).
  python cover.py [t]"""
import subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from cast_paths import FFMPEG
import build as B

HERE = Path(__file__).parent; REEL = HERE.parent; W, H = 1080, 1920
COVER_T = float(sys.argv[1]) if len(sys.argv) > 1 else 1.9
logo = Image.open(HERE / "brand/logo.png").convert("RGBA"); logo = logo.crop(logo.getbbox())
def lg(w): return logo.resize((w, int(logo.height * w / logo.width)), Image.LANCZOS)

raw = subprocess.run([FFMPEG, "-v", "error", "-ss", str(COVER_T), "-i", str(HERE / "out/cast/pic.mp4"), "-frames:v", "1",
                      "-f", "rawvideo", "-pix_fmt", "rgba", "-"], capture_output=True, check=True).stdout
frame = Image.frombytes("RGBA", (W, H), raw)

# full 9:16: the frame as the video shows it (logo top-left, same place as the CAST overlay)
c = frame.copy(); l = lg(216); c.alpha_composite(l, (int(0.136 * W - l.width / 2), int(0.065 * H - l.height / 2)))
c.convert("RGB").save(REEL / "cover.jpg", quality=92)

# 3:4-safe: the paper colour of the frame, logo centred at the top of the safe band, the title, then the mascots
paper = tuple(int(v) for v in np.median(np.asarray(frame.convert("RGB"))[20:200, 300:800].reshape(-1, 3), axis=0))
c = Image.new("RGBA", (W, H), paper + (255,))
l = lg(250); c.alpha_composite(l, ((W - l.width) // 2, 262))
B.place(c, B.HNY, W / 2, 560, 1.0, 1.0); B.place(c, B.YR, W / 2, 740, 1.0, 1.0)
band = frame.crop((0, 1090, W, 1630))                 # both mascots with their shadows
c.alpha_composite(band, (0, 1110))
c.convert("RGB").save(REEL / "cover 3x4-safe.jpg", quality=92)
print("covers saved, t =", COVER_T, "paper", paper)
