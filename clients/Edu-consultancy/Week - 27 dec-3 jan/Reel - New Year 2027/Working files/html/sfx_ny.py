"""Music + effects for the Edu "New Year 2027" greeting (numpy, free). Instruments from Reel 4's ../../Reel - Admission Maze/Working files/sound.py.
Grid: 100 BPM, beats at 0.5 + 0.6 n (stage.js T). Countdown ticks (rising) on 0.5 / 1.1 / 1.7, a whoosh + hit on zero (2.3),
then a bright C-major marimba groove with a glockenspiel sparkle, a final chord on 8.3. Fireworks: a soft rising hiss, a boom and a crackle per burst.
  CAST python sfx_ny.py   -> out/snd/music_ny.wav, fx_ny.wav (both 10.0 s)"""
import importlib.util
from pathlib import Path
import numpy as np

HERE = Path(__file__).parent
spec = importlib.util.spec_from_file_location("maze_sound", HERE.parents[2] / "Reel - Admission Maze" / "Working files" / "sound.py")
S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
S.OUT = HERE / "out" / "snd"; S.OUT.mkdir(parents=True, exist_ok=True)
SR, L = S.SR, 10.0
BEAT, PH, ZERO, FINAL = 0.6, 0.5, 2.3, 8.3
BURSTS = [3.5, 4.1, 4.4, 5.0, 5.6, 5.9, 6.5, 7.1, 7.4]       # stage.js T.bursts
rng = np.random.default_rng(2027)


def glock(f, vel=0.12):
    n = int(1.2 * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 8)) * np.exp(-t * 3.5) * vel


def whoosh(d=0.9, vel=0.35):
    n = int(d * SR); t = np.arange(n) / SR; x = rng.standard_normal(n)
    y = np.zeros(n); a = 0.0
    for i in range(n):                                       # rising one-pole low-pass sweep
        c = 0.02 + 0.5 * (t[i] / d) ** 2; a += c * (x[i] - a); y[i] = a
    return y * np.sin(np.pi * t / d) ** 2 * vel / (np.abs(y).max() + 1e-9)


def boom(vel=0.5):
    n = int(0.8 * SR); t = np.arange(n) / SR; f = 45 + 60 * np.exp(-t * 18)
    noise = np.convolve(rng.standard_normal(n), np.ones(40) / 40, "same") * np.exp(-t * 9) * 0.5
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 6) + noise) * vel


def crackle(d=1.4, vel=0.22):
    n = int(d * SR); y = np.zeros(n)
    for _ in range(140):
        i = int(rng.uniform(0.05, 1) ** 1.6 * (n - 400)); k = rng.integers(40, 160)
        y[i:i + k] += rng.standard_normal(k) * np.exp(-np.arange(k) / (k / 4)) * rng.uniform(0.3, 1) * (1 - i / n)
    return np.diff(y, prepend=0) * vel


def hiss(d=0.55, vel=0.06):
    n = int(d * SR); t = np.arange(n) / SR; x = np.diff(rng.standard_normal(n), prepend=0)
    return x * (t / d) * vel


def music():
    buf = np.zeros(int(L * SR))
    C4, D4, E4, F4, G4, A4, C5, D5, E5 = 261.63, 293.66, 329.63, 349.23, 392.0, 440.0, 523.25, 587.33, 659.25
    bars = [[C4, E4, G4, E4, C5, G4, E4, G4], [F4, A4, C5, A4, F4, A4, C5, A4], [G4, D5, G4, D5, E5, D5, C5, D5], [C4, E4, G4, C5, E5, C5, G4, E4]]
    roots = [130.81, 174.61, 196.0, 130.81]
    for i, tc in enumerate((0.5, 1.1, 1.7)):                 # countdown: soft high marimba pings, rising
        S.add(buf, S.marimba([G4, A4, C5][i] * 2, 0.6, 0.22), tc)
    S.add(buf, S.kick(0.6), ZERO); S.add(buf, S.marimba(C4 / 2, 1.6, 0.3), ZERO)
    for f in (C5 * 2, E5 * 2, 783.99 * 2): S.add(buf, glock(f, 0.1), ZERO)
    b = 0
    while True:
        tb = ZERO + b * BEAT
        if tb >= FINAL: break
        bar, bi = (b // 4) % 4, b % 4
        for h in range(2):
            t = tb + h * BEAT / 2; S.add(buf, S.marimba(bars[bar][bi * 2 + h], vel=0.27 if h == 0 else 0.18), t)
            if h == 1: S.add(buf, S.shaker(0.13), t)
        if bi in (0, 2): S.add(buf, S.kick(0.42), tb)
        if bi == 0: S.add(buf, S.marimba(roots[bar], 1.2, 0.2), tb)
        if bi == 3: S.add(buf, glock(bars[bar][6] * 2, 0.08), tb + BEAT / 2)
        b += 1
    for f in (C4, E4, G4, C5, E5): S.add(buf, S.marimba(f, 1.7, 0.22), FINAL)        # final chord
    S.add(buf, S.kick(0.5), FINAL); S.add(buf, glock(C5 * 2, 0.12), FINAL)
    t = np.arange(len(buf)) / SR
    pad = sum(np.sin(2 * np.pi * f * t + p) for f, p in ((130.81, 0), (131.3, 1), (196.0, 2))) * 0.035 * np.clip(t / 1.5, 0, 1)
    buf += pad; d = int(0.3 * SR); buf[d:] += buf[:-d] * 0.16
    fo = int(0.6 * SR); buf[-fo:] *= np.linspace(1, 0, fo)
    return buf / (np.abs(buf).max() + 1e-9) * 0.7


def fx():
    buf = np.zeros(int(L * SR))
    S.add(buf, whoosh(), ZERO - 0.75)
    for tb in BURSTS:
        S.add(buf, hiss(), tb - 0.55); S.add(buf, boom(0.45), tb); S.add(buf, crackle(), tb + 0.15)
    fo = int(0.4 * SR); buf[-fo:] *= np.linspace(1, 0, fo)
    return buf / (np.abs(buf).max() + 1e-9) * 0.7


if __name__ == "__main__":
    S.write("music_ny.wav", music()); S.write("fx_ny.wav", fx())
