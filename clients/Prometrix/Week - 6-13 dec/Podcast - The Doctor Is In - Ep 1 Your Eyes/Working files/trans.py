"""Topic change: the logo's heartbeat line runs across and the next shot opens behind it. 20 frames at 24 fps (25 at 30).
  python trans.py <from clip> <its first frame> <to clip> <out> [first frame of the to clip, 0]      (the next shot then starts 20 frames later)
  Clip names are files in out/, without .mp4."""
import subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
a, fa, b, o = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]; fb = int(sys.argv[5]) if len(sys.argv) > 5 else 0; W, H, N = 1920, 1080, 20
def grab(k, f, n): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"out/{k}.mp4", "-vf", f"select=between(n\\,{f}\\,{f+n-1})", "-fps_mode", "passthrough", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout, np.uint8).reshape(-1, H, W, 3).astype(np.float32)
A, B = grab(a, fa, 3), grab(b, fb, N); X = np.arange(W)[None, :]
def ecg(x):                                            # the beat from the logo, twice across the frame
    u = (x / W * 2) % 1; y = 0
    for c, w, h in ((.30, .020, -.12), (.40, .012, .16), (.45, .014, -1.0), (.50, .014, .62), (.56, .016, -.10), (.68, .030, -.16)): y += h * np.exp(-((u - c) / w) ** 2)
    return H * .70 + y * 190
pts = [(x, ecg(x)) for x in range(-40, W + 41, 3)]
w = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "24", "-i", "-", "-c:v", "libx264", "-crf", "14", "-pix_fmt", "yuv420p", f"out/{o}.mp4"], stdin=subprocess.PIPE)
for k in range(N):
    u = min(1, k / 15); e = u * u * (3 - 2 * u); hx = -160 + e * (W + 420); m = np.clip((hx - X) / 130, 0, 1)[..., None]      # 1 = the new shot
    dim = 1 - .45 * min(1, k / 5); f = A[min(2, k // 5)] * dim * (1 - m) + B[k] * m
    L = Image.new("RGB", (W, H)); d = ImageDraw.Draw(L); q = [p for p in pts if hx - 1250 < p[0] < hx]
    out = max(0, 1 - max(0, k - 10) / 5)                # gone before he speaks
    for i in range(1, len(q)):
        v = out * max(0, 1 - (hx - q[i][0]) / 1250) ** 1.3; c = tuple(int(z * v) for z in (77, 220, 240)); d.line([q[i - 1], q[i]], fill=c, width=9)
    if q: x, y = q[-1]; d.ellipse([x - 11, y - 11, x + 11, y + 11], fill=tuple(int(z * out) for z in (235, 255, 255)))
    g = np.asarray(L, np.float32); gl = np.asarray(L.resize((W // 4, H // 4)).filter(ImageFilter.GaussianBlur(6)).resize((W, H), Image.BICUBIC), np.float32)
    f = 255 - (255 - f) * (1 - np.clip(g + 1.5 * gl, 0, 255) / 255); w.stdin.write(np.clip(f, 0, 255).astype(np.uint8).tobytes())
w.stdin.close(); w.wait(); print(o, N, "frames")
