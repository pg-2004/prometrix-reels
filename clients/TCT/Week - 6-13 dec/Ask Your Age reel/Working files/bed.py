"""Sound bed for the TCT "Ask Your Age" reel (numpy, no paid music): soft marimba-like plucks in F major under the voice,
plus the card's sounds — a little tick on each number roll, a rubber-stamp thud, a paper flip on each page flip,
a pen tick on each checkbox and a soft pop as each column head appears.
  python bed.py <seconds> <out.wav>"""
import sys, wave
import numpy as np
sys.path.insert(0, __file__.rsplit("\\", 1)[0].rsplit("/", 1)[0])
import pic

SR = 44100; BEAT = 60 / 98


def env(n, a, r):
    e = np.ones(n); a = int(a * SR); r = int(r * SR)
    if a: e[:a] = np.linspace(0, 1, a)
    if r: e[-r:] *= np.linspace(1, 0, r)
    return e


def pluck(f, dur, amp):
    t = np.arange(int(dur * SR)) / SR
    w = np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * 4 * f * t) * np.exp(-t * 30) + 0.12 * np.sin(2 * np.pi * 2 * f * t)
    return w * np.exp(-t * 5.5) * amp * env(len(t), 0.004, 0.05)


def build(total):
    n = int(total * SR); L = np.zeros(n); R = np.zeros(n); rng = np.random.default_rng(3)
    semi = lambda s: 261.63 * 2 ** (s / 12)            # 0 = middle C
    def put(t0, x, pan=0.0):
        i = int(t0 * SR); j = min(n, i + len(x))
        if 0 <= i < n: L[i:j] += x[:j - i] * (1 - pan); R[i:j] += x[:j - i] * (1 + pan)
    def noise(d, smooth):
        m = int(d * SR); return np.convolve(rng.normal(0, 1, m), np.ones(smooth) / smooth, "same")
    def flip(t0):                                       # a paper page flip: two quick filtered-noise swishes
        for k, (d, a) in enumerate(((0.16, 0.10), (0.10, 0.06))):
            x = noise(d, 5); tt = np.arange(len(x)) / SR; put(t0 + k * 0.17, x * np.sin(np.pi * tt / d) ** 2 * a, 0.15 - 0.3 * k)
    def pen(t0, amp=0.05):                              # a pen tick
        tt = np.arange(int(0.05 * SR)) / SR
        put(t0, (np.sin(2 * np.pi * 2400 * tt) * 0.4 + rng.normal(0, 1, len(tt)) * 0.6) * np.exp(-tt * 140) * amp)
        put(t0 + 0.07, np.sin(2 * np.pi * 3100 * tt) * np.exp(-tt * 160) * amp * 0.6)
    def pop(t0, f, amp=0.05):
        tt = np.arange(int(0.18 * SR)) / SR; put(t0, np.sin(2 * np.pi * (f + 500 * np.exp(-tt * 40)) * tt) * np.exp(-tt * 22) * amp)

    # music: F - Am - Dm - Bb, gentle eighth-note plucks, soft bass on 1 and 3
    prog = [(5, 9, 12, 16), (9, 12, 16, 21), (2, 5, 9, 14), (-2, 2, 5, 10)]
    start = 0.15; bar = 4 * BEAT; i = 0; t0 = start
    while t0 < total:
        ch = prog[i % 4]
        for k in range(8):
            tb = t0 + k * BEAT / 2
            if tb >= total: break
            note = ch[(0, 2, 1, 3, 2, 1, 3, 2)[k]] + 12
            put(tb, pluck(semi(note), 0.9, 0.020 if k % 2 == 0 else 0.013), 0.25 if k % 2 else -0.25)
        for k in (0, 2):
            tb = t0 + k * BEAT
            if tb < total: put(tb, pluck(semi(ch[0] - 12), 1.4, 0.05))
        t0 += bar; i += 1
    # the card's sounds
    for t, _ in pic.HOOK_NUMS[1:]: pen(t, 0.04); pop(t + 0.02, 520, 0.03)
    tt = np.arange(int(0.35 * SR)) / SR                 # rubber stamp: a low thump + a paper slap
    put(pic.STAMP_AT, np.sin(2 * np.pi * (70 + 90 * np.exp(-tt * 30)) * tt) * np.exp(-tt * 14) * 0.22)
    x = noise(0.08, 3); put(pic.STAMP_AT, x * np.exp(-np.arange(len(x)) / SR * 50) * 0.12)
    flips = [pic.AT["intro"]] + [pic.AT[k] for k in pic.DECADES] + [pic.AT["share"]]
    for t in flips:
        if t < total: flip(t)
    pop(pic.AT["intro"] + pic.INTRO_POPS[0], 660, 0.045); pop(pic.AT["intro"] + pic.INTRO_POPS[1], 780, 0.045)
    for k, D in pic.DECADES.items():
        for col in ("eyes", "teeth"):
            for tk in D[f"{col}_ticks"]:
                t = pic.AT[k] + tk
                if t < total: pen(t)
    if total > pic.AT["end"]:                          # end card: a soft bright chime as the logo lands
        for f, dl, amp in ((semi(17), 0.15, 0.05), (semi(24), 0.25, 0.035), (semi(29), 0.35, 0.02)):
            put(pic.AT["end"] + dl, pluck(f, 2.5, amp))
    fade = env(n, 0.02, 1.0); L *= fade; R *= fade
    return np.stack([L, R], 1)


if __name__ == "__main__":
    total, out = float(sys.argv[1]), sys.argv[2]
    a = build(total); a = a / max(1e-9, np.abs(a).max()) * 0.5
    with wave.open(out, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32767).astype(np.int16).tobytes())
    print("wrote", out, total)
