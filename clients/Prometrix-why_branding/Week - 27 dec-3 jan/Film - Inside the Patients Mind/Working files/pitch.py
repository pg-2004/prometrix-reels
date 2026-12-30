"""Pitch and dynamics of voice takes: median F0, F0 spread (semitones, 10-90 %), loudness spread, pause share.
  python pitch.py files..."""
import subprocess, sys, os
import numpy as np
FF = os.path.join(os.environ["TEMP"], "ffbin", "ffmpeg.exe")
def load(f):
    raw = subprocess.run([FF, "-v", "error", "-i", f, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32)
for f in sys.argv[1:]:
    x = load(f); sr = 16000; hop = 160; win = 640; f0 = []; en = []
    for i in range(0, len(x) - win, hop):
        fr = x[i:i + win] * np.hanning(win); e = np.sqrt(np.mean(fr ** 2)); en.append(e)
        if e < 0.01: continue
        ac = np.correlate(fr, fr, "full")[win - 1:]; lo, hi = sr // 300, sr // 60
        k = lo + np.argmax(ac[lo:hi]);
        if ac[k] > 0.45 * ac[0]: f0.append(sr / k)
    f0 = np.array(f0); en = np.array(en); st = 12 * np.log2(f0 / np.median(f0))
    db = 20 * np.log10(en[en > 0.01]); pause = np.mean(en < 0.01)
    print(f"{os.path.basename(f):18} F0 {np.median(f0):5.0f} Hz  range {np.percentile(st, 90) - np.percentile(st, 10):4.1f} st  dyn {np.percentile(db, 90) - np.percentile(db, 10):4.1f} dB  pauses {pause * 100:3.0f}%  len {len(x) / sr:5.1f}s")
