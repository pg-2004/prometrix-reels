"""Sound bed for the Three Doors reel (numpy, no paid music): room tone throughout, a soft minor pad when the narrator
starts, a woody tick under every word the wall writes, a lift to major at the turn, a warm resolve on the end card.
  python bed.py <seconds> <out.wav>"""
import sys, wave
import numpy as np
SR = 44100
PROBLEM, TURN, ENDCARD = 5.0, 11.4, 19.0
TICKS = [6.10, 6.42, 9.78, 10.10, 10.32, 10.56, 12.25, 13.90]


def env(n, a, r):
    e = np.ones(n); a = int(a * SR); r = int(r * SR)
    if a: e[:a] = np.linspace(0, 1, a)
    if r: e[-r:] *= np.linspace(1, 0, r)
    return e


def note(f, dur, amp, a=1.2, r=1.5):
    t = np.arange(int(dur * SR)) / SR
    w = sum(np.sin(2 * np.pi * f * h * t + h) / h ** 1.6 for h in (1, 2, 3, 4)) * (1 + 0.003 * np.sin(2 * np.pi * 0.3 * t))
    return w * amp * env(len(t), a, r)


def put(buf, t0, x):
    i = int(t0 * SR); j = min(len(buf), i + len(x))
    if i < len(buf): buf[i:j] += x[:j - i]


def build(total):
    n = int(total * SR); L = np.zeros(n); R = np.zeros(n); rng = np.random.default_rng(7)
    # room tone: soft brown noise
    b = np.cumsum(rng.normal(0, 1, n)); b -= np.convolve(b, np.ones(4000) / 4000, "same"); b /= np.abs(b).max()
    L += b * 0.012; R += np.roll(b, 900) * 0.012
    A = 220.0; semi = lambda s: A * 2 ** (s / 12)
    # problem: A minor -> F (soft, low)
    for t0, chord, d in [(PROBLEM, (-12, -5, 0, 3), 3.4), (PROBLEM + 3.2, (-16, -9, -4, 0), TURN - PROBLEM - 3.0)]:
        for k, s in enumerate(chord):
            x = note(semi(s), d + 1.2, 0.022, a=1.4, r=1.4); put(L, t0, x * (0.6 + 0.1 * k)); put(R, t0, x * (0.9 - 0.1 * k))
    # turn: C major -> G -> C, brighter, with a gentle 8th-note pulse
    seq = [(TURN, (-9, -2, 3, 7), 2.6), (TURN + 2.5, (-14, -2, 2, 5), 2.6), (TURN + 5.0, (-9, -5, 3, 7), ENDCARD - TURN - 4.6)]
    for t0, chord, d in seq:
        for k, s in enumerate(chord):
            x = note(semi(s), d + 1.0, 0.024, a=0.8, r=1.2); put(L, t0, x * (0.65 + 0.1 * k)); put(R, t0, x * (0.95 - 0.1 * k))
    pulse_t = np.arange(TURN + 0.4, min(total, ENDCARD + 0.2), 60 / 92 / 2)
    for i, t0 in enumerate(pulse_t):
        x = note(semi(3 if i % 4 < 2 else 7) * 2, 0.22, 0.010, a=0.005, r=0.2); put(L, t0, x); put(R, t0, x * 0.8)
    # end card: warm resolve + a soft chime
    if total > ENDCARD:
        for k, s in enumerate((-21, -9, -5, 3, 7)):
            x = note(semi(s), total - ENDCARD + 0.5, 0.026, a=0.6, r=2.2); put(L, ENDCARD, x); put(R, ENDCARD, x)
        for f, d in ((semi(19), 0), (semi(24), 0.09)):
            x = note(f, 2.4, 0.03, a=0.003, r=2.3); put(L, ENDCARD + 0.05 + d, x); put(R, ENDCARD + 0.05 + d, x)
    # ticks: short woody tock under each word that appears
    for t0 in TICKS:
        if t0 >= total: continue
        tt = np.arange(int(0.09 * SR)) / SR
        x = (np.sin(2 * np.pi * 820 * tt) * 0.6 + rng.normal(0, 0.25, len(tt))) * np.exp(-tt * 55) * 0.10
        put(L, t0, x); put(R, t0, x)
    fade = env(n, 0.0, 0.8); L *= fade; R *= fade
    return np.stack([L, R], 1)


if __name__ == "__main__":
    total, out = float(sys.argv[1]), sys.argv[2]
    a = build(total); a = a / max(1e-9, np.abs(a).max()) * 0.5
    with wave.open(out, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32767).astype(np.int16).tobytes())
    print("wrote", out, total)
