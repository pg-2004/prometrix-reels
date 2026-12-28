"""Soft music bed made in code (numpy, nothing licensed): a warm major pad (I-V-vi-IV, 2 s per chord) with a gentle
plucked arpeggio, and a resolve plus a soft chime when the end card comes in.
  python bed.py <seconds> <endcard_start_seconds> <out.wav>"""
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


def build(total, card):
    n = int(total * SR); L = np.zeros(n); R = np.zeros(n); t = 0.0; k = 0
    while t < card:
        root = ROOTS[k % 4]; chord = CHORDS[k % 4]
        for i, semi in enumerate(chord):
            f = root * 2 ** (semi / 12) / 2
            put(L if i % 2 else R, t, tone(f, 2.6, 0.050, 0.6, 1.0)); put(R if i % 2 else L, t, tone(f * 1.003, 2.6, 0.035, 0.6, 1.0))
        for j, semi in enumerate((0, 7, 12, 16 if chord[1] == 4 else 15)):
            p = pluck(root * 2 ** (semi / 12), 0.030); put(L, t + j * 0.5, p * (0.7 if j % 2 else 1.0)); put(R, t + j * 0.5, p * (1.0 if j % 2 else 0.7))
        t += 2.0; k += 1
    for semi in (0, 4, 7, 12):                                 # resolve on C major under the end card
        f = ROOTS[0] * 2 ** (semi / 12) / 2
        put(L, card, tone(f, total - card + 0.2, 0.045, 0.3, 1.6)); put(R, card, tone(f * 1.002, total - card + 0.2, 0.045, 0.3, 1.6))
    for i, semi in enumerate((24, 31)):                         # soft chime
        c = tone(ROOTS[0] * 2 ** (semi / 12), 2.2, 0.05, 0.004, 2.1, harm=(1, 2.76)) * np.exp(-np.arange(int(2.2 * SR)) / SR * 2.2)
        put(L, card + i * 0.12, c); put(R, card + i * 0.12, c)
    rng = np.random.default_rng(3)                              # muffled fireworks far away (made here, not from the clip)
    for t0, g, side in ((0.35, 0.10, 0.4), (1.5, 0.16, 0.7), (2.9, 0.11, 0.6), (4.9, 0.06, 0.5)):
        m = int(1.1 * SR); x = np.cumsum(rng.standard_normal(m)); x -= np.convolve(x, np.ones(900) / 900, "same"); x = np.convolve(x, np.ones(90) / 90, "same")
        x = x / np.abs(x).max() * np.exp(-np.arange(m) / SR * 5) * env(m, 0.008, 0.2) * g; put(L, t0, x * (1 - side)); put(R, t0, x * side)
    for j in range(4):                                          # a soft tick as each step lights up on the card
        p = pluck(1046.5 * 2 ** ((0, 4, 7, 12)[j] / 12), 0.028); put(L, card + 0.6 + 0.2 * j, p); put(R, card + 0.6 + 0.2 * j, p)
    a = np.stack([L, R], 1); a *= env(n, 0.8, 1.5)[:, None]
    return a / max(1e-9, np.abs(a).max()) * 0.6


if __name__ == "__main__":
    total, card, out = float(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
    a = build(total, card)
    with wave.open(out, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32767).astype(np.int16).tobytes())
    print(out, total)
