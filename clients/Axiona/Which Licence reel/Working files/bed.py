"""Sound bed for the Axiona "which licence" reel (numpy, no paid music). Timings come from lic.py.
  0 - Q        tense hook: B minor pad, a heavy hit + bright tick on each acronym slam
  Q - BOARD    whoosh as the acronyms fly into chips, a pop on the "?", a soft drop on the pin
  BOARD - FOLD upbeat D A Bm G groove at 100 bpm (lighter under the voice), a rising pluck as each chip lights, pops on the tags
  FOLD -       riser, impact as the logo forms, chime on the star, warm major chord through the end card
  python bed.py <out.wav>"""
import sys, wave
import numpy as np
import lic

SR = 44100; BEAT = 0.6
TOTAL = lic.END


def env(n, a, r):
    e = np.ones(n); a = int(a * SR); r = int(r * SR)
    if a: e[:a] = np.linspace(0, 1, a)
    if r: e[-r:] *= np.linspace(1, 0, r)
    return e


def note(f, dur, amp, a=1.2, r=1.5):
    t = np.arange(int(dur * SR)) / SR
    w = sum(np.sin(2 * np.pi * f * h * t + h) / h ** 1.6 for h in (1, 2, 3, 4)) * (1 + 0.003 * np.sin(2 * np.pi * 0.3 * t))
    return w * amp * env(len(t), a, r)


def build():
    n = int(TOTAL * SR); L = np.zeros(n); R = np.zeros(n); rng = np.random.default_rng(7)
    A = 220.0; semi = lambda s: A * 2 ** (s / 12)

    def put(buf, t0, x):
        i = int(t0 * SR); j = min(len(buf), i + len(x))
        if 0 <= i < len(buf): buf[i:j] += x[:j - i]

    def both(t0, x, d=0.0): put(L, t0, x); put(R, t0 + d, x)

    def chord(t0, notes, d, amp, a=1.0, r=1.3):
        for k, s in enumerate(notes):
            x = note(semi(s), d, amp, a=a, r=r); put(L, t0, x * (0.6 + 0.1 * k)); put(R, t0, x * (0.95 - 0.1 * k))

    def kick(t0, amp):
        tt = np.arange(int(0.32 * SR)) / SR; f = 48 + 70 * np.exp(-tt * 30)
        both(t0, np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 9) * amp)

    def shaker(t0, amp):
        tt = np.arange(int(0.05 * SR)) / SR; x = np.diff(np.concatenate([[0], rng.normal(0, 1, len(tt)) * np.exp(-tt * 90) * amp]))
        both(t0, x, 0.003)

    def whoosh(t0, dur, amp, rise=False):
        m = int(dur * SR); tt = np.arange(m) / SR; nz = np.convolve(rng.normal(0, 1, m), np.ones(14) / 14, "same")
        shape = (tt / tt[-1]) ** 2.3 if rise else np.sin(np.pi * tt / tt[-1]) ** 2
        both(t0, nz * shape * amp, 0.02)

    def tick(t0, amp, f=1500):
        tt = np.arange(int(0.07 * SR)) / SR
        both(t0, (np.sin(2 * np.pi * f * tt) * 0.5 + rng.normal(0, 0.3, len(tt))) * np.exp(-tt * 70) * amp, 0.004)

    # ── hook: tense pad, a hit per acronym ──
    chord(0.0, (-22, -10, -7, -3), lic.Q + 1.2, 0.018, a=0.4, r=1.0)
    for i, s in enumerate(lic.SLAM):
        kick(s - 0.01, 0.20); tick(s, 0.06, 1300 + 120 * i)
        x = note(semi(-10 + 2 * i), 0.5, 0.020, a=0.004, r=0.45); both(s, x, 0.01)
    for tb in np.arange(lic.SLAM[0] + BEAT / 2, lic.Q, BEAT): shaker(tb, 0.02)
    # ── fly / ? / pin ──
    whoosh(lic.Q - 0.05, 0.8, 0.10)
    x = note(semi(14), 0.5, 0.026, a=0.003, r=0.45); both(lic.QMARK, x); kick(lic.QMARK, 0.10)
    tt = np.arange(int(0.25 * SR)) / SR; both(lic.PIN + 0.42, np.sin(2 * np.pi * (300 - 500 * tt) * tt) * np.exp(-tt * 18) * 0.05)   # pin plop
    chord(lic.Q + 0.8, (-26, -14, -10, -7), lic.TITLE_AT - lic.Q - 0.4, 0.016, a=0.8, r=0.6)
    whoosh(lic.TITLE_AT - 0.1, 0.6, 0.05)
    # ── board groove: D A Bm G ──
    G0, G1 = lic.TITLE_AT, lic.FOLD
    prog = [(-19, -7, -3, 0), (-24, -12, -8, -5), (-22, -10, -7, -3), (-26, -14, -10, -7)]
    t0, i = G0, 0
    while t0 < G1 - 0.05:
        d = min(4 * BEAT, G1 - t0); chord(t0, prog[i % 4], d + 0.5, 0.014, a=0.25, r=0.6)
        for k in range(4):
            tb = t0 + k * BEAT
            if tb < G1 - 0.05: both(tb, note(semi(prog[i % 4][0] - 12), BEAT * 0.9, 0.026, a=0.01, r=0.25))
        t0 += 4 * BEAT; i += 1
    for tb in np.arange(G0, G1 - 0.05, BEAT): kick(tb, 0.075); shaker(tb + BEAT / 2, 0.022)
    for k, (_, _, appear, on) in enumerate(lic.ROWS):
        whoosh(appear - 0.05, 0.45, 0.035)
        both(on, note(semi(9 + 2 * k), 0.9, 0.028, a=0.003, r=0.8), 0.01)
        both(on + 0.07, note(semi(16 + 2 * k), 0.7, 0.012, a=0.003, r=0.6), 0.01)
    for _, at in lic.TAGS: tick(at, 0.05, 1900)
    # ── fold, logo, end card ──
    whoosh(lic.FOLD - 0.55, 0.85, 0.10, rise=True)
    kick(lic.LOGO_AT - 0.05, 0.24); kick(lic.LOGO_AT + 0.25, 0.08)
    chord(lic.LOGO_AT - 0.1, (-31, -19, -12, -7, -3, 0), TOTAL - lic.LOGO_AT + 0.3, 0.022, a=0.5, r=3.0)
    for f, d, amp in ((semi(16), 0.0, 0.030), (semi(21), 0.08, 0.022), (semi(28), 0.16, 0.012)):
        both(lic.LOGO_AT + 0.70 + d, note(f, 2.6, amp, a=0.003, r=2.5), 0.01)
    CARD = 31.55
    for tb in np.arange(lic.LOGO_AT + 1.8, TOTAL - 1.2, BEAT * 2): kick(tb, 0.05)
    for f, d, amp in ((semi(16), 0.0, 0.024), (semi(21), 0.08, 0.018), (semi(28), 0.16, 0.010)):
        both(CARD + d, note(f, 2.4, amp, a=0.003, r=2.3), 0.01)
    fade = env(n, 0.02, 1.4); L *= fade; R *= fade
    return np.stack([L, R], 1)


if __name__ == "__main__":
    a = build(); a = a / max(1e-9, np.abs(a).max()) * 0.5
    with wave.open(sys.argv[1], "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32767).astype(np.int16).tobytes())
    print("wrote", sys.argv[1], TOTAL)
