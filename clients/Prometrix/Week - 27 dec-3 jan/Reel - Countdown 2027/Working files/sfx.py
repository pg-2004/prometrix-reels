"""Code-made sounds for "Countdown to 2027", from out/plan_<kind>.json (₹0):
a clock tick as each number lands, a rising whoosh while the logo bar shoots up and wipes, a soft low thud as it lands as the full stop;
the intro "2027" lands with a thud and four tiny ticks for the bars; at 0 a riser into a boom and firework crackles; a soft pop for the CTA.
  python sfx.py <kind>   -> out/sfx_<kind>.wav"""
import json, sys, wave
import numpy as np
SR = 48000; K = sys.argv[1]; P = json.load(open(f"out/plan_{K}.json", encoding="utf-8")); C = P["cue"]
END = P["end"] + .2; N = int(END * SR); rng = np.random.default_rng(27); buf = np.zeros(N)

def lp(x, fc):
    a = np.exp(-2 * np.pi * fc / SR); y = np.empty_like(x); s = 0.0
    for i in range(len(x)): s = (1 - a) * x[i] + a * s; y[i] = s
    return y
def add(x, at, g=1.0):
    i = int(at * SR); j = min(N, i + len(x))
    if 0 <= i < N: buf[i:j] += g * x[: j - i]
def tick():                                   # wooden clock tick: a short bright click + a 1.9 kHz ping
    n = int(.09 * SR); tt = np.arange(n) / SR
    return .55 * np.sin(2 * np.pi * 1900 * tt) * np.exp(-tt * 70) + .5 * lp(rng.standard_normal(n), 6000) * np.exp(-tt * 260)
def whoosh(dur):                              # air rising in pitch
    n = int(dur * SR); tt = np.arange(n) / SR; env = np.sin(np.pi * np.clip(tt / dur, 0, 1)) ** 2 * (tt / dur) ** .6
    nz = rng.standard_normal(n); lo = lp(nz, 900); hi = lp(nz, 4200)
    mix = (hi - lo) * (0.4 + tt / dur)
    return .5 * env * mix / (np.abs(mix).max() + 1e-9)
def thud(f=105, g=1.0):
    n = int(.3 * SR); tt = np.arange(n) / SR
    body = np.sin(2 * np.pi * (f - 45 * tt / .3) * tt) * np.exp(-tt * 17)
    return g * .85 * (body + .5 * lp(rng.standard_normal(n), 2200) * np.exp(-tt * 90))
def riser(dur):
    n = int(dur * SR); tt = np.arange(n) / SR; f = 220 + 900 * (tt / dur) ** 2
    ph = 2 * np.pi * np.cumsum(f) / SR; env = (tt / dur) ** 1.8
    return .35 * env * (np.sin(ph) * .5 + lp(rng.standard_normal(n), 3000) * .8)
def boom():
    n = int(1.4 * SR); tt = np.arange(n) / SR
    return .9 * (np.sin(2 * np.pi * (70 - 30 * tt) * tt) * np.exp(-tt * 4) + lp(rng.standard_normal(n), 900) * np.exp(-tt * 6) * .8)
def crackle(dur, dens=140):
    n = int(dur * SR); x = np.zeros(n); k = int(dens * dur)
    for at in rng.uniform(0, dur, k):
        i = int(at * SR); m = int(rng.uniform(.004, .012) * SR)
        if i + m < n: x[i:i + m] += rng.standard_normal(m) * np.exp(-np.arange(m) / (m / 4)) * rng.uniform(.2, 1)
    tt = np.arange(n) / SR; return .45 * x * np.exp(-tt * 1.6)
def pop():
    n = int(.12 * SR); tt = np.arange(n) / SR
    return .6 * np.sin(2 * np.pi * (520 + 900 * tt) * tt) * np.exp(-tt * 38)

# intro: "2027" lands, then its four bars tick in
add(whoosh(.32), .02, .7); add(thud(95), .42)
for i in range(4): add(tick(), .66 + i * .09, .45)
for b in C["beats"]:
    na = b["name_at"]
    add(tick(), b["at"])                        # the number lands
    add(whoosh(.44), na - .44)                  # the bar shoots up and wipes
    add(thud(110, .8), na + .1)                 # it lands as the full stop
if "z0" in C:
    add(tick(), C["z0"]); add(riser(C["burst"] - C["z0"] - .2), C["z0"] + .2)
    add(boom(), C["burst"])
    for d in (0, .32, .55, .9, 1.25, 1.5): add(pop(), C["burst"] + d, .5); add(crackle(1.6), C["burst"] + d + .05, .8)
    add(thud(90), C["land"])
    add(pop(), C["cta"] + .05, .8)
x = buf / max(1e-9, np.abs(buf).max()) * .6
pcm = (np.stack([x, x], 1) * 32767).astype("<i2")
with wave.open(f"out/sfx_{K}.wav", "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print("sfx", K, round(END, 2))
