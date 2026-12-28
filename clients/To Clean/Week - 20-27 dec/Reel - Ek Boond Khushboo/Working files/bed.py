"""Sound bed v2 for ToClean reel 3 (essential oil in every bottle), made in numpy (no paid music).
Calm and spa-like: soft felt piano, a warm pad, a room reverb, no drums. Each drop is a real-sounding liquid "bloop"
(a small bubble whose pitch rises as it closes, the way a drop into liquid sounds), not a chime. v1 (plucked groove + glassy plink) is bed_v1.py.
  python bed.py <seconds> <out.wav>
  0 - 3 s     the hook: the pad swells in, two piano notes; a bloop as the drop lets go
  3.34 s      the drop opens into light: a deeper bloop, a soft piano chord and a shimmer
  4.72 s on   slow felt-piano chords, Dmaj9 - Bm7 - Gmaj7 - A6sus; a soft air swish on each slide, a bloop on each drop"""
import sys, wave
import numpy as np
SR = 44100; B = 60 / 72                                                                     # 72 bpm
VOICE = [(0.05, 2.83), (3.10, 4.86), (5.0, 7.61), (7.75, 9.45), (9.66, 10.84), (11.61, 14.95), (15.50, 20.23)]            # the music dips under these
SLIDES = [4.72, 5.45, 6.17, 7.45, 9.40, 11.40]
DROPS = [5.04, 5.74, 6.50, 7.86, 8.16, 8.46, 8.76, 9.80]                                    # as in pic.py
HOOK_DROP, BURST, GROOVE = 2.72, 3.34, 4.72
GROUP_RISE, GROUP_HIT, END_CARD = 11.45, 13.25, 15.30                                    # the line-up, its drop, the end card (pic.py / tl.py)
rng = np.random.default_rng(5)
def hz(m): return 440 * 2 ** ((m - 69) / 12)
def tt(d): return np.arange(int(d * SR)) / SR


def piano(m, d, a):
    """A soft felt-piano note: slightly stretched harmonics, upper ones fading faster, a gentle hammer."""
    x = tt(d); f = hz(m); o = np.zeros_like(x)
    for k, amp in enumerate((1.0, 0.42, 0.20, 0.10, 0.05, 0.025), 1):
        fk = f * k * (1 + 0.0004 * k * k); o += amp * np.sin(2 * np.pi * fk * x + rng.uniform(0, 6)) * np.exp(-x * (1.1 + 1.6 * k) * (0.6 + f / 900))
    o *= np.minimum(1, x / 0.012) * np.minimum(1, (d - x) / 0.3)
    thump = np.convolve(rng.normal(0, 1, int(0.02 * SR)), np.ones(25) / 25, "same") * np.exp(-tt(0.02) * 200) * 0.15; o[:len(thump)] += thump
    return o * a


def pad(ms, d, a):
    x = tt(d); env = np.minimum(1, x / 1.2) * np.minimum(1, (d - x) / 1.0); o = np.zeros_like(x)
    for m in ms:
        for det in (-0.07, 0.0, 0.07):                                                      # three slightly detuned voices, soft triangle-ish
            ph = 2 * np.pi * hz(m + det) * x; o += (np.sin(ph) + 0.12 * np.sin(3 * ph)) * (1 + 0.15 * np.sin(2 * np.pi * 0.3 * x + m))
    return o * env * a / (3 * len(ms))


def bloop(f0=780, a=0.22, size=1.0):
    """A drop into liquid: a soft tick, then a bubble ringing at f0 whose pitch climbs as it closes, and a little low body."""
    d = 0.16 * size; x = tt(d); f = f0 * (1 + 1.6 * (x / d) ** 1.4)
    o = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-x * 38 / size) * np.minimum(1, x / 0.002)
    tick = rng.normal(0, 1, int(0.004 * SR)) * np.exp(-tt(0.004) * 900) * 0.35; o[:len(tick)] += tick
    body = np.sin(2 * np.pi * 150 * x) * np.exp(-x * 45) * 0.35
    return (o + body) * a


def reverb(sig, secs=1.8, mix=0.28):
    n = int(secs * SR); ir = rng.normal(0, 1, n) * np.exp(-np.arange(n) / SR * 3.2); ir = np.convolve(ir, np.ones(6) / 6, "same"); ir /= np.sqrt((ir ** 2).sum())
    L = len(sig) + n; N = 1 << (L - 1).bit_length(); wet = np.fft.irfft(np.fft.rfft(sig, N) * np.fft.rfft(ir, N), N)[:len(sig)]
    return sig * (1 - mix) + wet * mix * 1.6


