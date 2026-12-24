"""A light news-desk music bed, synthesised (no samples): a soft pad, a pulsing bass and ticking hats at 112 bpm.
  python bed.py <seconds> <out.wav>"""
import sys, wave
import numpy as np
sr = 48000; dur = float(sys.argv[1]); n = int(dur * sr); t = np.arange(n) / sr; bpm = 112; beat = 60 / bpm
rng = np.random.default_rng(3); out = np.zeros(n)
chords = [(146.83, 220.0, 293.66), (130.81, 196.0, 261.63), (110.0, 164.81, 220.0), (123.47, 185.0, 246.94)]   # Dm, C, Am, Bdim-ish
bar = 4 * beat
for i in range(int(dur / bar) + 1):
    a, b = int(i * bar * sr), min(n, int((i + 1) * bar * sr))
    if a >= n: break
    tt = t[a:b] - t[a]; env = np.minimum(1, tt / 0.3) * np.minimum(1, (bar - tt) / 0.3)
    for f in chords[i % 4]: out[a:b] += 0.05 * env * (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(4 * np.pi * f * tt))
    root = chords[i % 4][0] / 2
    for k in range(4):                                   # bass pulse on every beat
        s = int((i * bar + k * beat) * sr); L = int(0.22 * sr)
        if s >= n: break
        e = min(n, s + L); tb = t[s:e] - t[s]
        out[s:e] += 0.16 * np.exp(-tb * 9) * np.sin(2 * np.pi * root * tb)
for k in range(int(dur / (beat / 2))):                   # ticking hats on 8ths
    s = int(k * beat / 2 * sr); L = int(0.04 * sr); e = min(n, s + L)
    if s >= n: break
    h = rng.standard_normal(e - s); h = h - np.convolve(h, np.ones(8) / 8, "same")
    out[s:e] += (0.05 if k % 2 else 0.03) * h * np.exp(-np.arange(e - s) / sr * 90)
fade = int(0.6 * sr); out[-fade:] *= np.linspace(1, 0, fade); out[:int(0.05 * sr)] *= np.linspace(0, 1, int(0.05 * sr))
out = out / np.max(np.abs(out)) * 0.5
pcm = (out * 32767).astype(np.int16)
with wave.open(sys.argv[2], "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(pcm.tobytes())
print("wrote", sys.argv[2], dur)
