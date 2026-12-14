"""Finishing pass on an Omni clip before it goes to the editor: 1080p, and the sign and mugs (which never move) get their sharp detail back from the set image.
  python clean.py <clip key> <A|B|C> [reference clip]   -> out/<key>_hd.mp4 (same 24 fps frames, so trims don't change)
With a reference clip (same camera) the colours are matched to it: each shot starts from the last frame of the one before, and Omni makes every one a little darker."""
import subprocess, sys
import numpy as np
from PIL import Image, ImageFilter
key, cam = sys.argv[1:3]; W, H = 1920, 1080
STILL = Image.open({"A": "frames_src/camA_wide.png", "B": "frames_src/camB_doctor.png", "C": "frames_src/camC_piyush.png"}[cam]).convert("RGB").resize((W, H), Image.LANCZOS)
BOX = {"A": [(500, 46, 815, 392), (527, 581, 606, 655), (734, 581, 812, 655)], "B": [(755, 30, 1250, 310), (790, 580, 918, 700), (1105, 580, 1232, 700)], "C": [(70, 15, 580, 305), (112, 582, 236, 705), (430, 582, 558, 705)]}[cam]
m = Image.new("L", (W, H)); [m.paste(255, tuple(int(v * 1.5) for v in b)) for b in BOX]; m = np.asarray(m.filter(ImageFilter.GaussianBlur(6)), np.float32)[..., None] / 255
R = 16; low = lambda im: np.asarray(im.filter(ImageFilter.GaussianBlur(R)), np.float32)
hf = np.asarray(STILL, np.float32) - low(STILL)                           # the fine detail only: brightness and colour stay the clip's own
# colour match: a curve per channel, learnt on the parts of the room that never move
FIXED = {"A": [(0, 0, 250, 200), (455, 0, 820, 390), (1110, 0, 1280, 200)], "B": [(0, 0, 60, 500), (830, 0, 1280, 560)], "C": [(0, 0, 600, 560), (1130, 0, 1280, 300)]}[cam]
def still_parts(src, ts):
    fs = []
    for t in ts:
        b = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", src, "-frames:v", "1", "-vf", "scale=1280:720,gblur=sigma=2", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, stdin=subprocess.DEVNULL).stdout
        if len(b) == 1280 * 720 * 3: fs.append(np.frombuffer(b, np.uint8).reshape(720, 1280, 3).astype(np.float32))
    f = np.median(fs, 0); return np.concatenate([f[y0:y1, x0:x1].reshape(-1, 3) for x0, y0, x1, y1 in FIXED])
LUT = None
if len(sys.argv) > 3:
    ts = (0.2, 1.2, 2.2, 3.2, 4.2); p, q = still_parts(f"out/{key}.mp4", ts), still_parts(sys.argv[3], ts); LUT = []
    for c in range(3):
        o = np.argsort(p[:, c]); P, Q = np.sort(p[:, c]), np.sort(q[:, c]); e = np.unique(np.round(np.linspace(0, 1, 33) ** 1.0 * (len(P) - 1)).astype(int)); x, y = P[e], Q[e]
        x, i = np.unique(np.round(x), return_index=True); y = np.maximum.accumulate(y[i]); x = np.r_[0, x[(x > 2) & (x < 250)], 255]; y = np.interp(x, np.r_[0, np.sort(P)[::500], 255], np.r_[max(0, Q[0] - P[0]), np.sort(Q)[::500], 255])
        l = np.interp(np.arange(256), x, y); k = np.exp(-0.5 * (np.arange(-18, 19) / 6.0) ** 2); l = np.convolve(np.pad(l - np.arange(256), 18, "edge"), k / k.sum(), "valid") + np.arange(256); LUT.append(np.maximum.accumulate(np.clip(l, 0, 255)))
    print(key, "curve at 16/64/128/200:", [[round(float(l[v])) for v in (16, 64, 128, 200)] for l in LUT])
def grade(a): return a if LUT is None else np.stack([np.interp(a[..., c], np.arange(256), LUT[c]) for c in range(3)], -1).astype(np.float32)
raw = subprocess.Popen(["ffmpeg", "-v", "error", "-i", f"out/{key}.mp4", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE, stdin=subprocess.DEVNULL)
out = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "24", "-i", "-", "-c:v", "libx264", "-crf", "14", "-preset", "medium", "-pix_fmt", "yuv420p", f"out/{key}_hd.mp4"], stdin=subprocess.PIPE); n = 0; worst = 0
while True:
    b = raw.stdout.read(1280 * 720 * 3)
    if len(b) < 1280 * 720 * 3: break
    im = Image.frombytes("RGB", (1280, 720), b).resize((W, H), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6, 45, 2)); a = grade(np.asarray(im, np.float32)); im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); l = low(im)
    # where something passes in front (a hand), keep the clip
    same = np.clip(1 - (np.abs(l - (np.asarray(STILL, np.float32) - hf)).mean(2, keepdims=True) - 14) / 14, 0, 1); k = m * same
    out.stdin.write(np.clip(a * (1 - k) + (l + hf) * k, 0, 255).astype(np.uint8).tobytes()); n += 1; worst = max(worst, float((m * (1 - same)).max()))
out.stdin.close(); out.wait(); print(key, "frames", n, "most covered", round(worst, 2))
