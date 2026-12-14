"""The opening of The Doctor Is In: the studio lights come on and the wall sign draws itself, over the real moving wide clip.
  python opening.py still 0.5 1.0 1.6 2.4   -> qc/open_still.png
  python opening.py video                   -> out/w1_open_lit.mp4 (picture) and out/lvl/open_music.wav (a soft sting made here)"""
import subprocess, sys, wave
import numpy as np
from PIL import Image, ImageFilter
W, H, FPS = 1280, 720, 24
def frames():
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", "out/w1_open.mp4", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE, stdin=subprocess.DEVNULL)
    while True:
        b = p.stdout.read(W * H * 3)
        if len(b) < W * H * 3: break
        yield np.frombuffer(b, np.uint8).reshape(H, W, 3).astype(np.float32)
def blur(m, r): return np.asarray(Image.fromarray((np.clip(m, 0, 1) * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(r)), np.float32) / 255
ss = lambda t, a, b: float(np.clip((t - a) / (b - a), 0, 1) ** 2 * (3 - 2 * np.clip((t - a) / (b - a), 0, 1)))
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
class Set:
    def __init__(s, f):
        # warm practical lights: the shelf strips, the panel edges and the lamp
        warm = np.clip((f[..., 0] - f[..., 2] - 60) / 60, 0, 1) * np.clip((f[..., 0] - 150) / 60, 0, 1)
        warm[:, 480:840] = 0; warm[150:400, 235:370] = 0; warm[200:480, 945:1160] = 0; warm[440:] = 0
        lamp = ((xx > 18) & (xx < 178) & (yy > 180) & (yy < 440)).astype(np.float32)
        s.lamp = blur(lamp * np.clip((f.mean(2) - 90) / 60, 0, 1), 5); s.strip = blur(warm * (1 - lamp), 4)
        s.halo = blur(s.strip, 45) * 1.5; s.lhalo = blur(s.lamp, 60) * 0.9
        # the sign: whatever is brighter than the curtain inside its area
        a = np.zeros((H, W), bool); a[45:396, 498:828] = True; a[345:, 498:560] &= yy[345:, 498:560] < 372; a[340:396, 740:828] &= (yy[340:396, 740:828] < 376) & (xx[340:396, 740:828] < 806) & (yy[340:396, 740:828] < 400 - (xx[340:396, 740:828] - 740) * 0.15)
        base = np.median(np.concatenate([f[10:44, 498:828], f[400:440, 600:700].mean(1, keepdims=True).repeat(330, 1)], 0), axis=0)
        d = (f[:, 498:828] - base[None]).max(2); m = np.zeros((H, W), np.float32); m[:, 498:828] = np.clip((d - 14) / 30, 0, 1); s.sign = np.asarray(Image.fromarray((m * a * 255).astype("uint8")).filter(ImageFilter.MaxFilter(3)), np.float32) / 255
        s.bg = np.zeros_like(f); s.bg[:, 498:828] = base[None]
    def light(s, f, t):
        strip, lamp, key = ss(t, 0.35, 0.6), ss(t, 0.75, 1.05), ss(t, 1.1, 2.3)
        g = 0.07 + 0.93 * key; g = np.maximum(g, 0) * np.ones((H, W), np.float32)
        g = np.maximum(g, strip * np.clip(s.strip + s.halo * 0.5, 0, 1)); g = np.maximum(g, lamp * np.clip(s.lamp + s.lhalo * 0.5, 0, 1))
        # sign: the top line fades in, then the stethoscope, the title and the heartbeat draw from left to right
        edge = 500 + 330 * ss(t, 0.95, 2.25); rv = np.where(yy < 200, ss(t, 0.7, 1.2), np.clip((edge - xx) / 18, 0, 1))
        glow = 1 + 0.35 * np.exp(-((xx - edge) / 26) ** 2) * (yy >= 200) * (t < 2.3)
        sg = s.sign * rv; bgmix = s.sign * (1 - rv)
        o = f * (1 - bgmix[..., None]) + s.bg * bgmix[..., None]
        k = np.maximum(g, sg) * np.where(sg > 0.2, glow, 1)
        o = o * k[..., None]
        if t < 2.6: o += blur(sg, 14)[..., None] * np.array([18, 60, 70], np.float32) * (1 - ss(t, 1.9, 2.6))
        return np.clip(o, 0, 255).astype(np.uint8)
def music():
    SR = 44100; n = SR * 10; o = np.zeros(n); t = np.arange(n) / SR; rng = np.random.default_rng(5)
    def note(at, f, d, v):
        i = int(at * SR); u = t[:n - i]; e = (1 - np.exp(-u / 0.012)) * np.exp(-u / d); o[i:] += v * e * (np.sin(2 * np.pi * f * u) + 0.28 * np.sin(4 * np.pi * f * u) * np.exp(-u / (d * 0.4)) + 0.08 * np.sin(6.01 * np.pi * f * u) * np.exp(-u / (d * 0.2)))
    for at, v in ((0.37, 0.16), (0.8, 0.1)):                         # a studio switch, then the lamp
        i = int(at * SR); u = t[:2600]; o[i:i + 2600] += v * (rng.normal(0, 1, 2600) * np.exp(-u / 0.004) * 0.6 + np.sin(2 * np.pi * 210 * u) * np.exp(-u / 0.014))
    for at, f, v in ((0.95, 220.0, 0.10), (1.25, 329.63, 0.09), (1.55, 440.0, 0.08), (1.85, 554.37, 0.075), (2.2, 659.26, 0.07)): note(at, f, 0.9, v)
    pad = sum(np.sin(2 * np.pi * f * t + p) for f, p in ((110, 0), (164.81, 1), (220.4, 2), (277.18, 3))) * 0.018
    o += pad * np.clip((t - 0.6) / 1.2, 0, 1) * np.clip((4.2 - t) / 1.8, 0, 1) ** 1.5
    o *= np.clip((5.0 - t) / 1.2, 0, 1); o *= 10 ** (-9 / 20) / abs(o).max()
    with wave.open("out/lvl/open_music.wav", "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((o * 32767).astype("<i2").tobytes())
if __name__ == "__main__":
    if sys.argv[1] == "still":
        ts = [float(x) for x in sys.argv[2:]]; S = None; got = []
        for i, f in enumerate(frames()):
            S = S or Set(f)
            if any(round(x * FPS) == i for x in ts): got.append(Image.fromarray(S.light(f, i / FPS)).resize((960, 540)))
        s = Image.new("RGB", (1920, 540 * ((len(got) + 1) // 2))); [s.paste(g, (960 * (k % 2), 540 * (k // 2))) for k, g in enumerate(got)]; s.save("qc/open_still.png")
    else:
        music(); e = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "12", "-preset", "medium", "-pix_fmt", "yuv420p", "out/w1_open_lit.mp4"], stdin=subprocess.PIPE); S = None
        for i, f in enumerate(frames()):
            S = S or Set(f); t = i / FPS; e.stdin.write((S.light(f, t) if t < 2.7 else f.astype(np.uint8)).tobytes())
        e.stdin.close(); e.wait(); print("frames", i + 1)
