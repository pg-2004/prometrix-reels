"""Music bed for the Axiona "5 questions" reel (numpy, no paid music). Timings come from q5.py.
Upbeat D A Bm G groove at 100 bpm, a whoosh as each question comes in, a bright tick as each answer snaps in,
pops on the hook pill, the progress dots and the chips.
  python bed5.py <end> <out.wav>"""
import sys, wave
import numpy as np
import q5

SR = 48000; BEAT = 0.6


def env(n, a, r):
    e = np.ones(n); a = int(a * SR); r = int(r * SR)
    if a: e[:a] = np.linspace(0, 1, a)
    if r: e[-r:] *= np.linspace(1, 0, r)
    return e


def note(f, dur, amp, a=1.2, r=1.5):
    t = np.arange(int(dur * SR)) / SR
    w = sum(np.sin(2 * np.pi * f * h * t + h) / h ** 1.6 for h in (1, 2, 3, 4))
    return w * amp * env(len(t), a, r)


def build(total):
    n = int(total * SR); L = np.zeros(n); R = np.zeros(n); rng = np.random.default_rng(5)
    semi = lambda s: 220.0 * 2 ** (s / 12)
    def put(buf, t0, x):
        i = int(t0 * SR); j = min(len(buf), i + len(x))
        if 0 <= i < len(buf): buf[i:j] += x[:j - i]
    def both(t0, x, d=0.0): put(L, t0, x); put(R, t0 + d, x)
    def chord(t0, notes, d, amp, a=0.25, r=0.6):
        for k, s in enumerate(notes):
            x = note(semi(s), d, amp, a=a, r=r); put(L, t0, x * (0.6 + 0.1 * k)); put(R, t0, x * (0.95 - 0.1 * k))
    def kick(t0, amp):
        tt = np.arange(int(0.32 * SR)) / SR; f = 48 + 70 * np.exp(-tt * 30)
        both(t0, np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 9) * amp)
    def shaker(t0, amp):
        tt = np.arange(int(0.05 * SR)) / SR; both(t0, np.diff(np.concatenate([[0], rng.normal(0, 1, len(tt)) * np.exp(-tt * 90) * amp])), 0.003)
    def whoosh(t0, dur, amp):
        m = int(dur * SR); tt = np.arange(m) / SR; nz = np.convolve(rng.normal(0, 1, m), np.ones(14) / 14, "same")
        both(t0, nz * np.sin(np.pi * tt / tt[-1]) ** 2 * amp, 0.02)
    def tick(t0, amp, f=1500):
        tt = np.arange(int(0.07 * SR)) / SR
        both(t0, (np.sin(2 * np.pi * f * tt) * 0.5 + rng.normal(0, 0.3, len(tt))) * np.exp(-tt * 70) * amp, 0.004)
    def pop(t0, f, amp=0.05):
        tt = np.arange(int(0.16 * SR)) / SR; both(t0, np.sin(2 * np.pi * (f + 500 * np.exp(-tt * 40)) * tt) * np.exp(-tt * 24) * amp)

    prog = [(-19, -7, -3, 0), (-24, -12, -8, -5), (-22, -10, -7, -3), (-26, -14, -10, -7)]
    t0, i = 0.0, 0
    groove_end = min(total, q5.END_AT)
    while t0 < groove_end - 0.05:
        chord(t0, prog[i % 4], 4 * BEAT + 0.5, 0.013)
        for k in range(4): both(t0 + k * BEAT, note(semi(prog[i % 4][0] - 12), BEAT * 0.9, 0.024, a=0.01, r=0.25))
        t0 += 4 * BEAT; i += 1
    for tb in np.arange(0, groove_end - 0.05, BEAT): kick(tb, 0.085); shaker(tb + BEAT / 2, 0.022)
    for tb in np.arange(q5.END_AT + 1.6, total - 1.0, BEAT * 2): kick(tb, 0.05)
    kick(0.10, 0.18); whoosh(0.0, 0.5, 0.05)
    pop(q5.HOOK_PILL_AT, 760)
    for k in range(5): pop(1.05 + 0.08 * k, 600 + 60 * k, 0.025)
    for k, (qa, (_, _, kind)) in enumerate(zip(q5.Q_AT, q5.QS)):
        whoosh(qa - 0.25, 0.5, 0.06); pop(qa, 700, 0.035)
        ta = q5.A_AT[k] - 0.05; tick(ta, 0.07, 1700); both(ta, note(semi(14 + k), 0.8, 0.022, a=0.003, r=0.7), 0.01)
        if kind == "chips":
            for j in range(5): pop(ta + 0.45 + 0.12 * j, 820 + 50 * j, 0.03)
        if kind == "bar":
            m = int(2.6 * SR); tt = np.arange(m) / SR; both(ta + 0.4, np.sin(2 * np.pi * (500 + 300 * tt / tt[-1]) * tt) * 0.008 * np.sin(np.pi * tt / tt[-1]))
        if kind == "titles":
            for j in range(3): pop(ta + 0.5 + 0.25 * j, 700 + 80 * j, 0.035)
        if kind == "move":
            pop(ta + 0.4, 720, 0.035); whoosh(ta + 0.75, 0.55, 0.05); pop(ta + 1.3, 860, 0.035)
    # end card: riser, impact as the logo forms, star chime, warm chord under the close
    E = q5.END_AT
    m = int(0.8 * SR); tt = np.arange(m) / SR; nz = np.convolve(rng.normal(0, 1, m), np.ones(14) / 14, "same"); both(E - 0.65, nz * (tt / tt[-1]) ** 2.3 * 0.10, 0.02)
    kick(E + 0.1, 0.24); kick(E + 0.4, 0.08)
    chord(E, (-31, -19, -12, -7, -3, 0), total - E + 0.3, 0.020, a=0.5, r=2.5)
    for f, d, amp in ((semi(16), 0.0, 0.030), (semi(21), 0.08, 0.022), (semi(28), 0.16, 0.012)):
        both(E + 0.85 + d, note(f, 2.6, amp, a=0.003, r=2.5), 0.01)
    fade = env(n, 0.02, 1.4); L *= fade; R *= fade
    return np.stack([L, R], 1)


if __name__ == "__main__":
    end = float(sys.argv[1]); a = build(end); a = a / max(1e-9, np.abs(a).max()) * 0.5
    with wave.open(sys.argv[2], "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32767).astype(np.int16).tobytes())
    print("wrote", sys.argv[2], end)
