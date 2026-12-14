"""Hidden jumps inside a take: the biggest frame-to-frame changes.  python jumps.py <clip key ...>   (a real cut stands far above its neighbours)"""
import subprocess, sys
import numpy as np
for k in sys.argv[1:]:
    b = subprocess.run(["ffmpeg", "-v", "error", "-i", f"out/{k}.mp4", "-vf", "scale=320:180", "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True, stdin=subprocess.DEVNULL).stdout
    a = np.frombuffer(b, np.uint8).reshape(-1, 180, 320).astype(float); d = np.abs(np.diff(a, axis=0)).mean((1, 2)); r = d / (np.median(np.lib.stride_tricks.sliding_window_view(np.pad(d, 5, "edge"), 11), axis=1) + 0.15)
    o = np.argsort(-r)[:4]; print(k, "frames", len(a), "median", round(float(np.median(d)), 2), [(f"{(i + 1) / 24:.2f}s", round(float(d[i]), 2), f"x{r[i]:.1f}") for i in o])
