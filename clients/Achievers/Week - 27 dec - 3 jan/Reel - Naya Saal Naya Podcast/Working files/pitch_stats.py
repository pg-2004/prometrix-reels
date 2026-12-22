"""Rough liveliness numbers for voice takes: median pitch, pitch spread (semitones), loudness swing. python pitch_stats.py <mp3>..."""
import subprocess, sys
import numpy as np
from cast_paths import FFMPEG
SR = 16000
def stats(f):
    a = np.frombuffer(subprocess.run([FFMPEG, "-v", "error", "-i", f, "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True).stdout, np.int16) / 32768.0
    hop, win = 160, 640; f0s, dbs = [], []
    lo, hi = SR // 450, SR // 110
    for i in range(0, len(a) - win, hop):
        x = a[i:i + win] - a[i:i + win].mean(); e = np.sqrt(np.mean(x ** 2)); db = 20 * np.log10(e + 1e-9)
        if db < -38: continue
        ac = np.correlate(x, x, "full")[win - 1:]; ac /= ac[0] + 1e-12
        k = lo + np.argmax(ac[lo:hi])
        if ac[k] > 0.45: f0s.append(SR / k); dbs.append(db)
    f0 = np.array(f0s); st = 12 * np.log2(f0 / np.median(f0))
    return np.median(f0), np.std(st), np.percentile(st, 95) - np.percentile(st, 5), np.std(dbs)
print(f"{'take':22} median_Hz  pitch_sd_st  pitch_range_st  loud_sd_dB")
for f in sys.argv[1:]:
    m, sd, rg, ld = stats(f); print(f"{f.split('/')[-1]:22} {m:8.0f} {sd:11.2f} {rg:14.2f} {ld:10.2f}")
