"""Music and effects for the red flags reel, made in numpy: a sparse uneasy minor pulse under the chat, a pop per message, a low thud per flag,
then a warm major resolve from the turn.   python bed.py   -> out/bed.wav"""
import sys, wave
import numpy as np
SR = 44100
ROOTS = [261.63, 196.00, 220.00, 174.61]                     # C, G, Am, F
CHORDS = [(0, 4, 7), (0, 4, 7), (0, 3, 7), (0, 4, 7)]


def env(n, a, r):
    e = np.ones(n); a = int(a * SR); r = int(r * SR)
    if a: e[:a] = np.linspace(0, 1, a)
    if r: e[-r:] *= np.linspace(1, 0, r)
    return e


def tone(f, dur, amp, a, r, harm=(1, 2, 3)):
    t = np.arange(int(dur * SR)) / SR
    w = sum(np.sin(2 * np.pi * f * h * t + h) / h ** 1.8 for h in harm)
    return w * amp * env(len(t), a, r)


def pluck(f, amp):
    t = np.arange(int(1.2 * SR)) / SR
    return (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(4 * np.pi * f * t)) * amp * np.exp(-t * 4.5) * env(len(t), 0.005, 0.05)


def put(buf, t0, x):
    i = int(t0 * SR); j = min(len(buf), i + len(x))
    if i < len(buf): buf[i:j] += x[:j - i]


def build():
    import flags as F
    n = int(F.END * SR); L = np.zeros(n); R = np.zeros(n)
    def both(t, x, p=0.5): put(L, t, x * (1 - p) * 2); put(R, t, x * p * 2)
    t = 0.0; k = 0
    while t < F.TURN - 0.3:                                      # Am / F, low, with a slow plucked pulse
        for semi in ((0, 3, 7), (-4, 0, 3))[k % 2]: both(t, tone(110 * 2 ** (semi / 12), 4.4, 0.035, 0.7, 1.4), 0.35 + 0.1 * (semi % 4))
        for j in range(8): both(t + j * 0.5, pluck(220 * 2 ** (((0, 7, 3, 7)[j % 4] - (4 if k % 2 else 0)) / 12), 0.022), 0.3 + 0.05 * j)
        t += 4.0; k += 1
    t = F.TURN; k = 0
    while t < F.END:                                             # C / G / Am / F, warmer, brighter plucks
        r = ROOTS[k % 4]
        for semi in CHORDS[k % 4]: both(t, tone(r * 2 ** (semi / 12) / 2, 2.6, 0.045, 0.4, 1.0), 0.4 + 0.02 * semi)
        for j, semi in enumerate((0, 7, 12, 19)): both(t + j * 0.5, pluck(r * 2 ** (semi / 12), 0.032), 0.35 + 0.1 * j)
        t += 2.0; k += 1
    x = np.arange(int(0.5 * SR)) / SR
    for m in F.MSG: both(m, np.sin(2 * np.pi * (520 * x + 500 * x ** 2)) * np.exp(-x * 26) * 0.16)                    # message pop
    for f in F.FLAG: both(f, (np.sin(2 * np.pi * (62 * x + 9 * (1 - np.exp(-x * 22)))) * np.exp(-x * 9)) * 0.42)       # flag thud
    for j in range(4): both(F.CARD + 0.6 + 0.2 * j, pluck(1046.5 * 2 ** ((0, 4, 7, 12)[j] / 12), 0.03))
    a = np.stack([L, R], 1) * env(n, 0.1, 1.2)[:, None]
    return a / np.abs(a).max() * 0.7


if __name__ == "__main__":
    a = build()
    with wave.open("out/bed.wav", "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32767).astype(np.int16).tobytes())
    print("bed", len(a) / SR)
