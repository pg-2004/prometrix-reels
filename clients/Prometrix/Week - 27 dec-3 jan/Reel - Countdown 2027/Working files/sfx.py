"""Code-made sounds for "Countdown to 2027" (pendulum version), from out/plan_<kind>.json (₹0), like the "Sorted." reel:
a soft air swish on every swing, a low thud as the bulb lands as the full stop plus a small glass "tink" as its light changes colour;
sparkle crackle when "2027." lands, a soft pop for the Demo book button.   python sfx.py <kind>  -> out/sfx_<kind>.wav"""
import json, sys, wave
import numpy as np
SR = 48000; K = sys.argv[1]; P = json.load(open(f"out/plan_{K}.json", encoding="utf-8")); END = P["end"] + .2; N = int(END * SR); SW = 0.5
rng = np.random.default_rng(7); buf = np.zeros(N)
def lp(x, fc):
    a = np.exp(-2 * np.pi * fc / SR); y = np.empty_like(x); s = 0.0
    for i in range(len(x)): s = (1 - a) * x[i] + a * s; y[i] = s
    return y
def add(x, at, g=1.0):
    i = int(at * SR); j = min(N, i + len(x))
    if 0 <= i < N: buf[i:j] += g * x[: j - i]
def swish(dur=SW):
    n = int(dur * SR); tt = np.arange(n) / SR; env = np.sin(np.pi * tt / dur) ** 3
    nz = rng.standard_normal(n); return .55 * env * (lp(nz, 3200) - lp(nz, 700))
def thud():
    n = int(.28 * SR); tt = np.arange(n) / SR
    return .9 * (np.sin(2 * np.pi * (95 - 40 * tt / .28) * tt) * np.exp(-tt * 18) + lp(rng.standard_normal(n), 2500) * np.exp(-tt * 90) * .6)
def tink(f):
    n = int(.5 * SR); tt = np.arange(n) / SR
    return .22 * (np.sin(2 * np.pi * f * tt) + .45 * np.sin(2 * np.pi * f * 2.76 * tt)) * np.exp(-tt * 9)
def crackle(dur, dens=130):
    n = int(dur * SR); x = np.zeros(n)
    for at in rng.uniform(0, dur, int(dens * dur)):
        i = int(at * SR); m = int(rng.uniform(.004, .012) * SR)
        if i + m < n: x[i:i + m] += rng.standard_normal(m) * np.exp(-np.arange(m) / (m / 4)) * rng.uniform(.2, 1)
    return .4 * x * np.exp(-np.arange(n) / SR * 1.8)
def pop():
    n = int(.12 * SR); tt = np.arange(n) / SR; return .6 * np.sin(2 * np.pi * (520 + 900 * tt) * tt) * np.exp(-tt * 38)
NOTES = [1568, 1760, 1976, 2093, 2349, 2637, 2794, 3136, 3520, 3951, 4186]   # the tink climbs as the countdown goes on
for i, p in enumerate(P["pairs"]):
    if p.get("back") is not None: add(swish(), p["back"])        # swing back left to the agent
    if "go" in p:
        add(swish(), p["go"])                                    # swing right onto the number
        add(thud(), p["land"] - .02); add(tink(NOTES[min(i, 10)]), p["land"])
if P["final"]:
    L = P["pairs"][-1]["land"]; add(crackle(1.8), L + .05, .9); add(pop(), P["final"]["cta"] + .02, .8)
x = buf / max(1e-9, np.abs(buf).max()) * .6
pcm = (np.stack([x, x], 1) * 32767).astype("<i2")
with wave.open(f"out/sfx_{K}.wav", "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print("sfx", K, round(END, 2))
