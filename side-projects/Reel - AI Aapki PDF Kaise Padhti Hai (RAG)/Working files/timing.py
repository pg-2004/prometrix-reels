"""Place the picked voice takes on one timeline and give the stage its cue times.
  pwenv python timing.py   -> stage/words.js (LINES: start/end + word times per line), out/vo_track.wav, out/placements.json
Each take is trimmed by energy (-45 dBFS, 60 ms before / 140 ms after); word times come from ElevenLabs' character alignment,
shifted by the trim. Gaps are fixed (no squeezing): 0.35 s inside a section, 0.6 s before a new step."""
import json, os, subprocess, sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).parent; OUT = HERE / "out"; SR = 44100
CAST = Path(os.environ.get("CAST_BACKEND", "d:/My Agent/CAST/backend"))
FF = str(next((CAST / "venv/Lib/site-packages/imageio_ffmpeg/binaries").glob("ffmpeg-win*.exe")))

PICK = {"l01": 1, "l02": 1, "l03": 1, "l04": 2, "l05": 1, "l06": 2, "l07": 2, "l08": 2, "l09": 1, "l10": 2,
        "l11": 2, "l12": 1, "l13": 2, "l14": 1, "l15": 2, "l16": 2, "l17": 2, "l18": 1}
GAP_BEFORE = {"l03": 0.45, "l05": 0.5, "l06": 0.35, "l07": 0.6, "l08": 0.6, "l09": 0.35, "l10": 0.6, "l11": 0.4, "l12": 0.6,
              "l13": 0.6, "l14": 0.4, "l15": 0.6, "l16": 0.5, "l17": 0.5, "l18": 0.5}
LEAD, TAIL = 0.25, 2.2


def decode(p):
    raw = subprocess.run([FF, "-v", "error", "-i", str(p), "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32)


def trim(x):
    win = int(.01 * SR); e = np.sqrt(np.convolve(x * x, np.ones(win) / win, "same")) + 1e-9
    on = np.where(20 * np.log10(e) > -45)[0]
    return max(0, on[0] - int(.06 * SR)), min(len(x), on[-1] + int(.14 * SR))


def words(al, t0):
    """Word list [(word, start, end)] from character alignment, the leading [tag] dropped, times minus trim start."""
    c, s, e = al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]
    out, cur, ws, we, intag = [], "", None, None, False
    for ch, a, b in zip(c, s, e):
        if ch == "[": intag = True
        if intag:
            if ch == "]": intag = False
            continue
        if ch.isspace():
            if cur: out.append((cur, ws, we)); cur = ""
            continue
        if not cur: ws = a
        cur += ch; we = b
    if cur: out.append((cur, ws, we))
    return [(w, round(a - t0, 3), round(b - t0, 3)) for w, a, b in out]


def main():
    log = json.loads((HERE / "vo.json").read_text(encoding="utf-8"))
    t, lines, place, clips = LEAD, {}, [], []
    for i, (k, n) in enumerate(PICK.items()):
        if i: t += GAP_BEFORE.get(k, 0.35)
        ent = next(x for x in log[k] if x["n"] == n); x = decode(HERE / "out" / "vo" / ent["file"]); a, b = trim(x)
        seg = x[a:b]; dur = len(seg) / SR; ws = words(ent["alignment"], a / SR)
        lines[k] = {"start": round(t, 3), "end": round(t + dur, 3), "words": [[w, round(t + s, 3), round(t + e, 3)] for w, s, e in ws]}
        place.append({"key": k, "file": ent["file"], "at": round(t, 3), "trim": [round(a / SR, 3), round(b / SR, 3)], "dur": round(dur, 3)})
        clips.append((int(t * SR), seg)); t += dur
    total = t + TAIL
    buf = np.zeros(int(total * SR) + 1, np.float32)
    for at, seg in clips: buf[at:at + len(seg)] += seg
    OUT.mkdir(exist_ok=True); pcm = (np.clip(buf, -1, 1) * 32767).astype("<i2")
    import wave
    with wave.open(str(OUT / "vo_track.wav"), "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
    (OUT / "placements.json").write_text(json.dumps({"total": round(total, 3), "lines": place}, indent=1))
    (HERE / "stage").mkdir(exist_ok=True)
    (HERE / "stage" / "words.js").write_text("window.VO = " + json.dumps({"len": round(total, 3), "lines": lines}, ensure_ascii=False) + ";\n", encoding="utf-8")
    for p in place: print(f'{p["key"]}  {p["at"]:7.2f}  {p["dur"]:5.2f}')
    print("total", round(total, 2))


if __name__ == "__main__":
    main()
