"""Sound bed for the Axiona DHA reel (numpy, no paid music).
  0 - B_AT       soft, hopeful pad (she dreams of the Gulf)
  B_AT - WASH    the pad turns minor, a low heartbeat pulse grows, a soft tick under every jargon word
  WASH           a rising swell into a soft whoosh as the words scatter
  LOGO -         warm major resolve, a chime on the star's twinkle
  python bed.py <seconds> <out.wav>"""
import sys, wave
import numpy as np
SR = 44100
B_AT, WASH, LOGO = 4.9, 14.30, 14.75
STAR = LOGO + 0.70
TICKS = [7.25, 8.41, 9.64, 10.05, 10.35, 10.62, 11.14, 11.50, 11.85, 12.15]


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
    n = int(total * SR); L = np.zeros(n); R = np.zeros(n); rng = np.random.default_rng(11)
    A = 220.0; semi = lambda s: A * 2 ** (s / 12)
    def chord(t0, notes, d, amp, a=1.0, r=1.3):
        for k, s in enumerate(notes):
            x = note(semi(s), d, amp, a=a, r=r); put(L, t0, x * (0.6 + 0.1 * k)); put(R, t0, x * (0.95 - 0.1 * k))
    # dream: D major add9, soft
    chord(0.0, (-19, -7, -3, 0, 4), B_AT + 0.9, 0.020, a=0.9, r=1.0)
    for i, t0 in enumerate(np.arange(0.6, B_AT, 0.75)):                 # gentle high pluck arpeggio
        x = note(semi((4, 9, 12, 16)[i % 4]) , 0.9, 0.007, a=0.004, r=0.85); put(L, t0, x); put(R, t0 + 0.012, x)
    # confusion: B minor -> G, darker; low heartbeat that grows
    chord(B_AT - 0.1, (-22, -10, -7, -3), 5.0, 0.019, a=1.2, r=1.5)
    chord(B_AT + 4.6, (-26, -14, -10, -7), WASH - B_AT - 4.2, 0.021, a=1.2, r=0.5)
    for t0 in np.arange(B_AT + 1.0, WASH - 0.1, 0.86):
        g = 0.4 + 0.6 * (t0 - B_AT) / (WASH - B_AT)
        for dt, amp in ((0, 1.0), (0.22, 0.6)):
            tt = np.arange(int(0.25 * SR)) / SR; x = np.sin(2 * np.pi * 55 * tt) * np.exp(-tt * 16) * 0.05 * g * amp
            put(L, t0 + dt, x); put(R, t0 + dt, x)
    for t0 in TICKS:                                                   # soft paper tick per word
        tt = np.arange(int(0.07 * SR)) / SR
        x = (np.sin(2 * np.pi * 1350 * tt) * 0.5 + rng.normal(0, 0.35, len(tt))) * np.exp(-tt * 70) * 0.055
        put(L, t0, x * 0.9); put(R, t0 + 0.004, x)
    # swell into the scatter, then a whoosh
    sw = int(0.9 * SR); tt = np.arange(sw) / SR; nz = rng.normal(0, 1, sw)
    nz = np.convolve(nz, np.ones(30) / 30, "same"); x = nz * (tt / tt[-1]) ** 2.2 * 0.10; put(L, WASH - 0.85, x); put(R, WASH - 0.85, x)
    wh = int(0.8 * SR); tt = np.arange(wh) / SR; nz = np.convolve(rng.normal(0, 1, wh), np.ones(12) / 12, "same")
    x = nz * np.exp(-tt * 5) * 0.12; put(L, WASH + 0.03, x); put(R, WASH + 0.05, x)
    # resolve: D major, warm and open, then a chime on the star
    chord(LOGO - 0.1, (-31, -19, -12, -7, -3, 0), total - LOGO + 0.5, 0.024, a=0.5, r=2.0)
    for f, d, amp in ((semi(16), 0.0, 0.030), (semi(21), 0.08, 0.022), (semi(28), 0.16, 0.012)):
        x = note(f, 2.6, amp, a=0.003, r=2.5); put(L, STAR + d, x); put(R, STAR + d + 0.01, x)
    fade = env(n, 0.05, 1.0); L *= fade; R *= fade
    return np.stack([L, R], 1)


if __name__ == "__main__":
    total, out = float(sys.argv[1]), sys.argv[2]
    a = build(total); a = a / max(1e-9, np.abs(a).max()) * 0.5
    with wave.open(out, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32767).astype(np.int16).tobytes())
    print("wrote", out, total)
