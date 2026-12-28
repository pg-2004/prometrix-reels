"""Sound bed for ToClean reel 3 (essential oil in every bottle), made in numpy (no paid music). The plucked-string sound of reels 1 and 2, calmer.
  python bed.py <seconds> <out.wav>
  0 - 3 s     the hook: a soft warm pad, a high pluck as the drop lets go
  3.34 s      the drop opens into light: a chime bloom
  4.72 s on   a gentle plucked groove in D major; a soft whoosh on each slide and a glassy plink on each drop"""
import sys, wave
import numpy as np
SR = 44100; B = 0.6
VOICE = [(0.05, 2.83), (3.10, 4.86), (5.0, 7.61), (7.75, 9.45), (9.66, 10.84)]          # the music dips under these
SLIDES = [4.72, 5.45, 6.17, 7.45, 9.40]
DROPS = [5.04, 5.74, 6.50, 7.86, 8.16, 8.46, 8.76, 9.80]                                  # as in pic.py
BURST = 3.34; GROOVE = 4.72
rng = np.random.default_rng(11)
def hz(m): return 440 * 2 ** ((m - 69) / 12)
def pluck(m, d, amp, damp=0.996, bright=0.5):
    n = int(d * SR); p = int(SR / hz(m)); b = rng.uniform(-1, 1, p); b = np.convolve(np.r_[b, b], [bright, 1 - bright], "same")[:p]; b -= b.mean(); o = np.empty(n)
    for i in range(0, n, p):
        k = min(p, n - i); o[i:i + k] = b[:k]; b = damp * 0.5 * (b + np.roll(b, 1))
    o *= np.minimum(1, np.arange(n) / 60) * np.minimum(1, (n - np.arange(n)) / (0.04 * SR)); return o * amp
def build(total):
    n = int(total * SR); L = np.zeros(n); R = np.zeros(n); t = lambda d: np.arange(int(d * SR)) / SR
    def put(at, x, pan=0.0):
        i = int(at * SR); j = min(n, i + len(x))
        if 0 <= i < n: L[i:j] += x[:j - i] * (1 - pan); R[i:j] += x[:j - i] * (1 + pan)
    def bell(at, m, a, d=1.6, pan=0.2): x = t(d); put(at, (np.sin(2 * np.pi * hz(m) * x) + 0.3 * np.sin(2 * np.pi * hz(m) * 2.76 * x) * np.exp(-x * 9)) * np.exp(-x * 3.5) * a, pan)
    def pad(at, ms, d, a):
        x = t(d); env = np.minimum(1, x / 0.8) * np.minimum(1, (d - x) / 0.8); s = sum(np.sin(2 * np.pi * hz(m) * x + k) + 0.3 * np.sin(2 * np.pi * hz(m) * 2.003 * x) for k, m in enumerate(ms))
        put(at, s * env * a / len(ms))
    def bass(at, m, d, a): x = t(d); put(at, (np.sin(2 * np.pi * hz(m) * x) + 0.2 * np.sin(4 * np.pi * hz(m) * x)) * np.minimum(1, x / 0.01) * np.exp(-x * 2.6) * a)
    def kick(at, a): x = t(0.25); put(at, np.sin(2 * np.pi * np.cumsum(46 + 60 * np.exp(-x * 30)) / SR) * np.exp(-x * 12) * a)
    def shaker(at, a): x = t(0.05); put(at, np.diff(np.r_[0, rng.normal(0, 1, len(x))]) * np.exp(-x * 90) * a, -0.3)
    def whoosh(at, a=0.05): x = t(0.32); z = np.convolve(rng.normal(0, 1, len(x)), np.ones(12) / 12, "same"); put(at - 0.05, z * np.sin(np.pi * x / 0.32) ** 2 * a, 0.2)
    def plink(at, m, a=0.07):                                                                     # a drop: a short glassy tone that bends up a little
        x = t(0.35); f = hz(m) * (1 + 0.25 * np.exp(-x * 40)); put(at, (np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.25 * np.sin(2 * np.pi * np.cumsum(f * 2.4) / SR)) * np.exp(-x * 11) * a, 0.15)
    # the hook: a warm pad on D, a pluck as the drop lets go
    pad(0.0, (50, 57, 62, 66), 3.6, 0.07)
    for i, m in enumerate((74, None, 78, None, 81, None, 78, None)): put(0.3 + i * 0.35, pluck(m, 0.5, 0.05, damp=0.992), 0.2) if m else None
    plink(2.72, 86, 0.06)
    # the drop opens into light
    for d, m, a in ((0, 86, .06), (.1, 90, .05), (.2, 93, .04), (.4, 98, .025)): bell(BURST + d, m, a)
    pad(BURST, (50, 57, 62, 66, 69), 1.8, 0.06); bass(BURST, 38, 1.4, 0.10)
    # the groove: D - A - Bm - G, soft plucks
    D, A, Bm, G = (62, 66, 69, 74), (61, 64, 69, 73), (62, 66, 71, 74), (62, 67, 71, 74); prog = (D, A, Bm, G); root = {D: 38, A: 45, Bm: 47, G: 43}
    at, i = GROOVE, 0
    while at < total:
        ch = prog[i % 4]
        for o, k in ((0, 0), (0.5, 1), (1, 2), (1.5, 3), (2, 1), (2.5, 2), (3, 3), (3.5, 2)):
            if at + o * B < total: put(at + o * B, pluck(ch[k], 0.6, 0.075 if o % 1 == 0 else 0.055), 0.15 * (k - 1.5))
        bass(at, root[ch], 1.2, 0.11); bass(at + 2 * B, root[ch], 0.8, 0.07)
        for b in range(4):
            if b in (0, 2): kick(at + b * B, 0.10)
            shaker(at + (b + .5) * B, 0.015)
        at += 4 * B; i += 1
    for s in SLIDES: whoosh(s)
    for k, d in enumerate(DROPS): plink(d, (88, 90, 93, 86, 88, 90, 93, 95)[k])
    g = np.ones(n)
    for a, z in VOICE: g[int(max(0, a - 0.05) * SR):int((z + 0.05) * SR)] = 0.6
    k = int(0.14 * SR); g = np.convolve(np.r_[np.full(k, g[0]), g, np.full(k, g[-1])], np.ones(k) / k, "same")[k:-k]; L *= g; R *= g
    e = np.ones(n); f = int(0.4 * SR); e[-f:] = np.linspace(1, 0, f) ** 1.5; return np.stack([L * e, R * e], 1)
if __name__ == "__main__":
    a = build(float(sys.argv[1])); a = np.tanh(a * 1.6); a = a / np.abs(a).max() * 0.6
    with wave.open(sys.argv[2], "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32767).astype(np.int16).tobytes())
    print("wrote", sys.argv[2])
