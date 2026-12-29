"""Code-made sound: out/pad_<name>.wav (soft music bed) and out/sfx_<name>.wav (quiet whooshes on the screen changes in out/cues.json).
No taps or pops (owner's rule from Kreo); whooshes end before the next voice line starts.
  pwenv python bed.py <name> [resolve_time]"""
import json, sys, wave
import numpy as np
SR = 48000; C = json.load(open("out/cues.json")); END = C["len"] + .1; N = int(END * SR); NAME = sys.argv[1]
t = np.arange(N) / SR; rng = np.random.default_rng(11)
def lp(x, fc):
    a = np.exp(-2 * np.pi * fc / SR); y = np.empty_like(x); s = 0.0
    for i in range(len(x)): s = (1 - a) * x[i] + a * s; y[i] = s
    return y
def note(f, dur, amp, kind="pad"):
    n = int(dur * SR); tt = np.arange(n) / SR
    if kind == "pad":
        env = np.minimum(1, tt / 1.2) * np.minimum(1, (dur - tt) / 1.4).clip(0)
        w = sum(np.sin(2 * np.pi * f * d * tt + p) for d, p in [(1, 0), (1.003, 1), (0.997, 2)]) / 3 + .18 * np.sin(2 * np.pi * 2 * f * tt)
    else:
        env = np.exp(-tt * 4.5) * np.minimum(1, tt / .004)
        w = np.sin(2 * np.pi * f * tt) + .3 * np.sin(2 * np.pi * 2 * f * tt) * np.exp(-tt * 8)
    return amp * env * w
def add(buf, x, at):
    i = int(at * SR); j = min(N, i + len(x))
    if 0 <= i < N: buf[i:j] += x[: j - i]
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
pad = np.zeros(N)
CH = [[50, 62, 66, 69, 73, 76], [47, 59, 62, 66, 69, 73], [43, 55, 59, 62, 66, 71], [45, 57, 61, 64, 69, 76]]  # Dmaj9 Bm9 Gmaj7 A
BAR = 7.2
for k in range(int(END / BAR) + 1):
    for m in CH[k % 4]: add(pad, note(hz(m), BAR + 1.6, .05 if m > 52 else .07), k * BAR)
step = 1.2; s = 4.0; i = 0                               # calm film: one soft high note every 1.2 s, skipping some
while s < END - 1:
    ch = CH[int(s / BAR) % 4]
    if i % 5 != 3: add(pad, note(hz(ch[2 + (i * 3) % 4] + 12), 1.6, .022, "pluck"), s)
    s += step; i += 1
if len(sys.argv) > 2:                                    # optional soft closing chord (end card)
    for m in [50, 62, 66, 69, 74, 78]: add(pad, note(hz(m), 4.5, .06), float(sys.argv[2]))
pad = lp(pad, 3000) * np.minimum(1, t / .8) * np.clip((END - t) / 1.2, 0, 1)
HITS = [1.0] + (C["hits"] if "hits" in C else [C["T"]["card"][0]] if "T" in C else [])  # soft low cinematic hits: logo, flash into every title card, end card
for h in HITS:
    n = int(3.5 * SR); tt = np.arange(n) / SR
    boom = (np.sin(2 * np.pi * 46 * tt * (1 - .15 * tt / 3.5)) * np.exp(-tt * 1.6) + .4 * np.sin(2 * np.pi * 92 * tt) * np.exp(-tt * 3)) * np.minimum(1, tt / .01)
    add(pad, .2 * boom, h)
    if h > 2:                                                              # 1.6 s riser into it
        n = int(1.6 * SR); tt = np.arange(n) / SR; nz = rng.standard_normal(n); r = (lp(nz, 1500) - lp(nz, 200)) * (tt / 1.6) ** 2
        add(pad, .25 * r, h - 1.6)
sfx = np.zeros(N)
for c in C["whoosh"]:                                     # 0.5 s filtered-noise swell peaking at the slide's middle
    n = int(.5 * SR); tt = np.arange(n) / SR; env = np.sin(np.pi * tt / .5) ** 2
    nz = rng.standard_normal(n); w = lp(nz, 2200) - lp(nz, 300)
    add(sfx, .5 * env * w, c - .05)
def save(name, x, peak):
    x = x / max(1e-9, np.abs(x).max()) * peak
    st = np.stack([x, np.roll(x, 90)], 1); pcm = (st * 32767).astype("<i2")
    with wave.open(f"out/{name}.wav", "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
save(f"pad_{NAME}", pad, .7); save(f"sfx_{NAME}", sfx, .5); print("ok", END)
