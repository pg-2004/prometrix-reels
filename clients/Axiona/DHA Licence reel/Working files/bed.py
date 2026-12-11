"""Sound bed for the Axiona DHA reel (numpy, no paid music).
  0 - B_AT       soft, hopeful pad (she dreams of the Gulf)
  B_AT - WASH    the pad turns minor, a low heartbeat pulse grows, a soft tick under every jargon word
  WASH           a rising swell into a soft whoosh as the words scatter
  LOGO -         warm major resolve, a chime on the star's twinkle
  python bed.py <seconds> <out.wav>"""
import sys, wave
import numpy as np
SR = 44100
B_AT, WASH, LOGO = 3.75, 11.90, 12.35          # Ishan (v3) timing; Irina v2 is bed_irina_v2.py
BEAT = 0.6                                       # 100 bpm
STAR = LOGO + 0.70
TICKS = [5.65, 6.68, 7.50, 7.95, 8.20, 8.42, 8.62, 8.98, 9.22, 9.46]
# the rest of the reel (full.py timing)
SKY, RAIL, CM, HOME, WALK, CARD = 14.90, 20.50, 32.40, 36.30, 39.00, 43.00
STEP_ON = [25.90, 27.35, 28.58, 30.88]; GOAL_ON = 31.75; BUZZ = HOME + 0.30


def full_rest(L, R, total, chord, kick, put, note, semi, rng):
    """upbeat groove from the skyline to the end card: D - A - Bm - G, kick + off-beat shaker + bass, cues on the graphics"""
    prog = [(-19, -7, -3, 0), (-24, -12, -8, -5), (-22, -10, -7, -3), (-26, -14, -10, -7)]   # D A Bm G
    bar = 4 * BEAT; t0 = SKY; i = 0
    while t0 < CARD - 0.05:
        d = min(bar, CARD - t0)
        chord(t0, prog[i % 4], d + 0.5, 0.016, a=0.25, r=0.6)
        root = prog[i % 4][0]
        for k in range(4):                                             # bass on every beat
            tb = t0 + k * BEAT
            if tb < CARD - 0.05: x = note(semi(root - 12), BEAT * 0.9, 0.030, a=0.01, r=0.25); put(L, tb, x); put(R, tb, x)
        t0 += bar; i += 1
    for tb in np.arange(SKY, CARD - 0.05, BEAT):
        quiet = 0.6 if RAIL <= tb < CM else 1.0                          # lighter under the explainer graphic
        kick(tb, 0.09 * quiet)
        tt = np.arange(int(0.05 * SR)) / SR; x = np.diff(np.concatenate([[0], rng.normal(0, 1, len(tt)) * np.exp(-tt * 90) * 0.03 * quiet]))
        put(L, tb + BEAT / 2, x); put(R, tb + BEAT / 2 + 0.003, x)
    for k, ts in enumerate(STEP_ON):                                   # rising pluck per lit step
        x = note(semi(9 + 3 * k), 0.9, 0.028, a=0.003, r=0.8); put(L, ts, x); put(R, ts + 0.01, x)
    for f, d, amp in ((semi(21), 0.0, 0.032), (semi(26), 0.07, 0.024), (semi(33), 0.14, 0.014)):   # goal chime
        x = note(f, 2.2, amp, a=0.003, r=2.1); put(L, GOAL_ON + d, x); put(R, GOAL_ON + d + 0.01, x)
    for f, d in ((semi(19), 0.0), (semi(26), 0.12)):                   # notification ding
        x = note(f, 0.7, 0.030, a=0.002, r=0.65); put(L, BUZZ + 0.08 + d, x); put(R, BUZZ + 0.08 + d, x)
    sw = int(0.8 * SR); tt = np.arange(sw) / SR; nz = np.convolve(rng.normal(0, 1, sw), np.ones(25) / 25, "same")
    x = nz * (tt / tt[-1]) ** 2.4 * 0.09; put(L, CARD - 0.8, x); put(R, CARD - 0.8, x)       # riser into the end card
    kick(CARD, 0.20)
    chord(CARD, (-31, -19, -12, -7, -3, 0, 4), total - CARD + 0.5, 0.024, a=0.3, r=2.5)
    for f, d, amp in ((semi(16), 0.0, 0.028), (semi(21), 0.08, 0.02), (semi(28), 0.16, 0.011)):
        x = note(f, 2.6, amp, a=0.003, r=2.5); put(L, CARD + 0.5 + d, x); put(R, CARD + 0.5 + d + 0.01, x)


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
    for i, t0 in enumerate(np.arange(0.3, B_AT, BEAT / 2)):                 # gentle high pluck arpeggio
        x = note(semi((4, 9, 12, 16)[i % 4]) , 0.9, 0.007, a=0.004, r=0.85); put(L, t0, x); put(R, t0 + 0.012, x)
    # confusion: B minor -> G, darker; low heartbeat that grows
    chord(B_AT - 0.1, (-22, -10, -7, -3), 5.0, 0.019, a=1.2, r=1.5)
    chord(B_AT + 4.6, (-26, -14, -10, -7), WASH - B_AT - 4.2, 0.021, a=1.2, r=0.5)
    def kick(t0, amp):
        tt = np.arange(int(0.32 * SR)) / SR; f = 48 + 70 * np.exp(-tt * 30)
        x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 9) * amp; put(L, t0, x); put(R, t0, x)
    for t0 in np.arange(0.3, B_AT - 0.05, BEAT): kick(t0, 0.10)          # light drive under the hook
    for i, t0 in enumerate(np.arange(0.3 + BEAT / 2, B_AT, BEAT)):      # off-beat shaker
        tt = np.arange(int(0.05 * SR)) / SR; x = rng.normal(0, 1, len(tt)) * np.exp(-tt * 90) * 0.025
        x = np.diff(np.concatenate([[0], x])); put(L, t0, x); put(R, t0 + 0.003, x)
    for t0 in np.arange(B_AT + 0.6, WASH - 0.1, BEAT):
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
    kick(LOGO - 0.05, 0.22); kick(LOGO + 0.25, 0.08)                   # impact as the logo lands
    # resolve: D major, warm and open, then a chime on the star
    chord(LOGO - 0.1, (-31, -19, -12, -7, -3, 0), (SKY - LOGO + 0.9) if total > SKY else total - LOGO + 0.5, 0.024, a=0.5, r=2.0 if total <= SKY else 0.9)
    for f, d, amp in ((semi(16), 0.0, 0.030), (semi(21), 0.08, 0.022), (semi(28), 0.16, 0.012)):
        x = note(f, 2.6, amp, a=0.003, r=2.5); put(L, STAR + d, x); put(R, STAR + d + 0.01, x)
    if total > SKY: full_rest(L, R, total, chord, kick, put, note, semi, rng)
    fade = env(n, 0.05, 1.0); L *= fade; R *= fade
    return np.stack([L, R], 1)


if __name__ == "__main__":
    total, out = float(sys.argv[1]), sys.argv[2]
    a = build(total); a = a / max(1e-9, np.abs(a).max()) * 0.5
    with wave.open(out, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32767).astype(np.int16).tobytes())
    print("wrote", out, total)
