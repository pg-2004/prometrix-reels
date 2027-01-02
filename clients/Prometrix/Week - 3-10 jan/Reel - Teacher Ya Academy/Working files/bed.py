"""Sound bed for the VIDYA "Owner ya clerk?" opening sample (numpy, no paid music). Timings from pic.S (clip time) minus pic.T0.
Warm pad (A major) -> colder at night (A minor, the pain) -> lifts bright at the turn; a soft tick-tock clock through the pain that
races on the sting; a soft pop for each chip; a whoosh on the sweep; a chime when the VIDYA card lands; light hits on the hook words.
  python bed.py <out.wav>"""
import sys, wave
import numpy as np
import pic

SR = 48000
S = {k: pic.tA(v) for k, v in pic.S.items()}
HT = {k: v - pic.H0 for k, v in pic.HT.items()}


def env(n, a, r):
    e = np.ones(n); a = int(a * SR); r = int(r * SR)
    if a: e[:a] = np.linspace(0, 1, a)
    if r: e[-r:] *= np.linspace(1, 0, r)
    return e


def build(total):
    n = int(total * SR); L = np.zeros(n); R = np.zeros(n); rng = np.random.default_rng(5)
    def put(buf, t0, x):
        i = int(t0 * SR); j = min(len(buf), i + len(x))
        if 0 <= i < len(buf): buf[i:j] += x[:j - i]
    def both(t0, x, d=0.0, pan=0.0): put(L, t0, x * (1 - max(0, pan))); put(R, t0 + d, x * (1 + min(0, pan)))
    def pad(f, t0, dur, amp, a=1.2, r=1.2):
        t = np.arange(int(dur * SR)) / SR; ph = 2 * np.pi * f * t
        w = sum(np.sin(h * ph + 0.3 * h + 0.002 * f * np.sin(2 * np.pi * 0.3 * t)) / h ** 1.6 for h in range(1, 6))
        x = w * amp * env(len(t), a, r); put(L, t0, x); put(R, t0 + 0.009, x * 0.95)
    def tick(t0, amp, f):
        tt = np.arange(int(0.05 * SR)) / SR
        x = (np.sin(2 * np.pi * f * tt) + 0.5 * np.sin(2 * np.pi * f * 1.48 * tt) + rng.normal(0, 0.3, len(tt))) * np.exp(-tt * 120) * amp
        both(t0, x, 0.002)
    def pop(t0, amp, f=880):
        tt = np.arange(int(0.18 * SR)) / SR; ff = f * (1 + 0.5 * np.exp(-tt * 40))
        both(t0, np.sin(2 * np.pi * np.cumsum(ff) / SR) * np.exp(-tt * 28) * amp, 0.004)
    def hit(t0, amp, f0=60):
        tt = np.arange(int(1.2 * SR)) / SR; f = f0 + 50 * np.exp(-tt * 20)
        x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 4.5) + np.convolve(rng.normal(0, 1, len(tt)), np.ones(20) / 20, "same") * np.exp(-tt * 40) * 0.6
        both(t0, x * amp)
    def whoosh(t0, dur, amp):
        m = int(dur * SR); x = np.convolve(rng.normal(0, 1, m), np.ones(12) / 12, "same")
        e = np.sin(np.linspace(0, np.pi, m)) ** 2; k = np.linspace(-1, 1, m)
        put(L, t0, x * e * amp * (1 - 0.6 * k)); put(R, t0, x * e * amp * (1 + 0.6 * k))
    def chime(t0, amp, base=880.0):
        for k, (m, d) in enumerate(((1, 0.0), (1.25, 0.06), (1.5, 0.12), (2, 0.2))):
            tt = np.arange(int(2.2 * SR)) / SR
            both(t0 + d, np.sin(2 * np.pi * base * m * tt) * np.exp(-tt * 2.6) * amp / (1 + 0.5 * k), 0.01, pan=0.25 * (-1) ** k)

    A = 110.0
    night_in, night_out, turn = S["roll"], 14.2, S["vidya"] - 0.5
    for f, amp in ((A, 0.05), (A * 1.5, 0.03), (A * 2, 0.02)):                       # A, E, A: holds the whole way
        pad(f, 0, total + 0.3, amp, a=1.0)
    pad(A * 2.52, 0, night_in + 0.8, 0.016, a=1.0, r=0.8)                              # C# (major) by day
    pad(A * 2.38, night_in, night_out - night_in + 0.6, 0.016, a=0.8, r=0.6)           # C (minor) at night
    pad(A * 2.52, turn, total - turn + 0.3, 0.02, a=0.6)                               # major again, brighter
    pad(A * 3, turn + 0.3, total - turn, 0.012, a=1.0)
    hit(HT["teacher"] - 0.16, 0.22); hit(HT["academy"] - 0.16, 0.26, 52)
    t = night_in; k = 0                                                                # tick-tock through the pain
    while t < S["sting_end"]:
        tick(t, 0.05 if k % 2 == 0 else 0.035, 2600 if k % 2 == 0 else 2050)
        t += 0.5 if t < S["sting"] else 0.22; k += 1
    for key in ("roll", "parents", "paper"): pop(S[key] - 0.02, 0.10, 760 if key != "paper" else 620)
    whoosh(pic.tA(14.45), 0.8, 0.05)
    chime(S["vidya"] - 0.2, 0.05); hit(S["vidya"] - 0.55, 0.14, 48)
    out = np.stack([L, R], 1); out *= env(n, 0.05, 1.0)[:, None]
    return out / max(1e-9, np.abs(out).max()) * 0.6


if __name__ == "__main__":
    x = build(pic.DUR)
    with wave.open(sys.argv[1], "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype(np.int16).tobytes())
    print("bed", sys.argv[1], pic.DUR)
