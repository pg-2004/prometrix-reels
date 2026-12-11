"""Sound bed for the Andaaz E-Metro restaurant reel (numpy, no paid music).
  0 - card      a light, busy pluck under the owner's list (kept low: her line is the hook)
  card          a whoosh on the wipe, a kick + bright chord as the card lands, rising ticks as 180 counts up, a ding on "+km"
  day           an upbeat groove (E - B - C#m - A), kick + shaker + bass; a whoosh on every wipe
  python bed.py <seconds> <out.wav>"""
import sys, wave
import numpy as np
sys.path.insert(0, __file__.rsplit("\\", 1)[0].rsplit("/", 1)[0])
import pic

SR = 44100; BEAT = 60 / 104
SH = {s[0]: s for s in pic.SHOTS}
CARD = SH["card"][1]; DAY = SH["cR1"][1]
WIPES = sorted({s[1] - pic.WIPE for s in pic.SHOTS if s[0] in pic.CARDS} | {s[2] - pic.WIPE for s in pic.SHOTS[:-1] if s[0] in pic.CARDS}
               | {s[1] - 0.12 for i, s in enumerate(pic.SHOTS) if s[0].startswith("cR") and s[1] > DAY and pic.SHOTS[i - 1][0] != s[0]})   # a light whoosh on each run cut
BIG = 1e9
NIGHT = SH["cN"][1] if "cN" in SH else BIG; SPEC = SH["spec"][1] if "spec" in SH else BIG
ASK = SH["cJ"][1] if "cJ" in SH else BIG; END = SH["end"][1] if "end" in SH else BIG


def level(t):
    """groove level: full by day, near silent at night, back for the specs, soft under the friend's question"""
    if NIGHT - 0.2 <= t < SPEC: return 0.0
    if ASK <= t < NIGHT: return 0.35                                 # soft under the closing-time joke
    if t >= END: return 0.6
    return 1.0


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
    n = int(total * SR); L = np.zeros(n); R = np.zeros(n); rng = np.random.default_rng(5)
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
    # hook: soft curious plucks, B major-ish, low
    for i, t0 in enumerate(np.arange(0.15, CARD - 0.3, BEAT / 2)):
        put(t0, note(semi((14, 19, 21, 19)[i % 4]), 0.5, 0.006, a=0.003, r=0.45), 0.2)
    for w in WIPES: whoosh(w - 0.05)
    # card: lands with a kick + bright E major, count-up ticks, a ding on "+ km"
    kick(CARD, 0.22); chord(CARD, (-17, -5, -1, 2, 7), 2.6, 0.018, a=0.01, r=2.2)
    ts = pic.NUM_AT + (pic.NUM_END - pic.NUM_AT) * (1 - (1 - np.linspace(0, 1, 14)) ** 1.6)   # ticks speed up, then settle
    for k, t0 in enumerate(ts):
        tt = np.arange(int(0.04 * SR)) / SR; put(t0, np.sin(2 * np.pi * (1500 + 40 * k) * tt) * np.exp(-tt * 120) * 0.04)
    for f, d, amp in ((semi(19), 0.0, 0.03), (semi(26), 0.07, 0.022), (semi(31), 0.14, 0.012)):
        put(pic.NUM_END + d, note(f, 1.6, amp, a=0.002, r=1.5))
    # groove from the card's second beat to the end
    prog = [(-17, -5, -1, 2), (-22, -10, -6, -3), (-20, -8, -5, -1), (-24, -12, -8, -5)]   # E B C#m A
    bar = 4 * BEAT; t0 = CARD + 2 * BEAT; i = 0
    while t0 < total:
        g = max(level(t0), 0.45)                                        # the chords stay as a soft pad at night
        chord(t0, prog[i % 4], bar + 0.3, (0.012 if t0 < DAY else 0.014) * g, a=0.15, r=0.5)
        for k in range(4):
            tb = t0 + k * BEAT
            if tb < total and level(tb): put(tb, note(semi(prog[i % 4][0] - 12), BEAT * 0.85, 0.028 * level(tb), a=0.01, r=0.2))
        t0 += bar; i += 1
    for tb in np.arange(CARD + 2 * BEAT, total, BEAT):
        if level(tb): kick(tb, (0.08 if tb < DAY else 0.10) * level(tb)); shaker(tb + BEAT / 2, 0.03 * level(tb))
    # night: crickets come from the clip; a soft high bell as the charger light comes on
    if total > NIGHT:
        for f, d, amp in ((semi(24), 0.0, 0.016), (semi(31), 0.12, 0.010)): put(NIGHT + 2.1 + d, note(f, 1.8, amp, a=0.003, r=1.7))
    # specs: a kick + pluck on each fact
    for t0, *_ in pic.FACTS:
        if t0 < total: kick(t0, 0.16); put(t0 + 0.02, note(semi(19), 0.9, 0.026, a=0.002, r=0.85))
    # end card: riser, impact, bright resolve with a chime as the logo lands
    if total > END:
        m = int(0.7 * SR); tt = np.arange(m) / SR; nz = np.convolve(rng.normal(0, 1, m), np.ones(25) / 25, "same")
        put(END - 0.7, nz * (tt / tt[-1]) ** 2.4 * 0.08); kick(END, 0.22)
        chord(END, (-29, -17, -10, -5, -1, 2), total - END + 0.3, 0.02, a=0.2, r=2.5)
        for f, d, amp in ((semi(19), 0.3, 0.028), (semi(26), 0.38, 0.02), (semi(31), 0.46, 0.011)): put(END + d, note(f, 2.4, amp, a=0.003, r=2.3))
    fade = env(n, 0.02, 1.2); L *= fade; R *= fade
    return np.stack([L, R], 1)


if __name__ == "__main__":
    total, out = float(sys.argv[1]), sys.argv[2]
    a = build(total); a = a / max(1e-9, np.abs(a).max()) * 0.5
    with wave.open(out, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32767).astype(np.int16).tobytes())
    print("wrote", out, total)
