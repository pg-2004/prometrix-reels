"""Beep out a spoken patient name and phone number in a voice-over line (privacy, 18 Dec 2026).

For a paced voice file out/vo_p3/<name>.wav it
  1. finds each masked group's time span from ElevenLabs' character timings (vo.json), padded by a little margin
     that never reaches into the neighbouring word,
  2. maps raw-take time to paced-file time with out/vo_p3/maps.json,
  3. writes one beep WAV per group (out/beep_<name>_<group>.wav) for the CAST timeline,
  4. writes out/vo_mask.json (windows + the speech segments between them, in paced-file seconds),
  5. writes out/preview_<name>_masked.wav: the same edit applied to the file, to transcribe and prove the words are gone.
In CAST the line is then split: speech segments are audio items with trim_in/trim_out on the same asset, and each beep
is an audio item placed in the gap (nothing of the masked words stays in the timeline's output).

  python mask_vo.py                          (uses GROUPS below)"""
import json, math, wave
from pathlib import Path
import numpy as np

HERE = Path(__file__).parent; OUT = HERE / "out"
SR = 48000; MARGIN = 0.08; FADE = 0.008
BEEP_HZ = 1000; BEEP_AMP = 0.20          # -14 dBFS peak: clearly a bleep, never louder than the narrator
# take key in vo.json -> paced file name -> groups: (label, first word index, last word index) in that take's word list
LINES = {"kanika_r1_1": {"vo_key": "kanika_r1", "file": "kanika_r1_1.mp3",
                         "groups": [("name", 0, 1), ("number", 5, 14)]}}   # Rohan Khanna | nine eight one zero one five five seven eight two


def words_of(alignment):
    ch, st, en = alignment["characters"], alignment["character_start_times_seconds"], alignment["character_end_times_seconds"]
    out, cur, s, e = [], "", None, None
    for c, a, b in zip(ch, st, en):
        if c.isspace():
            if cur: out.append((cur, s, e)); cur, s = "", None
        else:
            if s is None: s = a
            cur += c; e = b
    if cur: out.append((cur, s, e))
    return out


def to_new(anchors, t):
    """raw-take seconds -> paced-file seconds (piecewise linear through [old, new] anchors; removed gaps collapse)."""
    if t <= anchors[0][0]: return anchors[0][1]
    for (a, b), (c, d) in zip(anchors, anchors[1:]):
        if a <= t <= c: return b if c == a else b + (d - b) * (t - a) / (c - a)
    return anchors[-1][1] + (t - anchors[-1][0])


def tone(n):
    x = BEEP_AMP * np.sin(2 * np.pi * BEEP_HZ * np.arange(n) / SR)
    f = min(int(FADE * SR), n // 2); x[:f] *= np.linspace(0, 1, f); x[n - f:] *= np.linspace(1, 0, f); return x


def write_wav(p, x):
    with wave.open(str(p), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes())


def read_wav(p):
    with wave.open(str(p), "rb") as w:
        assert w.getframerate() == SR and w.getnchannels() == 1, (w.getframerate(), w.getnchannels())
        return np.frombuffer(w.readframes(w.getnframes()), "<i2").astype(np.float32) / 32768


def main():
    vo = json.loads((HERE / "vo.json").read_text(encoding="utf-8")); maps = json.loads((OUT / "vo_p3" / "maps.json").read_text())
    result = {}
    for key, spec in LINES.items():
        take = next(t for t in vo[spec["vo_key"]] if t["file"] == spec["file"])
        W = words_of(take["alignment"]); anchors = maps[key]["map"]; total = maps[key]["dur"]
        wins = []
        for label, i0, i1 in spec["groups"]:
            s, e = W[i0][1], W[i1][2]
            gb = s - W[i0 - 1][2] if i0 > 0 else None; ga = W[i1 + 1][1] - e if i1 + 1 < len(W) else None
            s2 = s - (min(MARGIN, gb / 2) if gb is not None else 0); e2 = e + (min(MARGIN, ga / 2) if ga is not None else MARGIN)
            wins.append({"label": label, "words": " ".join(w[0] for w in W[i0:i1 + 1]), "raw": [round(s2, 3), round(e2, 3)],
                         "new": [round(to_new(anchors, s2), 3), round(to_new(anchors, e2), 3)]})
            wins[-1]["len"] = round(wins[-1]["new"][1] - wins[-1]["new"][0], 3)
        # speech segments between windows, in paced-file seconds
        segs, cur = [], 0.0
        for w in wins:
            if w["new"][0] - cur > 0.02: segs.append([round(cur, 3), w["new"][0]])
            cur = w["new"][1]
        if total - cur > 0.02: segs.append([round(cur, 3), round(total, 3)])
        for w in wins: write_wav(OUT / f"beep_{key}_{w['label']}.wav", tone(round(w["len"] * SR)))
        # preview of the edit
        x = read_wav(OUT / "vo_p3" / f"{key}.wav") if (OUT / "vo_p3" / f"{key}.wav").exists() else None
        if x is None:
            raise SystemExit(f"need {OUT / 'vo_p3' / (key + '.wav')} (paced voice, mono 48 kHz WAV)")
        y = x.copy()
        for w in wins:
            a, b = round(w["new"][0] * SR), min(len(y), round(w["new"][1] * SR)); y[a:b] = tone(b - a)
        write_wav(OUT / f"preview_{key}_masked.wav", y)
        result[key] = {"total": total, "windows": wins, "speech": segs}
        print(key, "dur", total); [print("  mask", w["label"], w["words"], "raw", w["raw"], "-> paced", w["new"], f"({w['len']} s)") for w in wins]; print("  speech", segs)
    (OUT / "vo_mask.json").write_text(json.dumps(result, indent=1))


if __name__ == "__main__":
    main()