def build(total):
    n = int(total * SR); mus = np.zeros((n, 2)); fx = np.zeros((n, 2))
    def put(buf, at, x, pan=0.0):
        i = int(at * SR); j = min(n, i + len(x))
        if 0 <= i < n: buf[i:j, 0] += x[:j - i] * (1 - pan); buf[i:j, 1] += x[:j - i] * (1 + pan)
    # the hook: the pad swells in on D, two high piano notes
    put(mus, 0.0, pad((50, 57, 62, 66), 4.2, 0.10))
    for at, m in ((0.45, 78), (1.55, 81), (2.35, 76)): put(mus, at, piano(m, 2.2, 0.10), 0.2)
    # the drop opens into light: a soft chord and a high shimmer
    for k, m in enumerate((50, 57, 64, 66, 69, 73)): put(mus, BURST + 0.03 * k, piano(m, 2.6, 0.07), 0.1 * (k - 2.5))
    x = tt(1.6); sh = sum(np.sin(2 * np.pi * hz(m) * x) for m in (86, 90, 93)) * np.exp(-x * 2.2) * np.minimum(1, x / 0.15) * 0.018; put(mus, BURST, sh, 0.3)
    # slow chords: left hand low, right hand a broken chord
    prog = [((38, 50), (64, 66, 69, 73)), ((35, 47), (62, 66, 69, 73)), ((31, 43), (62, 66, 71, 74)), ((33, 45), (64, 66, 69, 71))]
    at, i = GROOVE, 0
    while at < total:
        lh, rh = prog[i % 4]
        for m in lh: put(mus, at, piano(m, 3.4, 0.075))
        for o, m in zip((0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0), (rh[0], rh[1], rh[2], rh[3], rh[2], rh[1], rh[2])):
            if at + o * B < total: put(mus, at + o * B, piano(m, 1.8, 0.055), 0.25 * ((o * 2) % 3 - 1))
        put(mus, at, pad(tuple(m - 12 for m in rh[:3]), 4 * B + 0.6, 0.06))
        at += 4 * B; i += 1
    # sound effects: the drops and the slides
    put(fx, HOOK_DROP, bloop(700, 0.16, 1.2))
    put(fx, BURST, bloop(420, 0.26, 1.6))
    for k, d in enumerate(DROPS): put(fx, d, bloop((760, 820, 700, 860, 900, 940, 980, 680)[k], 0.20), 0.1 * ((k % 3) - 1))
    for s in SLIDES:
        x = tt(0.35); z = np.convolve(rng.normal(0, 1, len(x)), np.ones(30) / 30, "same"); put(fx, s - 0.06, z * np.sin(np.pi * x / 0.35) ** 2 * 0.03, 0.25)
    if total > 12:
        x = tt(0.9); z = np.convolve(rng.normal(0, 1, len(x)), np.ones(40) / 40, "same"); put(fx, GROUP_RISE, z * np.sin(np.pi * x / 0.9) ** 2 * 0.035)   # the bottles rise: a soft air swell
        put(fx, GROUP_HIT, bloop(400, 0.26, 1.7))                                             # the last drop, onto every bottle
        x = tt(2.0); sh = sum(np.sin(2 * np.pi * hz(m) * x) for m in (86, 90, 93, 97)) * np.exp(-x * 1.6) * np.minimum(1, x / 0.2) * 0.016; put(mus, GROUP_HIT + 0.05, sh, -0.3)
        for k, m in enumerate((50, 57, 62, 66, 69, 76)): put(mus, END_CARD + 0.04 * k, piano(m, 3.0, 0.07), 0.1 * (k - 2.5))   # the end card: an open D chord
        put(mus, END_CARD, sh * 0.9, 0.3)
    mus = np.stack([reverb(mus[:, 0]), reverb(mus[:, 1])], 1); fx = np.stack([reverb(fx[:, 0], 1.2, 0.18), reverb(fx[:, 1], 1.2, 0.18)], 1)
    g = np.ones(n)                                                                            # the music dips under the voice; the drops don't
    for a, z in VOICE: g[int(max(0, a - 0.05) * SR):int((z + 0.05) * SR)] = 0.6
    k = int(0.14 * SR); g = np.convolve(np.r_[np.full(k, g[0]), g, np.full(k, g[-1])], np.ones(k) / k, "same")[k:-k]
    out = mus * g[:, None] + fx
    e = np.ones(n); f = int(0.5 * SR); e[-f:] = np.linspace(1, 0, f) ** 1.5; return out * e[:, None]


if __name__ == "__main__":
    a = build(float(sys.argv[1])); a = np.tanh(a * 1.4); a = a / np.abs(a).max() * 0.6
    with wave.open(sys.argv[2], "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32767).astype(np.int16).tobytes())
    print("wrote", sys.argv[2])
