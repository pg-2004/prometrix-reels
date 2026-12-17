"""Sound bed for ToClean reel 2 (shower filter), 120 bpm, made in numpy (no paid music). The plucked-string sound of reel 1, so the brand sounds the same.
  python bed.py <seconds> <out.wav>
  0 - 6.7 s  the problem: sparse, low muted plucks in A minor, a soft kick on each cut (the clips' own water sound carries it)
  6.7 s      the filter: a bright chime and the ukulele groove opens in C major"""
import sys, wave
import numpy as np
SR = 44100; B = 0.5; TURN = 6.7
VOICE = [(0.05, 1.6), (2.35, 6.55), (6.85, 9.8), (10.32, 15.65), (16.07, 21.12), (21.66, 23.85), (24.37, 27.58)]                                      # the music dips under these
LAYERS = [7.95 + 0.085 * i + 0.30 for i in range(11)]; CLOSE = 9.72                        # a tick as each of the 11 layers settles (pic.py), a soft whoosh as they close
rng = np.random.default_rng(7)
def hz(m): return 440 * 2 ** ((m - 69) / 12)
def pluck(m, d, amp, damp=0.996, bright=0.55):
    n = int(d * SR); p = int(SR / hz(m)); b = rng.uniform(-1, 1, p); b = np.convolve(np.r_[b, b], [bright, 1 - bright], "same")[:p]; b -= b.mean(); o = np.empty(n)
    for i in range(0, n, p):                                                          # Karplus-Strong, one period at a time
        k = min(p, n - i); o[i:i + k] = b[:k]; b = damp * 0.5 * (b + np.roll(b, 1))
    o *= np.minimum(1, np.arange(n) / 60) * np.minimum(1, (n - np.arange(n)) / (0.04 * SR)); return o * amp
