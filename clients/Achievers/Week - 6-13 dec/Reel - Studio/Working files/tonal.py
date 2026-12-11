import subprocess, sys, numpy as np
FF = "d:/My Agent/CAST/backend/venv/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v7.1.exe"; SR = 24000
def load(f):
    return np.frombuffer(subprocess.run([FF, "-v", "error", "-i", f, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
for f in sys.argv[1:]:
    x = load(f); n = 2048; hop = 1200; win = np.hanning(n)
    fr = np.lib.stride_tricks.sliding_window_view(x, n)[::hop] * win
    S = np.abs(np.fft.rfft(fr, axis=1)); fq = np.fft.rfftfreq(n, 1 / SR); band = (fq > 1000) & (fq < 9000)
    B = S[:, band]; rms = 20 * np.log10(np.sqrt((fr ** 2).mean(1)) + 1e-9)
    peak = 20 * np.log10(B.max(1) / (np.median(B, 1) + 1e-9)); pf = fq[band][B.argmax(1)]
    loud = rms > rms.max() - 12
    # bursts: contiguous loud frames
    segs = []; i = 0
    while i < len(loud):
        if loud[i]:
            j = i
            while j < len(loud) and loud[j]: j += 1
            if j - i >= 8: segs.append((i, j))
            i = j
        else: i += 1
    print(f, f"{len(x)/SR:.1f}s")
    for a, b in segs[:8]:
        print(f"   {a*hop/SR:5.2f}-{b*hop/SR:5.2f}s  rms {rms[a:b].mean():6.1f}  tonal(peak/median dB) {np.median(peak[a:b]):5.1f}  peakHz {np.median(pf[a:b]):6.0f}  pitch-sd {np.std(pf[a:b]):5.0f}")
