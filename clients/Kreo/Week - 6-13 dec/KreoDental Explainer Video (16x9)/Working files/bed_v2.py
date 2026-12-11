"""Code-made sound for the stage: out/pad.wav (music bed) and out/sfx.wav (taps, whooshes, pops, ticks) from out/cues.json."""
import json, wave
import numpy as np
SR = 48000; W = json.load(open("out/warp.json")); END = W["end"] + .1; MK = W["marks"]; N = int(END * SR)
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
step = 60 / 100 / 2; s = MK['arp'][0]; i = 0
while s < MK['arp'][1]:
    ch = CH[int(s / BAR) % 4]; m = ch[2 + (i * 3) % 4] + 12
    a = .035 if not (MK['quiet'][0] < s < MK['quiet'][1]) else .018
    add(pad, note(hz(m), .9, a, "pluck"), s); s += step; i += 1
# final resolve
for m in [50, 62, 66, 69, 74, 78]: add(pad, note(hz(m), 3.4, .06, "bell" if m > 70 else "pad"), MK['resolve'])
pad = lp(pad, 3200)
fade = np.minimum(1, t / 1.0) * np.clip((END - t) / 1.6, 0, 1); pad *= fade
def save(name, x):
    x = x / max(1e-9, np.abs(x).max()) * .7
    st = np.stack([x, np.roll(x, 90)], 1); pcm = (st * 32767).astype("<i2")
    with wave.open(f"out/{name}.wav", "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
save("pad_v4", pad); print("ok", END)
