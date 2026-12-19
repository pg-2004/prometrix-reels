"""Picture of the Axiona Consultancy "Workforce Partner" opening sample: THE PRESENTER (the client's own photo, animated by Omni, clip p1).
30 fps, 1080x1920, frame by frame:
  0 - CUT        tight framing (1.22x, head and shoulders) for the hook
  CUT - END      wide framing (1.0) so her finger-count of the four pain points shows; the last frame holds with a slow push to END
Royal grade (warm highlights, navy-lifted shadows, navy vignette), navy shade top (logo) and bottom (words).
Texts, logo, voice and bed are added in CAST (tl.py). The clockwork version of this opening is kept in pic_clock.py.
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
CLIP = "p1"; CLIP_END = 10.0                  # last usable source time

# ---- timing: speech segments of out/vo/p1_riya_2.mp3 (same timing as the clip; STS keeps it) ----
# "One empty shift" 0.83-1.60 · "and your whole operation slows down" 1.92-3.73 · "Staff shortages" 4.86-5.93
# "Delayed replacements" 6.40-7.53 · "Attendance issues" 7.84-8.80 · "Payroll chaos" 9.09-10.0
VO = {"p1": "p1_riya_2"}                      # STAND-IN voice (Riya via speech-to-speech). Replace with her own clone before posting.
VO_AT = {"p1": 0.0}
PICK = {"p1": 2}
SLOW_END = 3.15                               # bed: clock ticks stop on "slows down"
PAIN_AT = [4.86, 6.40, 7.84, 9.09]
CUT = 4.78                                    # tight -> wide, just before "Staff"
END = 10.4

GOLD = "#EEB534"; WHITE = "#FFFFFF"
TEXTS = [("One empty shift.", 0.83, CUT, 0.885, 0.088, WHITE),
         ("Shortages", PAIN_AT[0], PAIN_AT[1], 0.885, 0.088, GOLD),
         ("Delayed replacements", PAIN_AT[1], PAIN_AT[2], 0.885, 0.080, GOLD),
         ("Attendance issues", PAIN_AT[2], PAIN_AT[3], 0.885, 0.084, GOLD),
         ("Payroll chaos", PAIN_AT[3], END, 0.885, 0.088, GOLD)]


def framing(t):
    """(zoom, anchor from top as a fraction of the source height). Tight shots keep her head ~12 % from the top."""
    if t < CUT: return 1.22 + 0.03 * t / CUT, 0.0
    hold = max(0.0, t - CLIP_END)
    return 1.0 + 0.04 * (t - CUT) / (END - CUT) + 0.02 * hold / max(0.01, END - CLIP_END), 0.0


class Src:
    def __init__(self):
        self.p = subprocess.Popen([FF, "-v", "error", "-i", str(OUT / f"{CLIP}.mp4"), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                                  stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        self.frames = {}; self.next = 0; self.last = None
    def get(self, i):
        while self.next <= i:
            b = self.p.stdout.read(SW * SH * 3)
            if len(b) < SW * SH * 3: break
            self.frames[self.next] = np.frombuffer(b, np.uint8).reshape(SH, SW, 3); self.last = self.next; self.next += 1
            for k in [k for k in self.frames if k < self.next - 3]: del self.frames[k]
        return self.frames.get(min(i, self.last))
    def close(self):
        self.p.stdout.close(); self.p.kill()


NAVY_D = np.array([0, 10, 30], np.float32); NAVY_L = np.array([4, 34, 86], np.float32)
_M = {}
def masks():
    if not _M:
        y = np.linspace(0, 1, H)[:, None]; x = np.linspace(0, 1, W)[None, :]
        top = np.clip(1 - y / 0.19, 0, 1) ** 1.2 * 0.80
        bot = np.clip((y - 0.70) / 0.14, 0, 1) ** 1.2 * 0.88
        _M["shade"] = np.maximum(top, bot)[..., None].astype(np.float32)
        v = np.clip(np.sqrt(((x - 0.5) / 0.62) ** 2 + ((y - 0.40) / 0.66) ** 2) - 0.50, 0, 1)
        _M["vig"] = (v * 0.85)[..., None].astype(np.float32)
    return _M


def grade(a):
    """Royal grade on 0..1 floats: slightly warm highlights, navy in the shadows."""
    lum = a.mean(2, keepdims=True)
    a = a * 0.92 + 0.08 * (lum * np.array([1.07, 0.99, 0.86], np.float32))
    sh = np.clip(1 - lum * 2.2, 0, 1)
    return a * (1 - 0.16 * sh) + (NAVY_L / 255) * 0.16 * sh


def frame(src, t):
    m = masks()
    st = min(t, CLIP_END) * SFPS; i = int(st); f = st - i
    a = src.get(i).astype(np.float32); b = src.get(i + 1)
    img = a if b is None or f < 0.02 else a * (1 - f) + b.astype(np.float32) * f
    z, top = framing(t); cw, ch = SW / z, SH / z
    x0 = (SW - cw) / 2; y0 = min(SH - ch, top * SH + (SH - ch) * 0.12)
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).resize((W, H), Image.LANCZOS, box=(x0, y0, x0 + cw, y0 + ch))
    out = grade(np.asarray(im, np.float32) / 255)
    out = out * (1 - m["vig"]) + (NAVY_D / 255) * m["vig"]
    out = out * (1 - m["shade"]) + (NAVY_D / 255) * m["shade"]
    return (np.clip(out, 0, 1) * 255).astype(np.uint8)


def render(end, name):
    n = int(round(end * FPS)); src = Src()
    enc = subprocess.Popen([FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                            "-c:v", "libx264", "-crf", "14", "-preset", "slow", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
                            str(OUT / f"{name}.mp4")], stdin=subprocess.PIPE)
    for k in range(n): enc.stdin.write(frame(src, k / FPS).tobytes())
    enc.stdin.close(); enc.wait(); src.close(); print("wrote", OUT / f"{name}.mp4", n, "frames")


def still(ts):
    for t in ts:
        src = Src(); Image.fromarray(frame(src, float(t))).save(QC / f"still_{t}.jpg", quality=90); src.close()


if __name__ == "__main__":
    if sys.argv[1] == "still": still(sys.argv[2:])
    elif sys.argv[1] == "render": render(float(sys.argv[2]), sys.argv[3])
