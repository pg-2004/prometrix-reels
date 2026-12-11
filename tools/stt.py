"""Offline transcription check for voice takes (faster-whisper, no cloud calls).
  sttenv/Scripts/python.exe stt.py [--lang en|hi|...] [--model small] file1.mp3 file2.mp3 ...
Prints each take's words with start times, the speech span and words per second (the reel pace check)."""
import subprocess, sys
import numpy as np
from faster_whisper import WhisperModel
def load(f):   # ffmpeg decode (the bundled av build rejects faster-whisper's open() args)
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()
args = sys.argv[1:]; lang = "en"; model = "small"
if "--lang" in args: i = args.index("--lang"); lang = args[i + 1]; args = args[:i] + args[i + 2:]
if "--model" in args: i = args.index("--model"); model = args[i + 1]; args = args[:i] + args[i + 2:]
m = WhisperModel(model, device="cpu", compute_type="int8")
for f in args:
    segs, info = m.transcribe(load(f), language=None if lang == "auto" else lang, word_timestamps=True, beam_size=5, vad_filter=False)
    words = [w for s in segs for w in s.words]
    if not words: print(f"== {f}: (nothing heard)"); continue
    span = words[-1].end - words[0].start
    print(f"== {f}  [{info.language}]  {len(words)} words in {span:.2f}s = {len(words) / span:.2f} w/s")
    print("   " + "".join(w.word for w in words).strip())
    print("   " + " ".join(f"{w.word.strip()}@{w.start:.2f}" for w in words))
