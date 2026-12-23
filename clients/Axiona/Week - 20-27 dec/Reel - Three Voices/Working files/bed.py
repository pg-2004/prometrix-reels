"""Sound bed for the Axiona Consultancy "Workforce Partner" reel (numpy, no paid music). Timings come from pic.py.
Royal and minimal: a warm low string-like drone in D minor, precise clock ticks that slow and STOP at the shudder (a metal clunk and
a deep boom), then near silence with the drone; a soft low timpani hit plus a gold shimmer on each pain word.
  python bed.py <end> <out.wav>"""
import sys, wave
import numpy as np
import pic

SR = 48000


def env(n, a, r):
    e = np.ones(n); a = int(a * SR); r = int(r * SR)
    if a: e[:a] = np.linspace(0, 1, a)
    if r: e[-r:] *= np.linspace(1, 0, r)
    return e


def build(total):
    n = int(total * SR); L = np.zeros(n); R = np.zeros(n); rng = np.random.default_rng(11)
    def put(buf, t0, x):
        i = int(t0 * SR); j = min(len(buf), i + len(x))
        if 0 <= i < len(buf): buf[i:j] += x[:j - i]
    def both(t0, x, d=0.0, pan=0.0): put(L, t0, x * (1 - max(0, pan))); put(R, t0 + d, x * (1 + min(0, pan)))
    def string(f, dur, amp, a=1.5, r=2.0, vib=4.8):
        t = np.arange(int(dur * SR)) / SR; ph = 2 * np.pi * f * t + 0.004 * np.sin(2 * np.pi * vib * t) * f
        w = sum(np.sin(h * ph + h) / h ** 1.3 for h in range(1, 7))
        return w * amp * env(len(t), a, r)
    def tick(t0, amp, f=3200, pan=0.0):
        tt = np.arange(int(0.045 * SR)) / SR
        x = (np.sin(2 * np.pi * f * tt) + 0.6 * np.sin(2 * np.pi * f * 1.51 * tt) + rng.normal(0, 0.4, len(tt))) * np.exp(-tt * 140) * amp
        both(t0, x, 0.003, pan)
    def boom(t0, amp, f0=55, dec=3.0):
        tt = np.arange(int(2.5 * SR)) / SR; f = f0 + 40 * np.exp(-tt * 18)
        both(t0, np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * dec) * amp)
    def clunk(t0, amp):
        tt = np.arange(int(0.35 * SR)) / SR
        x = sum(np.sin(2 * np.pi * f * tt) * np.exp(-tt * d) for f, d in ((420, 18), (1130, 30), (2470, 45))) / 3
        x += np.convolve(rng.normal(0, 1, len(tt)), np.ones(8) / 8, "same") * np.exp(-tt * 60) * 0.8
        both(t0, x * amp, 0.004)
    def timpani(t0, amp, f=73.4):
        tt = np.arange(int(1.8 * SR)) / SR; ff = f * (1 + 0.06 * np.exp(-tt * 12))
        x = np.sin(2 * np.pi * np.cumsum(ff) / SR) + 0.35 * np.sin(2 * np.pi * np.cumsum(ff * 1.5) / SR)
        x += np.convolve(rng.normal(0, 1, len(tt)), np.ones(30) / 30, "same") * np.exp(-tt * 25) * 1.5
        both(t0, x * np.exp(-tt * 2.6) * amp)
    def shimmer(t0, amp, base=1174.7):
        for k, (m, d) in enumerate(((1, 0.0), (1.5, 0.05), (2, 0.1), (3, 0.16))):
            tt = np.arange(int(1.6 * SR)) / SR
            both(t0 + d, np.sin(2 * np.pi * base * m * tt) * np.exp(-tt * 3.2) * amp / (1 + k * 0.6), 0.012, pan=0.3 * (-1) ** k)

    D = 73.42                                                     # D2
    # drone: D minor (D, A, F, D) swelling in; it dips at the stop, then holds lower and darker
    turn = getattr(pic, "TURN_AT", total + 1)            # the minor third lifts to major when she says the fix
    for f, amp in ((D, 0.050), (D * 1.5, 0.030), (D * 2, 0.022)):
        x = string(f, total + 0.5, amp, a=2.5, r=1.2); put(L, 0, x * 0.95); put(R, 0.007, x)
    x = string(D * 2.378, min(total, turn + 0.8) + 0.3, 0.018, a=2.5, r=1.0); put(L, 0, x * 0.95); put(R, 0.007, x)
    if turn < total:
        x = string(D * 2.52, total - turn + 0.5, 0.020, a=1.2, r=1.2); put(L, turn, x * 0.95); put(R, turn + 0.007, x)
        x = string(D * 3, total - turn + 0.5, 0.010, a=2.0, r=1.2); put(L, turn + 0.4, x); put(R, turn + 0.41, x * 0.9)
    # ticks: steady, slowing slightly into the shudder, then nothing
    stop = pic.SLOW_END
    t, k, gap = 0.12, 0, 0.42
    while t < stop:
        tick(t, 0.11 if k % 2 == 0 else 0.08, 3200 if k % 2 == 0 else 2700, pan=0.25 * (-1) ** k)
        t += gap * (1 + 0.5 * max(0, (t - (stop - 1.2)) / 1.2)); k += 1
    clunk(stop + 0.02, 0.32); boom(stop + 0.05, 0.42)
    # after the stop: a soft breath of noise (dust) and the drone carries
    m = int(1.6 * SR); tt = np.arange(m) / SR
    both(stop + 0.3, np.convolve(rng.normal(0, 1, m), np.ones(40) / 40, "same") * np.sin(np.pi * tt / tt[-1]) ** 2 * 0.05, 0.02)
    for i, a in enumerate(pic.PAIN_AT):
        timpani(a - 0.16, 0.16 + 0.02 * i); shimmer(a - 0.10, 0.016)     # just ahead of the word, soft: a hit on the word masked "Staff"
    for i, a in enumerate(getattr(pic, "SERVICE_AT", [])):          # a soft gold shimmer just ahead of each service
        shimmer(a - 0.12, 0.012, base=1174.7 * (1, 1.122, 1.26, 1.335, 1.498, 1.682)[i])
    e = getattr(pic, "END_AT", None)
    if e is not None and e < total:                                  # riser into the end card, low hit + chime as the logo lands
        m = int(1.0 * SR); tt = np.arange(m) / SR
        both(e - 0.85, np.convolve(rng.normal(0, 1, m), np.ones(18) / 18, "same") * (tt / tt[-1]) ** 2.4 * 0.07, 0.02)
        timpani(e + 0.12, 0.30); boom(e + 0.12, 0.22, f0=49, dec=2.2); shimmer(e + 1.0, 0.020, base=1174.7)
    # duck the drone a little where the stop lands (silence feels heavier)
    g = np.ones(n); i0, i1 = int((stop + 0.1) * SR), int((stop + 1.4) * SR)
    if i1 < n: g[i0:i1] = 1 - 0.45 * np.sin(np.linspace(0, np.pi, i1 - i0))
    L *= g; R *= g
    fade = env(n, 0.05, 0.6); L *= fade; R *= fade
    return np.stack([L, R], 1)


if __name__ == "__main__":
    end = float(sys.argv[1]); a = build(end); a = a / max(1e-9, np.abs(a).max()) * 0.5
    with wave.open(sys.argv[2], "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32767).astype(np.int16).tobytes())
    print("wrote", sys.argv[2], end)
