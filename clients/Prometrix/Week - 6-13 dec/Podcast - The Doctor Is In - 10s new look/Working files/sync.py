"""Does a converted voice still match the clip's own timing (and so the lips)?
  python sync.py <clip key> [take ...]   compares out/wav/<key>.wav with out/vo/<take>.mp3: overall lag, pause edges, loudness, pitch"""
import subprocess, sys
from pathlib import Path
import numpy as np
SR = 16000; H = 160   # 10 ms
def load(f): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True, stdin=subprocess.DEVNULL).stdout, np.float32)
def env(x): n = len(x) // H; return 20 * np.log10(np.sqrt((x[:n * H].reshape(n, H) ** 2).mean(1)) + 1e-6)
def runs(e):
    e = np.convolve(e, np.ones(5) / 5, "same"); on = e > e.max() - 28; out = []; s = None
    for i, v in enumerate(list(on) + [False]):
        if v and s is None: s = i
        elif not v and s is not None:
            if out and s - out[-1][1] < 12: out[-1][1] = i
            elif i - s > 6: out.append([s, i])
            s = None
    return [(a / 100, b / 100) for a, b in out]
def f0(x):
    v = []
    for i in range(0, len(x) - 800, 400):
        w = x[i:i + 800]; w = w - w.mean()
        if np.sqrt((w ** 2).mean()) < 0.02: continue
        c = np.correlate(w, w, "full")[799:]; k = 40 + c[40:230].argmax()
        if c[k] > 0.45 * c[0]: v.append(SR / k)
    return np.median(v) if v else 0
if __name__ == "__main__":
    key = sys.argv[1]; a = load(f"out/wav/{key}.wav"); ea = env(a); print(key, "source", runs(ea), f"F0 {f0(a):.0f} Hz")
    for t in sys.argv[2:] or sorted(p.stem for p in Path("out/vo").glob(f"{key}_*.mp3")):
        b = load(f"out/vo/{t}.mp3"); eb = env(b); n = min(len(ea), len(eb)); p = np.clip(ea[:n], ea.max() - 40, None); q = np.clip(eb[:n], eb.max() - 40, None); p = p - p.mean(); q = q - q.mean()
        L = range(-30, 31); c = [float((p[max(0, -l):n - max(0, l)] * q[max(0, l):n - max(0, -l)]).sum()) for l in L]; best = int(np.argmax(c))
        print(f"  {t}: lag {L[best] * 10} ms, match {c[best] / np.sqrt((p**2).sum() * (q**2).sum()):.2f}, length {len(b)/SR:.2f}s, F0 {f0(b):.0f} Hz, peak {20*np.log10(abs(b).max()+1e-6):.1f} dB", runs(eb))
