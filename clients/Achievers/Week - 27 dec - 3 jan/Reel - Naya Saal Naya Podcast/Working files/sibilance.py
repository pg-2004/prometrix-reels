"""Lisp check: finds the 's' sounds in a take (frames where the 4-11 kHz hiss band dominates) and reports how strong and sharp they are.
A lisped 's' (more like 'th') has a weak hiss band and a low spectral centroid.  python sibilance.py <file>... [--from 0.5 --to 4.2]"""
import subprocess, sys
import numpy as np
from cast_paths import FFMPEG
SR = 44100
a = sys.argv[1:]; t0, t1 = 0.0, 99.0
if "--from" in a: k = a.index("--from"); t0 = float(a[k + 1]); a = a[:k] + a[k + 2:]
if "--to" in a: k = a.index("--to"); t1 = float(a[k + 1]); a = a[:k] + a[k + 2:]
print(f"{'take':26} s-frames  peak_hiss_ratio  hiss_dB(rel)  centroid_kHz   s-times")
for f in a:
    x = np.frombuffer(subprocess.run([FFMPEG, "-v", "error", "-i", f, "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True).stdout, np.int16) / 32768.0
    win, hop = 1024, 441; fr = np.fft.rfftfreq(win, 1 / SR); w = np.hanning(win)
    hb = (fr >= 4000) & (fr <= 11000); lb = (fr >= 100) & (fr < 4000)
    rows = []
    for i in range(int(t0 * SR), min(len(x) - win, int(t1 * SR)), hop):
        p = np.abs(np.fft.rfft(x[i:i + win] * w)) ** 2; tot = p[1:].sum() + 1e-12
        if 10 * np.log10(tot) < -25: continue
        r = p[hb].sum() / (p[lb].sum() + p[hb].sum() + 1e-12)
        rows.append((i / SR, r, 10 * np.log10(p[hb].sum() + 1e-12), (fr[1:] * p[1:]).sum() / tot / 1000))
    s = [r for r in rows if r[1] > 0.5]
    times = []
    for r in s:
        if not times or r[0] - times[-1][-1] > 0.05: times.append([r[0], r[0]])
        else: times[-1][-1] = r[0]
    if s:
        print(f"{f.split('/')[-1]:26} {len(s):8d} {max(r[1] for r in s):16.2f} {np.mean([r[2] for r in s]):13.1f} {np.mean([r[3] for r in s]):13.2f}   " + " ".join(f"{a:.2f}-{b:.2f}" for a, b in times))
    else:
        print(f"{f.split('/')[-1]:26} {0:8d}   (no clear 's' frames; best hiss ratio {max(r[1] for r in rows):.2f})")
