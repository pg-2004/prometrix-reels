"""Code-made swing sounds from out/plan_<kind>.json: a soft air swish on every swing, a low thud when the mic lands as the full stop.  python sfx.py <kind>"""
import json, sys, wave
import numpy as np
SR = 48000; K = sys.argv[1]; P = json.load(open(f"out/plan_{K}.json")); END = P["end"] + .2; N = int(END * SR); SW = 0.5
rng = np.random.default_rng(7); buf = np.zeros(N)
def lp(x, fc):
    a = np.exp(-2 * np.pi * fc / SR); y = np.empty_like(x); s = 0.0
    for i in range(len(x)): s = (1 - a) * x[i] + a * s; y[i] = s
    return y
def add(x, at):
    i = int(at * SR); j = min(N, i + len(x))
    if 0 <= i < N: buf[i:j] += x[: j - i]
def swish(dur=SW):
    n = int(dur * SR); tt = np.arange(n) / SR; env = np.sin(np.pi * tt / dur) ** 3
    nz = rng.standard_normal(n); band = lp(nz, 3200) - lp(nz, 700)
    return .55 * env * band
def thud():
    n = int(.28 * SR); tt = np.arange(n) / SR
    body = np.sin(2 * np.pi * (95 - 40 * tt / .28) * tt) * np.exp(-tt * 18)
    click = lp(rng.standard_normal(n), 2500) * np.exp(-tt * 90) * .6
    return .9 * (body + click)
pairs = P["pairs"]
for i, p in enumerate(pairs):
    add(swish(), p["go"])                                    # swing right
    add(thud(), p["land"] - .02)                             # lands as the full stop
    if i + 1 < len(pairs): add(swish(), p["land"] + 0.6)     # swing back left (HOLD 0.6)
x = buf / max(1e-9, np.abs(buf).max()) * .6
pcm = (np.stack([x, x], 1) * 32767).astype("<i2")
with wave.open(f"out/sfx_{K}.wav", "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print("sfx", K, round(END, 2))
