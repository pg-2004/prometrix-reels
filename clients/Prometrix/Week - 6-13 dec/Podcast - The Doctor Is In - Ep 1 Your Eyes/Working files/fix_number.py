"""The converted line "Number kam se kam…" (d_lasik1_b) lost the "na" of "number": the conversion made it a stray syllable.
This puts back 85 ms of the take's own "na" (level-matched, crossfaded) and writes out/lvl/d_lasik1_b2.wav, on the same time base as the take.
  python fix_number.py   (after level.py)"""
import numpy as np
from level import SR, load, save
S = lambda t: int(round(t * SR))
b = load("out/lvl/d_lasik1_b.wav"); og = load("out/wav/d_lasik1.wav")[: len(b)]
a, e, k = 4.005, 4.095, S(0.015)
seg = og[S(a):S(e)] * np.sqrt((b[S(4.01):S(4.08)] ** 2).mean() / (og[S(4.01):S(4.08)] ** 2).mean())
w = np.linspace(0, 1, k); y = b.copy(); y[: S(a)] = 0; seg[: S(0.005)] *= np.linspace(0, 1, S(0.005))
y[S(a):S(e) - k] = seg[:-k]; y[S(e) - k:S(e)] = seg[-k:] * (1 - w) + b[S(e) - k:S(e)] * w
save("out/lvl/d_lasik1_b2.wav", y)
F = lambda x: (lambda P, q: float((P * q).sum() / P.sum()))(np.abs(np.fft.rfft(x * np.hanning(len(x)))) ** 2, np.fft.rfftfreq(len(x), 1 / SR))
print("brightness (Hz): spliced 'na'", round(F(seg)), "| the clone's own 'na'", round(F(b[S(a):S(e)])), "| clone, next 0.3 s", round(F(b[S(e):S(e + .3)])), "| take, next 0.3 s", round(F(og[S(e):S(e + .3)])))
print("level dB: spliced", round(10 * np.log10((seg ** 2).mean()), 1), "| clone 'na'", round(10 * np.log10((b[S(a):S(e)] ** 2).mean()), 1))
