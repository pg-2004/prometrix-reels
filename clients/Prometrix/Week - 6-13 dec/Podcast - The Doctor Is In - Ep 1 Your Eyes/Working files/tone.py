"""A line read by the clone (tts.py) is brighter and drier than the lines converted from a clip. This gives it the same tone and a little of the room.
  python tone.py <take> <out> <take to match> [take ...]   (names in out/vo, without the ending)"""
import sys
from pathlib import Path
import numpy as np
from level import SR, load, save
N = 2048; win = np.hanning(N)
def spec(x):                                            # average level per frequency, speech only, smoothed
    f = np.array([np.abs(np.fft.rfft(x[i:i + N] * win)) ** 2 for i in range(0, len(x) - N, N // 2)]); e = f.sum(1); s = 10 * np.log10(f[e > np.percentile(e, 60) * .2].mean(0) + 1e-12)
    q = np.fft.rfftfreq(N, 1 / SR); return np.array([s[(q >= c / 1.19) & (q <= max(c * 1.19, c + 25))].mean() for c in q.clip(40)])
get = lambda t: load(next(Path("out/vo").glob(f"{t}.*")))
x = get(sys.argv[1]); ref = np.mean([spec(get(t)) - spec(get(t)).max() for t in sys.argv[3:]], 0); own = spec(x); own -= own.max(); q = np.fft.rfftfreq(N, 1 / SR)
d = np.clip(ref - own, -10, 6) * .85; d[q < 80] = -12; d[q > 11000] = d[q > 11000].clip(None, 0)
h = np.fft.fftshift(np.fft.irfft(10 ** (d / 20))) * win; y = np.convolve(x, h, "same")
rng = np.random.default_rng(5); n = int(.16 * SR); ir = rng.normal(0, 1, n) * np.exp(-np.arange(n) / SR / .035); ir[: int(.004 * SR)] = 0; ir = np.convolve(ir, np.ones(9) / 9, "same"); ir /= np.sqrt((ir ** 2).sum())
wet = np.convolve(y, ir)[: len(y)]; y = y + wet * 10 ** (-21 / 20); save(f"out/vo/{sys.argv[2]}.wav", y / abs(y).max() * .8)
b = lambda s: " ".join(f"{s[(q >= a) & (q < c)].mean():.0f}" for a, c in ((80, 250), (250, 500), (500, 1000), (1000, 2000), (2000, 4000), (4000, 7900)))
s = spec(y); print("to match", b(ref), "| before", b(own), "| after", b(s - s.max()))
