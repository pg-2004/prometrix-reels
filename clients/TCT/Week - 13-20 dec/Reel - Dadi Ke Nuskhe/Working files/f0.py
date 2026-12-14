"""Median pitch (Hz) of the voiced parts of each audio file: a quick check that one character keeps one voice.
  python f0.py <file> ..."""
import subprocess, sys
import numpy as np
from cast_paths import FFMPEG

def f0(path):
    raw = subprocess.run([FFMPEG, "-v", "error", "-i", path, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout
    x = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    fr, hop, out = 640, 320, []
    thr = 0.25 * np.sqrt(np.mean(x ** 2)) * 2
    for i in range(0, len(x) - fr, hop):
        w = x[i:i + fr] * np.hanning(fr)
        if np.sqrt(np.mean(w ** 2)) < thr: continue
        ac = np.correlate(w, w, "full")[fr - 1:]
        lo, hi = 16000 // 450, 16000 // 80
        k = lo + int(np.argmax(ac[lo:hi]))
        if ac[k] > 0.4 * ac[0]: out.append(16000 / k)
    return np.median(out) if out else 0, len(out)

for p in sys.argv[1:]:
    m, n = f0(p); print(f"{m:6.0f} Hz  ({n} frames)  {p}")
