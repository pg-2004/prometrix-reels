"""Whisper word times (offline) for takes -> stt_words.json[take] = [[word, start, end], ...]
  sttenv python stt_words.py out/vo/kishan_s0_2.mp3 ..."""
import json, subprocess, sys, os
from pathlib import Path
import numpy as np
from faster_whisper import WhisperModel
FF = os.path.join(os.environ["TEMP"], "ffbin", "ffmpeg.exe"); OUT = Path("stt_words.json")
D = json.loads(OUT.read_text()) if OUT.exists() else {}
m = WhisperModel("small", device="cpu", compute_type="int8")
for f in sys.argv[1:]:
    a = np.frombuffer(subprocess.run([FF, "-v", "error", "-i", f, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).copy()
    segs, _ = m.transcribe(a, language="en", word_timestamps=True, beam_size=5)
    D[Path(f).stem] = [[w.word.strip(), round(w.start, 3), round(w.end, 3)] for s in segs for w in s.words]; print(Path(f).stem, len(D[Path(f).stem]))
OUT.write_text(json.dumps(D, indent=0))
