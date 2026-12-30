"""Music and sound effects for "The Admission Maze", made in numpy (free, no licence issues).
A light marimba loop at 100 BPM in A minor pentatonic, with the grid set so a beat lands on every key moment
(the first red lamp at 7.042 s, the pawn starting at 4.042 s). Writes out/snd/*.wav.
  python sound.py [length_s]      -> music_<len>.wav + sfx (tok, deadend)"""
import sys, wave
from pathlib import Path
import numpy as np

SR = 48000; OUT = Path(__file__).parent / "out" / "snd"; OUT.mkdir(parents=True, exist_ok=True)
BEAT = 0.6; PHASE = 7.042 % BEAT          # beats at PHASE + n*BEAT
MOVE_FROM = 4.042                        # rhythm section joins when the pawn starts moving
rng = np.random.default_rng(7)


def write(name, y):
    y = np.clip(y, -1, 1)
    with wave.open(str(OUT / name), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        st = np.stack([y, y], 1) if y.ndim == 1 else y
        w.writeframes((st * 32767).astype("<i2").tobytes())
    print(name, f"{len(y) / SR:.2f}s")


def env(n, a=0.003, d=0.25):
    t = np.arange(n) / SR; e = np.exp(-t / d); k = int(a * SR); e[:k] *= np.linspace(0, 1, k); return e


def marimba(f, dur=0.5, vel=0.3):
    n = int(dur * SR); t = np.arange(n) / SR
    y = np.sin(2 * np.pi * f * t) * env(n, 0.002, 0.18) + 0.35 * np.sin(2 * np.pi * f * 3.93 * t) * env(n, 0.001, 0.03)
    return y * vel


def kick(vel=0.5):
    n = int(0.35 * SR); t = np.arange(n) / SR; f = 50 + 70 * np.exp(-t * 30)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.002, 0.09) * vel


def shaker(vel=0.12):
    n = int(0.08 * SR); x = rng.standard_normal(n); x = np.diff(x, prepend=0)  # crude high-pass
    return x * env(n, 0.004, 0.02) * vel


def tok(vel=0.5):
    """Soft wooden tick: a short, high, hollow knock."""
    n = int(0.12 * SR); t = np.arange(n) / SR
    y = np.sin(2 * np.pi * 1250 * t) * env(n, 0.0005, 0.012) + 0.5 * np.sin(2 * np.pi * 620 * t) * env(n, 0.0005, 0.025)
    return y * vel


def deadend(vel=0.6):
    """Dead end: a low woody bonk with a small pitch drop, then a short soft buzz."""
    n = int(0.6 * SR); t = np.arange(n) / SR
    f = 150 * np.exp(-t * 4) + 70
    bonk = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.002, 0.12)
    saw = 2 * ((t * 98) % 1) - 1
    k = int(0.03 * SR); buzz = np.zeros(n); seg = saw[: n - k] * env(n - k, 0.01, 0.12)
    lp = np.convolve(seg, np.ones(24) / 24, "same"); buzz[k:] = lp * 0.35
    return (bonk + buzz) * vel


def add(buf, x, t):
    i = int(round(t * SR)); j = min(len(buf), i + len(x))
    if i < len(buf): buf[i:j] += x[: j - i]


def music(length):
    buf = np.zeros(int(length * SR))
    A3, C4, D4, E4, G4, A4, C5 = 220.0, 261.63, 293.66, 329.63, 392.0, 440.0, 523.25
    bars = [[A3, E4, C4, E4, A4, E4, C4, E4], [196.0, D4, A3, D4, G4, D4, A3, D4],
            [A3, E4, C4, E4, A4, E4, C5, A4], [G4, E4, D4, E4, C4, D4, E4, G4]]
    n0 = int(np.floor(-PHASE / BEAT)); b = n0
    while True:
        tb = PHASE + b * BEAT
        if tb > length: break
        bar, beat_in_bar = (b // 4) % 4, b % 4
        for h in range(2):  # eighth notes
            t = tb + h * BEAT / 2
            if t < 0: continue
            note = bars[bar][beat_in_bar * 2 + h]
            add(buf, marimba(note, vel=0.26 if h == 0 else 0.17), t)
            if t >= MOVE_FROM and h == 1: add(buf, shaker(), t)
        if tb >= MOVE_FROM and beat_in_bar in (0, 2): add(buf, kick(0.45), tb)
        if beat_in_bar == 0 and tb >= 0: add(buf, marimba(note / 2, 1.2, 0.18), tb)  # soft low root each bar
        b += 1
    # soft pad underneath (two detuned sines on A and E), slow fade in
    t = np.arange(len(buf)) / SR
    pad = sum(np.sin(2 * np.pi * f * t + p) for f, p in ((110, 0), (110.4, 1), (164.8, 2))) * 0.03
    pad *= np.clip(t / 2.0, 0, 1)
    buf += pad
    # echo for space
    d = int(0.3 * SR); buf[d:] += buf[:-d] * 0.18
    fo = int(0.4 * SR); buf[-fo:] *= np.linspace(1, 0, fo)
    return buf / (np.abs(buf).max() + 1e-9) * 0.7


if __name__ == "__main__":
    L = float(sys.argv[1]) if len(sys.argv) > 1 else 10.0
    write(f"music_{L:g}.wav", music(L))
    write("tok.wav", np.concatenate([tok(), np.zeros(int(0.3 * SR))]))      # padded: CAST drops audio under 0.3 s
    write("deadend.wav", deadend())
