"""Speech segments of a voice take (energy-based), to time cuts and on-screen words.
  python speech.py <file> [gap_frames=8] [drop_db=30]   -> prints (start, end) of each phrase, 10 ms resolution"""
import subprocess, sys
import numpy as np
from cast_paths import FFMPEG as FF


def segments(path, gap=8, drop=30.0, min_len=0.06):
    s = np.frombuffer(subprocess.run([FF, "-v", "error", "-i", str(path), "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                                     capture_output=True).stdout, np.float32)
    hop = 160; e = np.array([np.sqrt((s[i:i + 400] ** 2).mean()) for i in range(0, max(1, len(s) - 400), hop)])
    db = 20 * np.log10(e + 1e-9); on = db > db.max() - drop
    segs, st, sil = [], None, 0
    for i, v in enumerate(on):
        if v:
            if st is None: st = i
            sil = 0
        elif st is not None:
            sil += 1
            if sil >= gap: segs.append((st * 0.01, (i - sil + 1) * 0.01)); st = None; sil = 0
    if st is not None: segs.append((st * 0.01, len(on) * 0.01))
    return [(round(a, 2), round(b, 2)) for a, b in segs if b - a >= min_len], len(s) / 16000


if __name__ == "__main__":
    g = int(sys.argv[2]) if len(sys.argv) > 2 else 8; d = float(sys.argv[3]) if len(sys.argv) > 3 else 30
    segs, dur = segments(sys.argv[1], g, d); print(f"dur {dur:.2f}", segs)
