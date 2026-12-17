"""Sound bed for the Konkan NDuro 2.0 reel (numpy, no paid music). Adapted from the E-Metro restaurant reel's bed.py.
  hook   soft curious plucks under the seller's question (kept low: her line is the hook)
  boot   a light, bright groove starts as the brand is said (kick + shaker + bass, G - D - Em - C)
  card   a whoosh on the wipe, a kick + chord as the card lands, rising ticks as 42 counts up, a ding on "L"
  python bed.py <seconds> <out.wav>"""
import sys, wave
import numpy as np
sys.path.insert(0, __file__.rsplit("\\", 1)[0].rsplit("/", 1)[0])
import pic

SR = 44100; BEAT = 60 / 104
SH = {s[0]: s for s in pic.SHOTS}
BOOT = pic.BOOT_IN; CARD = pic.CARD_IN
WIPES = [s[1] - pic.WIPE for s in pic.SHOTS if s[0] in pic.CARDS]


def env(n, a, r):
    e = np.ones(n); a = int(a * SR); r = int(r * SR)
    if a: e[:a] = np.linspace(0, 1, a)
    if r: e[-r:] *= np.linspace(1, 0, r)
    return e


def note(f, dur, amp, a=0.01, r=0.3):
    t = np.arange(int(dur * SR)) / SR
    w = sum(np.sin(2 * np.pi * f * h * t + h) / h ** 1.7 for h in (1, 2, 3, 4))
    return w * amp * env(len(t), a, r)


def build(total):
    n = int(total * SR); L = np.zeros(n); R = np.zeros(n); rng = np.random.default_rng(7)
    semi = lambda s: 220.0 * 2 ** (s / 12)
    def put(t0, x, pan=0.0):
        i = int(t0 * SR); j = min(n, i + len(x))
        if 0 <= i < n: L[i:j] += x[:j - i] * (1 - pan); R[i:j] += x[:j - i] * (1 + pan)
    def kick(t0, amp):
        tt = np.arange(int(0.3 * SR)) / SR; f = 50 + 80 * np.exp(-tt * 32)
        put(t0, np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 10) * amp)
    def shaker(t0, amp):
        tt = np.arange(int(0.05 * SR)) / SR; x = np.diff(np.concatenate([[0], rng.normal(0, 1, len(tt)) * np.exp(-tt * 90) * amp])); put(t0, x, 0.2)
    def whoosh(t0, d=0.45, amp=0.10):
        m = int(d * SR); tt = np.arange(m) / SR; nz = np.convolve(rng.normal(0, 1, m), np.ones(14) / 14, "same")
        put(t0, nz * np.sin(np.pi * tt / d) ** 2 * amp)
    def chord(t0, notes, d, amp, a=0.02, r=0.6):
        for k, s in enumerate(notes): put(t0, note(semi(s), d, amp, a=a, r=r), 0.3 * (k % 2 * 2 - 1))
    # hook: soft curious plucks, low
    for i, t0 in enumerate(np.arange(0.10, BOOT - 0.2, BEAT / 2)):
        put(t0, note(semi((10, 14, 17, 14)[i % 4]), 0.5, 0.006, a=0.003, r=0.45), 0.2)
    for w in WIPES: whoosh(w - 0.05)
    # groove from the boot shot on: G D Em C
    prog = [(-14, -2, 2, 5), (-19, -7, -3, 0), (-17, -5, -2, 2), (-21, -9, -5, -2)]
    bar = 4 * BEAT; t0 = BOOT; i = 0
    while t0 < total:
        chord(t0, prog[i % 4], bar + 0.3, 0.012, a=0.12, r=0.5)
        for k in range(4):
            tb = t0 + k * BEAT
            if tb < total: put(tb, note(semi(prog[i % 4][0] - 12), BEAT * 0.85, 0.026, a=0.01, r=0.2))
        t0 += bar; i += 1
    CHG, RIDE, END = getattr(pic, "CHG_IN", 1e9), getattr(pic, "RIDE_IN", 1e9), getattr(pic, "END_IN", 1e9)
    for tb in np.arange(BOOT, total, BEAT):
        if CHG <= tb < RIDE - 0.05: shaker(tb + BEAT / 2, 0.016); continue      # evening charge: the beat breathes
        kick(tb, 0.07 if tb < CARD else 0.09 if tb < END else 0.06); shaker(tb + BEAT / 2, 0.028 if tb < END else 0.018)
    # card: lands with a kick + bright chord, count-up ticks, a ding on "L"
    if total > CARD:
        kick(CARD, 0.22); chord(CARD, (-14, -2, 2, 5, 10), 2.4, 0.016, a=0.01, r=2.0)
        ts = pic.NUM_AT + (pic.NUM_END - pic.NUM_AT) * (1 - (1 - np.linspace(0, 1, 12)) ** 1.6)
        for k, t1 in enumerate(ts):
            tt = np.arange(int(0.04 * SR)) / SR; put(t1, np.sin(2 * np.pi * (1500 + 40 * k) * tt) * np.exp(-tt * 120) * 0.04)
        for f, d, amp in ((semi(22), 0.0, 0.03), (semi(29), 0.07, 0.022), (semi(34), 0.14, 0.012)):
            put(pic.NUM_END + d, note(f, 1.6, amp, a=0.002, r=1.5))
    if total > END:                                             # end card lands; a soft ding as the button appears
        kick(END, 0.20); chord(END, (-14, -2, 2, 5, 10), 4.0, 0.016, a=0.01, r=3.0)
        for f, d, amp in ((semi(22), 0.0, 0.026), (semi(29), 0.08, 0.018)): put(pic.BTN_AT + d, note(f, 1.4, amp, a=0.002, r=1.3))
    fade = env(n, 0.02, 1.2 if total > END else 0.6); L *= fade; R *= fade
    return np.stack([L, R], 1)


if __name__ == "__main__":
    total, out = float(sys.argv[1]), sys.argv[2]
    a = build(total); a = a / max(1e-9, np.abs(a).max()) * 0.5
    with wave.open(out, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32767).astype(np.int16).tobytes())
    print("wrote", out, total)
