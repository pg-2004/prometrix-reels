"""Rough expressiveness stats per take: pitch median/range (semitones, autocorr F0 on voiced frames) and loudness spread."""
import subprocess, sys
import numpy as np
FF = "d:/My Agent/CAST/backend/venv/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v7.1.exe"
for f in sys.argv[1:]:
    x = np.frombuffer(subprocess.run([FF, "-v", "error", "-i", f, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
    fr, hop = 640, 160; f0 = []; rms = []
    for i in range(0, len(x) - fr, hop):
        w = x[i:i + fr]; r = np.sqrt((w * w).mean()); rms.append(r)
        if r < .02: continue
        w = w - w.mean(); ac = np.correlate(w, w, "full")[fr - 1:]; lo, hi = 16000 // 300, 16000 // 60
        k = lo + np.argmax(ac[lo:hi]);
        if ac[k] / ac[0] > .45: f0.append(16000 / k)
    f0 = np.array(f0); st = 12 * np.log2(f0 / np.median(f0)); rms = np.array(rms); db = 20 * np.log10(rms[rms > .02])
    print(f"{f.split('/')[-1]:28s} F0 med {np.median(f0):5.0f} Hz | pitch range p10-p90 {np.percentile(st,90)-np.percentile(st,10):4.1f} st | sd {st.std():4.2f} st | loud sd {db.std():4.1f} dB | dur {len(x)/16000:5.1f}s")
