"""Our own podcast theme, made here with numpy (no licence needed): warm electric piano, soft bass, brushed beat, 88 BPM, A major.
  python music.py   -> out/lvl/theme8.wav (8 bars, then a closing chord) and out/lvl/outro2.wav (2 bars, then a closing chord)"""
import numpy as np, wave
SR = 44100; BPM = 88; B = 60 / BPM; BAR = 4 * B; rng = np.random.default_rng(11)
F = lambda m: 440 * 2 ** ((m - 69) / 12)
CH = [(45, [57, 61, 64, 68]), (42, [57, 61, 64, 66]), (38, [57, 61, 62, 66]), (40, [56, 59, 62, 66])]      # Amaj7  F#m7  Dmaj7  E9
def rhodes(f, d, v):
    n = int(d * SR); t = np.arange(n) / SR; e = (1 - np.exp(-t / 0.006)) * np.exp(-t / 1.1) * np.clip((d - t) / 0.12, 0, 1)
    m = 0.9 * np.exp(-t / 0.35) * np.sin(2 * np.pi * f * 1.0 * t) + 0.18 * np.exp(-t / 0.06) * np.sin(2 * np.pi * f * 14 * t)
    return v * e * np.sin(2 * np.pi * f * t + m) * (1 + 0.10 * np.sin(2 * np.pi * 4.6 * t))
def bass(f, d, v):
    n = int(d * SR); t = np.arange(n) / SR; e = (1 - np.exp(-t / 0.012)) * np.exp(-t / 0.9) * np.clip((d - t) / 0.06, 0, 1); return v * e * (np.sin(2 * np.pi * f * t) + 0.25 * np.sin(4 * np.pi * f * t))
def kick(v): t = np.arange(int(0.25 * SR)) / SR; return v * np.sin(2 * np.pi * (48 * t + 5.5 * (1 - np.exp(-t / 0.03)))) * np.exp(-t / 0.085)
def brush(v, d): n = int(d * SR); x = rng.normal(0, 1, n); X = np.fft.rfft(x); q = np.fft.rfftfreq(n, 1 / SR); X *= np.clip((q - 2500) / 2500, 0, 1) / (1 + (q / 9000) ** 4); t = np.arange(n) / SR; return v * np.fft.irfft(X, n) * np.exp(-t / (d / 4)) * (1 - np.exp(-t / 0.004))
def add(o, at, x, pan=0.0):
    i = int(at * SR); j = min(len(o), i + len(x)); o[i:j, 0] += x[:j - i] * (1 - max(0, pan)); o[i:j, 1] += x[:j - i] * (1 + min(0, pan))
def make(bars, drums):
    n = int((bars * BAR + 2.5) * SR); o = np.zeros((n, 2))
    for b in range(bars):
        root, notes = CH[b % 4]; t0 = b * BAR
        for k, nt in enumerate(notes):
            add(o, t0 + k * 0.012, rhodes(F(nt), BAR * 0.98, 0.11), -0.25 + k * 0.16)
            if b % 2: add(o, t0 + 2.5 * B + k * 0.01, rhodes(F(nt), 1.4 * B, 0.06), 0.3 - k * 0.16)
        for at, up in ((0.5, 2), (1.5, 3), (3.0, 2), (3.5, 1)) if b % 2 == 0 else ((1.0, 3), (3.25, 2)): add(o, t0 + at * B, rhodes(F(notes[up] + 12), 1.2 * B, 0.05), 0.25)
        add(o, t0, bass(F(root), 1.6 * B, 0.20)); add(o, t0 + 2.5 * B, bass(F(root + (7 if b % 2 else 12)), 1.2 * B, 0.13))
        if drums:
            for at in (0, 2.5): add(o, t0 + at * B, kick(0.34 if at == 0 else 0.22))
            for at in (1, 3): add(o, t0 + at * B, brush(0.22, 0.22), 0.1)
            for k in range(8): add(o, t0 + (k + (0.08 if k % 2 else 0)) * B / 2, brush(0.05 if k % 2 else 0.035, 0.07), -0.2)
    add(o, bars * BAR, rhodes(F(57), 2.3, 0.1)); add(o, bars * BAR + 0.02, rhodes(F(64), 2.3, 0.08), 0.2); add(o, bars * BAR + 0.04, rhodes(F(69), 2.3, 0.07), -0.2); add(o, bars * BAR, bass(F(45), 2.0, 0.18))
    for d, g in ((0.031, 0.18), (0.047, 0.14), (0.083, 0.10), (0.121, 0.06)): k = int(d * SR); o[k:] += g * o[:-k, ::-1]       # a small room
    return o * 10 ** (-9 / 20) / abs(o).max()
def save(f, o):
    with wave.open(f, "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(o, -1, 1) * 32767).astype("<i2").tobytes())
if __name__ == "__main__":
    save("out/lvl/theme8.wav", make(8, True)); save("out/lvl/outro2.wav", make(2, True)); save("out/lvl/outro4.wav", make(4, True)); print("bar", round(BAR, 4), "theme8 button at", round(8 * BAR, 2), "outro2 button at", round(2 * BAR, 2))
