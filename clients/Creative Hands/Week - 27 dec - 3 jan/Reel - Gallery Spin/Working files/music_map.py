"""Map a music file: tempo, beat grid, loudness per 2 s.   python music_map.py out/music_1.mp3 [start end]"""
import sys, subprocess, numpy as np
FF = "D:/My Agent/CAST/backend/venv/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v7.1.exe"
SR = 22050
def load(p):
    raw = subprocess.run([FF, "-v", "error", "-i", p, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.float32)
def flux(x, hop=512, n=2048):
    win = np.hanning(n); fr = np.lib.stride_tricks.sliding_window_view(x, n)[::hop] * win
    S = np.log1p(np.abs(np.fft.rfft(fr, axis=1)) * 10)
    f = np.maximum(np.diff(S, axis=0), 0).sum(axis=1); f = np.concatenate([[0], f])
    return f / (f.max() + 1e-9), hop / SR
def tempo(f, dt, lo=70, hi=180):
    f = f - f.mean(); ac = np.correlate(f, f, "full")[len(f) - 1:]
    lags = np.arange(len(ac)) * dt; ok = (lags > 60 / hi) & (lags < 60 / lo)
    L = np.argmax(ac * ok); return 60 / lags[L]
def phase(f, dt, bpm):
    per = 60 / bpm; best = (0, -1)
    for ph in np.arange(0, per, 0.005):
        idx = (np.arange(ph, len(f) * dt, per) / dt).astype(int); idx = idx[idx < len(f)]
        sc = f[idx].sum()
        if sc > best[1]: best = (ph, sc)
    return best[0]
if __name__ == "__main__":
    x = load(sys.argv[1]); print("dur %.2f" % (len(x) / SR))
    f, dt = flux(x); bpm = tempo(f, dt); ph = phase(f, dt, bpm); print("bpm %.1f  first beat %.3f  beat %.3f s" % (bpm, ph, 60 / bpm))
    for t0 in np.arange(0, len(x) / SR, 2):
        seg = x[int(t0 * SR):int((t0 + 2) * SR)]; db = 20 * np.log10(np.sqrt((seg ** 2).mean()) + 1e-9)
        fl = f[int(t0 / dt):int((t0 + 2) / dt)].mean()
        print("%5.1f %6.1f dB  flux %.3f %s" % (t0, db, fl, "#" * int(max(0, db + 40))))
