"""Are the pictures on their cuts in an export?  python piclag.py <export>   (each shot's movement against its own clip, in 30 fps frames)"""
import subprocess, sys
import numpy as np, tl
def grab(f, fps=None):
    v = (f"fps={fps}," if fps else "") + "scale=160:90,format=gray"; b = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-vf", v, "-f", "rawvideo", "-"], capture_output=True, stdin=subprocess.DEVNULL).stdout
    return np.frombuffer(b, np.uint8).reshape(-1, 90, 160).astype(np.float32)[:, 8:68]
E = grab(sys.argv[1]); at = 0; cache = {}
for p, v, c, f0, n, sp, su in tl.SHOTS:
    G = cache.setdefault(p, grab(f"out/{p}.mp4")); best = []
    for lag in range(-4, 5):
        idx = [k for k in range(6, n - 6) if 0 <= at + k + lag < len(E)]
        best.append((float(np.mean([np.abs(E[at + k + lag] - G[min(len(G) - 1, f0 + int(k * 24 / 30 + 1e-6))]).mean() for k in idx])), lag))
    print(f"{p:14s} starts at frame {at:5d}  picture shift {min(best)[1]} frames"); at += n
print("export frames", len(E), "planned", at)
