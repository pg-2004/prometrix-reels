"""Code-made sound for the stage: out/pad.wav (music bed) and out/sfx.wav (taps, whooshes, pops, ticks) from out/cues.json."""
import json, wave
import numpy as np
SR = 48000; cues = json.load(open("out/cues.json")); END = cues["end"] + .1; N = int(END * SR)
t = np.arange(N) / SR; rng = np.random.default_rng(7)
def lp(x, fc):
    a = np.exp(-2 * np.pi * fc / SR); y = np.empty_like(x); s = 0.0
    for i in range(len(x)): s = (1 - a) * x[i] + a * s; y[i] = s
    return y
def note(f, dur, amp, kind="pad"):
    n = int(dur * SR); tt = np.arange(n) / SR
    if kind == "pad":
        env = np.minimum(1, tt / 1.2) * np.minimum(1, (dur - tt) / 1.4).clip(0)
        w = sum(np.sin(2 * np.pi * f * d * tt + p) for d, p in [(1, 0), (1.003, 1), (0.997, 2)]) / 3 + .18 * np.sin(2 * np.pi * 2 * f * tt)
    else:  # pluck / bell
        env = np.exp(-tt * (5 if kind == "pluck" else 2.2)) * np.minimum(1, tt / .004)
        w = np.sin(2 * np.pi * f * tt) + .3 * np.sin(2 * np.pi * 2 * f * tt) * np.exp(-tt * 8) + (.15 * np.sin(2 * np.pi * 3.01 * f * tt) if kind == "bell" else 0)
    return amp * env * w
def add(buf, x, at):
    i = int(at * SR); j = min(N, i + len(x));
    if i < N: buf[i:j] += x[: j - i]
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
pad = np.zeros(N)
CH = [[50, 62, 66, 69, 73, 76], [47, 59, 62, 66, 69, 73], [43, 55, 59, 62, 66, 71], [45, 57, 61, 64, 69, 76]]  # Dmaj9 Bm9 Gmaj7 A
BAR = 4.8
for k in range(int(END / BAR) + 1):
    for m in CH[k % 4]: add(pad, note(hz(m), BAR + 1.6, .05 if m > 52 else .07), k * BAR)
# soft arpeggio from the explainer on (100 bpm 8ths), quieter under the receptionist
step = 60 / 100 / 2; s = 18.4; i = 0
while s < 64.0:
    ch = CH[int(s / BAR) % 4]; m = ch[2 + (i * 3) % 4] + 12
    a = .035 if not (24 < s < 39.6) else .018
    add(pad, note(hz(m), .9, a, "pluck"), s); s += step; i += 1
# final resolve
for m in [50, 62, 66, 69, 74, 78]: add(pad, note(hz(m), 3.4, .06, "bell" if m > 70 else "pad"), 69.35)
pad = lp(pad, 3200)
fade = np.minimum(1, t / 1.0) * np.clip((END - t) / 1.6, 0, 1); pad *= fade
sfx = np.zeros(N)
for at in cues["taps"]:
    n = int(.05 * SR); tt = np.arange(n) / SR
    add(sfx, .5 * np.exp(-tt * 90) * (np.sin(2 * np.pi * 1800 * tt) * .6 + rng.standard_normal(n) * .25), at)
for at in cues["rings"]:
    add(sfx, note(hz(93), .5, .12, "pluck"), at)
for at in cues["whoosh"]:
    n = int(.9 * SR); tt = np.arange(n) / SR; nz = rng.standard_normal(n)
    env = np.sin(np.pi * np.clip(tt / .9, 0, 1)) ** 2
    y = lp(nz * env, 900) * 1.4 + lp(nz * env, 2500) * .25
    add(sfx, .5 * y, at - .3)
for at in cues["pops"]:
    add(sfx, note(hz(86), 1.4, .16, "bell") + note(hz(74), 1.4, .1, "bell"), at)
def save(name, x):
    x = x / max(1e-9, np.abs(x).max()) * .7
    st = np.stack([x, np.roll(x, 90)], 1); pcm = (st * 32767).astype("<i2")
    with wave.open(f"out/{name}.wav", "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
save("pad", pad); save("sfx", sfx); print("ok", END)
