"""Picture for the "aur kya?" reel: Omni clip cA (24 fps, 720x1280) -> 1080x1920 30 fps, with the handwritten list
composited onto the sheet under the hand. Frames are piped to ffmpeg; the clip's own pen taps are kept (+14 dB).
  python pic.py sample <seconds> out/pic_sample.mp4
"""
import subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage
import ink

HERE = Path(__file__).parent; FR = HERE / "out" / "cA_frames"; FPS = 30; W, H = 1080, 1920
FFMPEG = "ffmpeg"
CA = sorted(FR.glob("*.png")); CA_FPS = 24
_cache = {}


def src(i):
    i = max(0, min(len(CA) - 1, i))
    if i not in _cache: _cache[i] = np.asarray(Image.open(CA[i]).convert("RGB"), np.float32)
    return _cache[i]


PLATE = src(len(CA) - 1)                      # the clip's own empty-desk frame = clean plate (same look as the clip)
P_SAT = PLATE.max(2) - PLATE.min(2)


def occlusion(f):
    """hand + pen + sleeve: strongly saturated or much darker than the plate (core), grown through any clear difference
    connected to it. Soft shadows on the paper stay ink-visible because they only darken a little."""
    sat = f.max(2) - f.min(2); d = np.abs(f - PLATE).max(2)
    core = ((sat - P_SAT) > 24) | ((PLATE.mean(2) - f.mean(2)) > 75)
    core = ndimage.binary_opening(core, iterations=1)
    m = ndimage.binary_propagation(core, mask=d > 30)
    m = ndimage.binary_dilation(m, iterations=3)
    im = Image.fromarray((m * 255).astype(np.uint8)).resize((W, H), Image.BILINEAR)
    return ndimage.gaussian_filter(np.asarray(im, np.float32) / 255, 2.0)


def up(f): return np.asarray(Image.fromarray(f.clip(0, 255).astype(np.uint8)).resize((W, H), Image.LANCZOS), np.float32)


HOOK_A = ink.layer(ink.hook_items())


def frame_sample(t):
    i = int(t * CA_FPS)
    f = src(i)
    occ = occlusion(f) if i < len(CA) - 1 else None
    return ink.comp(up(f), HOOK_A, occ)


def render(fn, secs, out, audio_from=None):
    n = int(round(secs * FPS))
    cmd = [FFMPEG, "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"]
    if audio_from:
        cmd += ["-i", str(audio_from), "-filter_complex", f"[1:a]volume=14dB,apad,atrim=0:{secs:.3f}[a]", "-map", "0:v", "-map", "[a]"]
    else:
        cmd += ["-f", "lavfi", "-i", f"anullsrc=r=48000:cl=stereo", "-map", "0:v", "-map", "1:a", "-t", f"{secs:.3f}"]
    cmd += ["-c:v", "libx264", "-crf", "14", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
            "-ar", "48000", "-shortest", str(out)]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for k in range(n):
        p.stdin.write(fn(k / FPS).clip(0, 255).astype(np.uint8).tobytes())
        if k % 30 == 0: print(f"{k}/{n}", end=" ", flush=True)
    p.stdin.close(); p.wait(); print("\n", out, n, "frames")


if __name__ == "__main__":
    if sys.argv[1] == "sample":
        render(frame_sample, float(sys.argv[2]), HERE / sys.argv[3], audio_from=HERE / "out" / "cA.mp4")
    elif sys.argv[1] == "still":                     # python pic.py still <t> -> out/still_<t>.jpg  (check one frame)
        t = float(sys.argv[2]); Image.fromarray(frame_sample(t).clip(0, 255).astype(np.uint8)).save(HERE / "out" / f"still_{t}.jpg", quality=92)
