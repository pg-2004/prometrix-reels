"""Soft sound effects made in numpy (nothing licensed): a gentle two-tone pop when each message arrives and light key
ticks while the student types. Times come from out/cues.json (written by render.py).
  python sfx.py out/sfx.wav"""
import json, sys, wave
import numpy as np
SR = 44100; HERE = __import__("pathlib").Path(__file__).parent
cues = json.loads((HERE / "out" / "cues.json").read_text()); total = cues["end"]
buf = np.zeros(int(total * SR)); rng = np.random.default_rng(7)


def put(t0, x):
    i = int(t0 * SR); j = min(len(buf), i + len(x)); buf[i:j] += x[:j - i]


def pop():
    t = np.arange(int(0.16 * SR)) / SR
    f = np.where(t < 0.05, 880, 1320)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 28) * 0.5


def tick():
    n = int(0.025 * SR); t = np.arange(n) / SR
    return (rng.standard_normal(n) * 0.5 + np.sin(2 * np.pi * 2600 * t)) * np.exp(-t * 260) * 0.16


for m in cues["msgs"]: put(m, pop())
for k in cues["keys"] + cues.get("dels", []): put(k + rng.uniform(-0.01, 0.01), tick())


def click():
    n = int(0.05 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * 1700 * t) * np.exp(-t * 90) * 0.28


for k in cues.get("taps", []): put(k, click())
a = np.stack([buf, buf], 1); a = a / np.abs(a).max() * 0.7
with wave.open(sys.argv[1], "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32767).astype(np.int16).tobytes())
print(sys.argv[1], total)
