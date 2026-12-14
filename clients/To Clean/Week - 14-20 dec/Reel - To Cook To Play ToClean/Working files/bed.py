"""Sound bed for the ToClean welcome reel, 120 bpm, C major, plucked-string ukulele + soft kick, claps and shaker (numpy, no paid music).
  python bed.py <seconds> <out.wav> [end-card start]
  0 - 6 s   muted plucks under the three messes (light, curious)      6 - 8 s  only a rising shimmer under the wipe
  8 s       the groove opens on the logo, with a sparkle and a soft wooden knock for each product that lands"""
import sys, wave
import numpy as np
SR = 44100; B = 0.5; LOGO = 8.0; KNOCKS = [8.26, 8.385, 8.51, 8.635, 8.76, 8.885]; LANDS = [10.28, 13.60, 13.76]                  # sprays landing in the kitchen and bathroom
SCENT = [(16.75, 79), (17.75, 81), (18.5, 84), (19.25, 88)]                                                                # one bell per scent, rising
VOICE = [(9.4, 11.5), (12.1, 14.95), (15.1, 16.0), (16.8, 17.5), (17.8, 18.3), (18.5, 19.1), (19.3, 19.9), (20.1, 22.2), (22.3, 23.9), (24.3, 25.85), (26.2, 28.05)]
rng = np.random.default_rng(7)
def hz(m): return 440 * 2 ** ((m - 69) / 12)
def pluck(m, d, amp, damp=0.996, bright=0.55):
    n = int(d * SR); p = int(SR / hz(m)); b = rng.uniform(-1, 1, p); b = np.convolve(np.r_[b, b], [bright, 1 - bright], "same")[:p]; b -= b.mean(); o = np.empty(n)
    for i in range(0, n, p):                                                          # Karplus-Strong, one period at a time
        k = min(p, n - i); o[i:i + k] = b[:k]; b = damp * 0.5 * (b + np.roll(b, 1))
    o *= np.minimum(1, np.arange(n) / 60) * np.minimum(1, (n - np.arange(n)) / (0.04 * SR)); return o * amp
