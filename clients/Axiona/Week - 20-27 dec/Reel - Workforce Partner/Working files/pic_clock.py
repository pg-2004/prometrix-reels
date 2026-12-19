"""Picture of the Axiona Consultancy "Workforce Partner" opening sample (30 fps, 1080x1920), frame by frame from Omni clip c1:
  0 - SLOW_END   c1 0-2.75 s played slower (gears turning), so the shudder lands on "slows down"
  SLOW_END -     c1 from 2.75 s at normal speed (shudder, then still, camera pushes in); a small punch-in on each pain word
Navy shades at the top (logo) and bottom (words). Texts, logo, voice and bed are added in CAST (tl.py).
  python pic.py still <t> [t...]   -> qc/still_<t>.jpg
  python pic.py render <end> <name> -> out/<name>.mp4"""
import subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image
from cast_paths import FFMPEG as FF
HERE = Path(__file__).parent; OUT = HERE / "out"; QC = HERE / "qc"; QC.mkdir(exist_ok=True)
FPS, W, H = 30, 1080, 1920
SW, SH, SFPS = 720, 1280, 24

# ---- timing (seconds, output timeline) ----
SHUDDER_SRC = 2.75             # where c1's shudder starts
VO_H = 0.15                    # hook line starts ("slows" at +3.36 in riya_h_1)
SLOW_END = VO_H + 3.36 - 0.18  # the shudder begins just before "slows"
VO_P = 4.50                    # pain line starts
PICK = {"h": 1, "p": 1}        # chosen takes (riya)
VO_AT = {"h": VO_H, "p": VO_P}
# word starts inside riya_p_1: Staff 0.00, Delayed 1.41, Attendance 3.04, Payroll 4.32
PAIN_AT = [VO_P + 0.00, VO_P + 1.41, VO_P + 3.04, VO_P + 4.32]
END = 10.5

GOLD = "#EEB534"; WHITE = "#FFFFFF"
# (text, start, end, y, em, colour): CAST text items, made in tl.py
TEXTS = [("One empty shift.", VO_H + 0.12, VO_P - 0.15, 0.885, 0.088, WHITE),
         ("Shortages", PAIN_AT[0], PAIN_AT[1], 0.885, 0.088, GOLD),
         ("Delayed replacements", PAIN_AT[1], PAIN_AT[2], 0.885, 0.080, GOLD),
         ("Attendance issues", PAIN_AT[2], PAIN_AT[3], 0.885, 0.084, GOLD),
         ("Payroll chaos", PAIN_AT[3], END, 0.885, 0.088, GOLD)]


def src_time(t):
    if t < SLOW_END: return t * SHUDDER_SRC / SLOW_END
    return SHUDDER_SRC + (t - SLOW_END)


def ease(x): x = min(1.0, max(0.0, x)); return 1 - (1 - x) ** 3


def zoom(t):
    z = 1.0
    for a in PAIN_AT:                               # quick push of 3.5 % on each word, then it stays (steps inward)
        z += 0.035 * ease((t - a) / 0.35)
    return z


class Src:
    """Reads c1 frames in order (the output only moves forward in source time)."""
    def __init__(self):
        self.p = subprocess.Popen([FF, "-v", "error", "-i", str(OUT / "c1.mp4"), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                                  stdout=subprocess.PIPE)
        self.frames = {}; self.next = 0; self.last = None
    def get(self, i):
        while self.next <= i:
            b = self.p.stdout.read(SW * SH * 3)
            if len(b) < SW * SH * 3: break
            self.frames[self.next] = np.frombuffer(b, np.uint8).reshape(SH, SW, 3); self.last = self.next; self.next += 1
            for k in [k for k in self.frames if k < self.next - 3]: del self.frames[k]
        return self.frames.get(min(i, self.last))


SHADE = None
def shade_mask():
    y = np.linspace(0, 1, H)[:, None]
    top = np.clip(1 - y / 0.20, 0, 1) ** 1.1 * 0.90            # logo area
    bot = np.clip((y - 0.68) / 0.15, 0, 1) ** 1.2 * 0.93          # words area: solid navy from y 0.83 down (gold words on gold gears vanish otherwise)
    return np.maximum(top, bot)[..., None].astype(np.float32)
NAVY = np.array([0, 10, 30], np.float32)


def frame(src, t):
    global SHADE
    if SHADE is None: SHADE = shade_mask()
    st = src_time(t) * SFPS; i = int(st); f = st - i
    a = src.get(i).astype(np.float32); b = src.get(i + 1)
    img = a if b is None or f < 0.02 else a * (1 - f) + b.astype(np.float32) * f
    z = zoom(t); cw, ch = SW / z, SH / z
    cx, cy = SW / 2, min(SH - ch / 2, max(ch / 2, SH * 0.53))                    # zoom anchored a little low, so the push-in keeps the pin above the words
    box = (cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2)
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).resize((W, H), Image.LANCZOS, box=box)
    out = np.asarray(im, np.float32)
    out = out * (1 - SHADE) + NAVY * SHADE
    return np.clip(out, 0, 255).astype(np.uint8)


def render(end, name):
    n = int(round(end * FPS)); src = Src()
    enc = subprocess.Popen([FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                            "-c:v", "libx264", "-crf", "14", "-preset", "slow", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
                            str(OUT / f"{name}.mp4")], stdin=subprocess.PIPE)
    for k in range(n):
        enc.stdin.write(frame(src, k / FPS).tobytes())
    enc.stdin.close(); enc.wait(); print("wrote", OUT / f"{name}.mp4", n, "frames")


def still(ts):
    for t in ts:
        src = Src(); Image.fromarray(frame(src, float(t))).save(QC / f"still_{t}.jpg", quality=90); src.p.kill()


if __name__ == "__main__":
    if sys.argv[1] == "still": still(sys.argv[2:])
    elif sys.argv[1] == "render": render(float(sys.argv[2]), sys.argv[3])