def build(total):
    n = int(total * SR); L = np.zeros(n); R = np.zeros(n); t = lambda d: np.arange(int(d * SR)) / SR
    def put(at, x, pan=0.0):
        i = int(at * SR); j = min(n, i + len(x))
        if 0 <= i < n: L[i:j] += x[:j - i] * (1 - pan); R[i:j] += x[:j - i] * (1 + pan)
    def kick(at, a): x = t(0.28); put(at, np.sin(2 * np.pi * np.cumsum(48 + 75 * np.exp(-x * 34)) / SR) * np.exp(-x * 11) * a)
    def shaker(at, a): x = t(0.05); put(at, np.diff(np.r_[0, rng.normal(0, 1, len(x))]) * np.exp(-x * 85) * a, -0.25)
    def clap(at, a):
        x = t(0.16); z = np.convolve(rng.normal(0, 1, len(x)), [1, -0.6], "same"); e = sum(np.exp(-np.maximum(0, x - s) * 70) * (x >= s) for s in (0, 0.011, 0.023)); put(at, z * e * a, 0.1)
    def bell(at, m, a, d=1.3): x = t(d); put(at, (np.sin(2 * np.pi * hz(m) * x) + 0.35 * np.sin(2 * np.pi * hz(m) * 2.76 * x) * np.exp(-x * 9)) * np.exp(-x * 4.2) * a, 0.2)
    def bass(at, m, d, a): x = t(d); put(at, (np.sin(2 * np.pi * hz(m) * x) + 0.25 * np.sin(4 * np.pi * hz(m) * x)) * np.minimum(1, x / 0.01) * np.exp(-x * 3.2) * a)
    def strum(at, ch, a, d=0.9, up=False):
        for k, m in enumerate(ch[::-1] if up else ch): put(at + 0.012 * k, pluck(m, d, a), 0.12 * (k - 1.5))
    # the problem: a slow, low, slightly uneasy phrase, like drips
    for i, m in enumerate((57, None, 60, None, 64, None, 62, 60, None, 57, None, 55, None, 57, None, 60, 59, None, 57, None, None, 52, None, None, None, None)):
        if m and 0.02 + i * B / 2 < TURN - 0.1: put(0.02 + i * B / 2, pluck(m, 0.3, 0.15, damp=0.985), 0.15)
    for c in (0.0, 2.3): kick(c, 0.20); bass(c, 45, 0.6, 0.10)
    x = t(0.9); z = np.convolve(rng.normal(0, 1, len(x)), np.ones(9) / 9, "same"); put(TURN - 0.9, z * (x / 0.9) ** 2.6 * 0.06)        # a short rise into the turn
    # the filter: chime + groove
    kick(TURN, 0.30); bass(TURN, 48, 0.9, 0.13)
    for d, m, a in ((0, 84, .05), (.09, 88, .04), (.18, 91, .035), (.36, 96, .022)): bell(TURN + 0.05 + d, m, a)
    C, G, Am, F = (60, 64, 67, 72), (59, 62, 67, 71), (57, 64, 69, 72), (60, 65, 69, 72); prog = (C, G, Am, F); root = {C: 48, G: 43, Am: 45, F: 41}
    at, i = TURN, 0
    while at < total:
        ch = prog[i % 4]
        for o, up, a in ((0, 0, .13), (1, 0, .10), (1.5, 1, .08), (2.5, 1, .08), (3, 0, .11), (3.5, 1, .08)):                      # island strum
            if at + o * B < total: strum(at + o * B, ch, a, 0.7, bool(up))
        if i: bass(at, root[ch], 0.9, 0.13)
        bass(at + 1.5 * B, root[ch], 0.4, 0.08); bass(at + 2 * B, root[ch] + 7, 0.8, 0.10)
        for b in range(4):
            if b % 2 == 0: kick(at + b * B, 0.16) if (i or b) else None
            else: clap(at + b * B, 0.03)
            shaker(at + b * B, 0.012); shaker(at + (b + .5) * B, 0.02)
        at += 4 * B; i += 1
    for k, at in enumerate(LAYERS):                                                       # glassy ticks, rising a little, layer by layer
        x = t(0.09); f0 = 1500 + 60 * k; put(at, (np.sin(2 * np.pi * f0 * x) + 0.4 * np.sin(2 * np.pi * f0 * 2.4 * x)) * np.exp(-x * 60) * 0.05, 0.3 * (-1) ** k)
    x = t(0.4); z = np.convolve(rng.normal(0, 1, len(x)), np.ones(15) / 15, "same"); put(CLOSE, z * np.sin(np.pi * x / 0.4) ** 2 * 0.05)
    if total > 12:                                                                        # the rest of the reel
        for at in (10.2, 11.15, 12.6):                                                    # a metal click on each install step
            x = t(0.06); put(at + 0.02, (np.sin(2 * np.pi * 2600 * x) + 0.7 * np.sin(2 * np.pi * 4100 * x) + rng.normal(0, 0.4, len(x))) * np.exp(-x * 110) * 0.09, 0.15)
        for d, m, a in ((0, 79, .04), (.12, 84, .035)): bell(14.33 + d, m, a)                # "bas… beech mein"
        x = t(2.7); z = np.convolve(rng.normal(0, 1, len(x)), np.ones(5) / 5, "same"); put(21.4, z * np.minimum(1, x / 0.4) * np.minimum(1, (2.7 - x) / 0.4) * 0.035)   # a soft shower under the last shot
        for d, m, a in ((0, 84, .05), (.09, 88, .04), (.18, 91, .035), (.36, 96, .022)): bell(24.1 + 0.05 + d, m, a)   # the end card
    g = np.ones(n)                                                                        # dip under the voice
    for a, z in VOICE: g[int(max(0, a - 0.05) * SR):int((z + 0.05) * SR)] = 0.55
    k = int(0.14 * SR); g = np.convolve(np.r_[np.full(k, g[0]), g, np.full(k, g[-1])], np.ones(k) / k, "same")[k:-k]; L *= g; R *= g
    e = np.ones(n); f = int(0.4 * SR); e[-f:] = np.linspace(1, 0, f) ** 1.5; return np.stack([L * e, R * e], 1)
if __name__ == "__main__":
    a = build(float(sys.argv[1])); a = np.tanh(a * 1.6); a = a / np.abs(a).max() * 0.6
    with wave.open(sys.argv[2], "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32767).astype(np.int16).tobytes())
    print("wrote", sys.argv[2])
