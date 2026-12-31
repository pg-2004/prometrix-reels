"""Full-length sound for the 3D HTML "Admission Maze" (numpy, free). Reuses the teammate's ../sound.py (same 100 BPM marimba,
same beat grid on 7.042 s, so the first 10 s are the opening's music) and adds a chime for the guide line and a warm swell at the college.
  CAST python sfx_full.py <length_s>   -> out/snd/music_<len>.wav, chime.wav, swell.wav"""
import importlib.util, sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).parent
spec = importlib.util.spec_from_file_location("maze_sound", HERE.parent / "sound.py"); S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
S.OUT = HERE / "out" / "snd"; S.OUT.mkdir(parents=True, exist_ok=True)
SR = S.SR


def chime():
    """Bright two-note bell (E6, then B6 partials), 1.6 s."""
    t = np.arange(int(SR * 1.6)) / SR; y = np.zeros_like(t)
    for start, f0 in ((0.0, 1318.5), (0.12, 1975.5)):
        tt = np.clip(t - start, 0, None); on = t >= start
        for mult, amp in ((1, 1.0), (2.76, 0.25), (5.4, 0.08)):
            y += on * amp * np.sin(2 * np.pi * f0 * mult * tt) * np.exp(-tt * (3.2 + mult))
    y[: int(SR * 0.003)] *= np.linspace(0, 1, int(SR * 0.003)); return y / np.abs(y).max() * 0.5


def swell():
    """Warm A-major pad swell, 3 s: slow rise, gentle fall (the college lights up)."""
    t = np.arange(int(SR * 3.0)) / SR
    y = sum(np.sin(2 * np.pi * f * t + p) * a for f, p, a in ((220, 0, 1), (277.18, 1, 0.7), (329.63, 2, 0.7), (440, 0.5, 0.35), (220.6, 3, 0.6)))
    env = np.clip(t / 1.2, 0, 1) ** 1.5 * np.exp(-np.clip(t - 1.2, 0, None) * 1.3)
    return y * env / np.abs(y * env).max() * 0.5


if __name__ == "__main__":
    L = float(sys.argv[1])
    S.write(f"music_{L:g}.wav", S.music(L))
    S.write("chime.wav", chime()); S.write("swell.wav", swell())
