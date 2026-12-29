"""Word and sentence times of a take from ElevenLabs' alignment (vo.json) -> vo_words.json[take] = [[word, start, end], ...].
  python words.py nivaan_s0_2 nivaan_s1_1 ...   (prints sentences with start/end and the gap after each)"""
import json, re, sys
from pathlib import Path
HERE = Path(__file__).parent; V = json.loads((HERE / "vo.json").read_text(encoding="utf-8"))
OUT = HERE / "vo_words.json"; W = json.loads(OUT.read_text(encoding="utf-8")) if OUT.exists() else {}
for take in sys.argv[1:]:
    key, n = take.rsplit("_", 1); e = next(x for x in V[key] if x["n"] == int(n)); a = e["alignment"]
    ch, st, en = a["characters"], a["character_start_times_seconds"], a["character_end_times_seconds"]
    words, cur = [], None; tag = False
    for c, s, t in zip(ch, st, en):
        if c == "[": tag = True
        if tag:
            if c == "]": tag = False
            continue
        if c.isspace():
            if cur: words.append(cur); cur = None
            continue
        if cur is None: cur = [c, s, t]
        else: cur[0] += c; cur[2] = t
    if cur: words.append(cur)
    W[take] = [[w, round(s, 3), round(t, 3)] for w, s, t in words]
    print(f"== {take}  {len(words)} words, {words[0][1]:.2f}-{words[-1][2]:.2f}s")
    sent, s0 = [], None
    for i, (w, s, t) in enumerate(words):
        if s0 is None: s0 = s
        sent.append(w)
        if re.search(r"[.?!:]$", w) or i == len(words) - 1:
            gap = words[i + 1][1] - t if i + 1 < len(words) else 0
            print(f"  {s0:6.2f}-{t:6.2f} (+{gap:.2f})  {' '.join(sent)}"); sent, s0 = [], None
OUT.write_text(json.dumps(W, indent=0, ensure_ascii=False), encoding="utf-8")
