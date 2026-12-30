"""Sound bed for the Dr Pradhan "Who Holds The Controls" reel (numpy, no paid music).
Silence-led like the brand plan asks: the home scene has only its own room sound; on the console cut a low, warm
sustained tone swells in (A minor, soft) and sits well under his voice.
  python bed.py <seconds> <console_at> <out.wav> [dots_at]
With dots_at (where the 'small openings' shot starts): a soft pencil stroke for the long cut and one quiet pen tick per opening."""
import sys, wave
import numpy as np

SR = 44100


def tone(total, start):
    n = int(total * SR); t = np.arange(n) / SR; out = np.zeros((n, 2))
    # A2, E3, A3, C4: a soft open chord with slow beating so it breathes
    for f, a, det in ((110.0, 0.30, 0.25), (164.8, 0.18, 0.35), (220.0, 0.12, 0.2), (261.6, 0.05, 0.3)):
        for ch, d in ((0, -det), (1, det)):
            out[:, ch] += a * np.sin(2 * np.pi * (f + d) * t + ch * 0.7)
    swell = np.clip((t - start) / 2.5, 0, 1) ** 2                        # 2.5 s swell from the console cut
    lfo = 0.85 + 0.15 * np.sin(2 * np.pi * 0.12 * t)                   # slow breathing
    fade = np.clip((total - t) / 1.2, 0, 1)                            # gentle tail
    out = out * (swell * lfo * fade)[:, None]
    # a faint room tone (soft filtered noise) under the whole reel, so the quiet home opening isn't dead silence
    rng = np.random.default_rng(5); k = 400
    for ch in (0, 1):
        nz = np.convolve(rng.normal(0, 1, n), np.ones(k) / k, "same")
        out[:, ch] += nz / (np.abs(nz).max() + 1e-9) * 0.05 * fade
    return out


def dots_sfx(a, at):
    sys.path.insert(0, __file__.rsplit("\\", 1)[0].rsplit("/", 1)[0]); import make_local as ml
    rng = np.random.default_rng(9); n = len(a)
    def put(t0, x, amp):
        i = int(t0 * SR); j = min(n, i + len(x))
        if 0 <= i < n: a[i:j] += (x[:j - i] * amp)[:, None]
    d0, d1 = ml.LINE_DRAW; m = int((d1 - d0) * SR)                     # pencil: soft filtered scratch while the line draws
    nz = np.convolve(rng.normal(0, 1, m), np.ones(6) / 6, "same"); nz *= np.sin(np.pi * np.arange(m) / m) ** 0.5
    put(at + d0, nz, 0.05)
    tt = np.arange(int(0.05 * SR)) / SR
    for k, td in enumerate(ml.DOT_TIMES):                                # a pen tick per opening
        x = (np.sin(2 * np.pi * (2300 + 120 * k) * tt) * 0.45 + rng.normal(0, 1, len(tt)) * 0.55) * np.exp(-tt * 150)
        put(at + td, x, 0.12)


if __name__ == "__main__":
    total, start, path = float(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
    a = tone(total, start)
    if len(sys.argv) > 4: dots_sfx(a, float(sys.argv[4])); a = a / max(1e-9, np.abs(a).max()) * 0.5
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32767).astype(np.int16).tobytes())
    print("wrote", path, total)