def build(total, end=None):
    n = int(total * SR); L = np.zeros(n); R = np.zeros(n); t = lambda d: np.arange(int(d * SR)) / SR
    def put(at, x, pan=0.0):
        i = int(at * SR); j = min(n, i + len(x))
        if 0 <= i < n: L[i:j] += x[:j - i] * (1 - pan); R[i:j] += x[:j - i] * (1 + pan)
    def kick(at, a): x = t(0.28); put(at, np.sin(2 * np.pi * np.cumsum(48 + 75 * np.exp(-x * 34)) / SR) * np.exp(-x * 11) * a)
    def clap(at, a):
        x = t(0.16); z = np.convolve(rng.normal(0, 1, len(x)), [1, -0.6], "same"); e = sum(np.exp(-np.maximum(0, x - s) * 70) * (x >= s) for s in (0, 0.011, 0.023)); put(at, z * e * a, 0.1)
    def shaker(at, a): x = t(0.05); put(at, np.diff(np.r_[0, rng.normal(0, 1, len(x))]) * np.exp(-x * 85) * a, -0.25)
    def bell(at, m, a, d=1.3): x = t(d); put(at, (np.sin(2 * np.pi * hz(m) * x) + 0.35 * np.sin(2 * np.pi * hz(m) * 2.76 * x) * np.exp(-x * 9)) * np.exp(-x * 4.2) * a, 0.2)
    def bass(at, m, d, a): x = t(d); put(at, (np.sin(2 * np.pi * hz(m) * x) + 0.25 * np.sin(4 * np.pi * hz(m) * x)) * np.minimum(1, x / 0.01) * np.exp(-x * 3.2) * a)
    def strum(at, ch, a, d=0.9, up=False):
        for k, m in enumerate(ch[::-1] if up else ch): put(at + 0.012 * k, pluck(m, d, a), 0.12 * (k - 1.5))
    C, G, Am, F = (60, 64, 67, 72), (59, 62, 67, 71), (57, 64, 69, 72), (60, 65, 69, 72)
    # hook: short dry plucks, one little phrase per mess, a knock on each cut
    for i, m in enumerate((67, None, 64, 67, None, 72, 71, 67, 69, None, 65, 69, None, 72, 74, 72, 67, 71, 74, 79, None, 79, None, None)):
        if m and i * B / 2 < 6: put(0.02 + i * B / 2, pluck(m, 0.22, 0.17, damp=0.985), 0.15)
    for c in (0, 2.5, 4.5): kick(c, 0.22); bass(c, 48, 0.5, 0.10)
    # wipe: a rising shimmer, then the logo
    x = t(1.9); z = np.convolve(rng.normal(0, 1, len(x)), np.ones(9) / 9, "same"); put(6.1, z * (x / 1.9) ** 2.6 * 0.07)
    for k, m in enumerate((72, 74, 76, 79, 81, 84)): bell(6.9 + k * 0.18, m, 0.010 + 0.003 * k, 0.7)
    if total > LOGO:
        kick(LOGO, 0.30); strum(LOGO, C, 0.16, 1.6)
        for d, m, a in ((0, 84, .05), (.09, 88, .04), (.18, 91, .035), (.36, 96, .022)): bell(LOGO + 0.1 + d, m, a)
        for k in KNOCKS: x = t(0.12); put(k, (np.sin(2 * np.pi * 330 * x) + 0.6 * np.sin(2 * np.pi * 512 * x)) * np.exp(-x * 48) * 0.10)
        at, i = LOGO, 0; prog = (C, G, Am, F); root = {C: 48, G: 43, Am: 45, F: 41}
        stop = end or total
        while at < total:
            if end and at >= total - 1:                                                       # last bar: one open chord that rings out
                kick(at, 0.2); strum(at, C, 0.15, min(1.6, total - at)); bass(at, 48, 0.5, 0.12); bell(at, 84, 0.03, 0.5); break
            ch = prog[i % 4]; calm = at >= stop
            for k, (o, up, a) in enumerate(((0, 0, .13), (1, 0, .10), (1.5, 1, .08), (2.5, 1, .08), (3, 0, .11), (3.5, 1, .08))):   # island strum
                if at + o * B < total and not (i == 0 and o == 0): strum(at + o * B, ch, a * (0.75 if calm else 1), 0.7, bool(up))
            bass(at, root[ch], 0.9, 0.13); bass(at + 1.5 * B, root[ch], 0.4, 0.08); bass(at + 2 * B, root[ch] + 7, 0.8, 0.10)
            for b in range(4):
                if b % 2 == 0: kick(at + b * B, 0.18)
                else: clap(at + b * B, 0.035)
                shaker(at + b * B, 0.012); shaker(at + (b + .5) * B, 0.022)
            at += 4 * B; i += 1
    if end:
        for k in LANDS: x = t(0.14); put(k, (np.sin(2 * np.pi * 240 * x) + 0.6 * np.sin(2 * np.pi * 410 * x)) * np.exp(-x * 42) * 0.12)
        for k, m in SCENT: bell(k, m, 0.032, 0.9)
        for d, m, a in ((0, 84, .04), (.09, 88, .03), (.18, 91, .026)): bell(end + 0.1 + d, m, a)
        g = np.ones(n)                                                                        # dip under the voice
        for a, z in VOICE: g[int((a - 0.05) * SR):int((z + 0.05) * SR)] = 0.50
        k = int(0.14 * SR); g = np.convolve(np.r_[np.full(k, g[0]), g, np.full(k, g[-1])], np.ones(k) / k, "same")[k:-k]; L *= g; R *= g
    e = np.ones(n); f = int(0.5 * SR); e[-f:] = np.linspace(1, 0, f) ** 1.5; return np.stack([L * e, R * e], 1)
if __name__ == "__main__":
    a = build(float(sys.argv[1]), float(sys.argv[3]) if len(sys.argv) > 3 else None); a = np.tanh(a * 1.6); a = a / np.abs(a).max() * 0.6
    with wave.open(sys.argv[2], "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32767).astype(np.int16).tobytes())
    print("wrote", sys.argv[2])
