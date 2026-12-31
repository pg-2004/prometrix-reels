"""Festive bed + sound effects made in numpy (nothing licensed): a soft bell-pad chord loop at 120 bpm, a tick-pop on
every count, a whoosh as each picture slides in, a rising swell into 0 and firework crackles. Times come from
out/cues.json (written by render.py).
  python sfx.py <seconds> out/sound.wav"""
import json, sys, wave
from pathlib import Path
import numpy as np
SR = 44100; HERE = Path(__file__).parent
cues = json.loads((HERE / "out" / "cues.json").read_text()); total = float(sys.argv[1])
buf = np.zeros(int(total * SR) + SR); rng = np.random.default_rng(7)


def put(t0, x, g=1.0):
    i = int(t0 * SR)
    if i >= len(buf): return
    j = min(len(buf), i + len(x)); buf[i:j] += g * x[:j - i]


def bell(f, d=1.2):
    t = np.arange(int(d * SR)) / SR
    return (np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * 2.01 * f * t) + 0.12 * np.sin(2 * np.pi * 3.02 * f * t)) * np.exp(-t * 3.2)


def pad(fs, d):
    t = np.arange(int(d * SR)) / SR; env = np.minimum(1, t / 0.08) * np.exp(-t * 1.1)
    return sum(np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * f * 2 * t) for f in fs) * env / len(fs)


def kick():
    t = np.arange(int(0.25 * SR)) / SR; f = 50 + 90 * np.exp(-t * 30)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 14)


def shaker():
    n = int(0.06 * SR); t = np.arange(n) / SR
    x = rng.standard_normal(n); x = np.diff(np.concatenate([[0], x]))
    return x * np.exp(-t * 60) * 0.25


def tickpop():
    t = np.arange(int(0.18 * SR)) / SR
    return (np.sin(2 * np.pi * 1568 * t) * np.exp(-t * 30) * 0.6 + rng.standard_normal(len(t)) * np.exp(-t * 300) * 0.25)


def whoosh(d=0.35):
    n = int(d * SR); t = np.arange(n) / SR; x = rng.standard_normal(n)
    k = np.ones(40) / 40; x = np.convolve(x, k, "same"); env = np.sin(np.pi * t / d) ** 2
    return x * env * 1.2


# bed: chords I-vi-IV-V in C (one bar = 2 s at 120 bpm), bells arpeggio on 8ths, kick on beats, shaker on off-beats
CH = [[261.6, 329.6, 392.0], [220.0, 261.6, 329.6], [174.6, 220.0, 261.6], [196.0, 246.9, 293.7]]
beat = 0.5; t = 0.0; b = 0
while t < total:
    ch = CH[(b // 4) % 4]
    if b % 4 == 0: put(t, pad([f / 2 for f in ch], 2.2), 0.35)
    put(t, kick(), 0.45); put(t + beat / 2, shaker(), 0.6)
    put(t, bell(ch[b % 3] * 2, 0.9), 0.12); put(t + beat / 2, bell(ch[(b + 1) % 3] * 2, 0.7), 0.08)
    t += beat; b += 1
for c in cues["cards"]:
    if c < total: put(c, tickpop(), 0.7); put(c + 0.02, whoosh(), 0.12)
z = cues["zero"]
if z < total:
    n = int(1.5 * SR); tt = np.arange(n) / SR; sw = np.convolve(rng.standard_normal(n), np.ones(20) / 20, "same") * (tt / 1.5) ** 2
    put(z - 1.5, sw, 0.6); put(z, kick(), 1.0)
    for k in range(40): put(z + rng.uniform(0, 1.6), shaker(), rng.uniform(0.6, 1.4))
fade = np.ones(len(buf)); nf = int(0.4 * SR); end = int(total * SR); fade[end - nf:end] = np.linspace(1, 0, nf); fade[end:] = 0
a = buf * fade; a = a[:end]; a = np.stack([a, a], 1); a = a / np.abs(a).max() * 0.7
with wave.open(sys.argv[2], "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32767).astype(np.int16).tobytes())
print("wrote", sys.argv[2], total)
