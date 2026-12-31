"""Film-time word cues for the stage -> stage/words.js (WORDS, SECTIONS) and vo_plan.json (what tl.py places).
Sections with a real take use its whisper word times (stt_words.json). Sections without a voice yet (owner, 29 Dec:
"skip the voiceover for now") get PLACEHOLDER times at Kishan's measured pace (estimate x 0.92, calibrated on s0/s1),
so the picture is timed sensibly; when the real takes arrive, list them in REAL and re-run: everything re-times.
  python make_timing.py"""
import json, re
from pathlib import Path
HERE = Path(__file__).parent
S = json.loads((HERE / "script_lines.json").read_text(encoding="utf-8"))
W = json.loads((HERE / "stt_words.json").read_text())
REAL = {"s0": ("robby_s0_1", 3.80), "s1": ("robby_s1_2_f108", 32.80)}   # Robby (owner 30 Dec); s1 take sped 1.08x to match his intro pace. Kishan was kishan_s0_2 / kishan_s1_1
ORDER = ["s0", "s1", "s2", "s3", "s4", "s5", "s6", "s7", "s8", "s9", "s10", "s11", "s12", "close", "cta"]
PACE = 0.92
CARD = 3.75; VO_IN_CARD = 3.25; GAP = 0.9                          # as in the sample: card [end+0.9, +3.75], voice at card start +3.25


def est(text):
    t, out = 0.0, []
    for w in text.replace("’", "'").split():
        L = len(re.sub(r"[^A-Za-z0-9]", "", w)); d = (0.12 + 0.048 * L) * PACE
        out.append([w, round(t, 3), round(t + d, 3)]); t += d
        t += (0.62 if re.search(r"[.?!:]$", w) else 0.24 if re.search(r"[,;]$", w) else 0.03) * PACE
    return out


words, plan, sections, prev_end = [], [], [], 0.0
for k in ORDER:
    card = None
    if k in REAL:
        take, start = REAL[k]; ws = [[w, s + start, e + start] for w, s, e in W[take]]
        if k == "s1": card = start - VO_IN_CARD
        plan.append({"section": k, "kind": "real", "take": take, "start": start, "trim_in": 0.0, "trim_out": None})
    else:
        if k.startswith("s"): card = prev_end + GAP; start = card + VO_IN_CARD
        elif k == "close": start = prev_end + 1.8
        else: start = prev_end + 1.0
        ws = [[w, s + start + .25, e + start + .25] for w, s, e in est(S[k]["vo"])]
        plan.append({"section": k, "kind": "placeholder", "start": round(start, 3)})
    words += [[w, round(s, 3), round(e, 3)] for w, s, e in ws]
    prev_end = ws[-1][2]
    sections.append({"k": k, "card": round(card, 3) if card else None, "start": round(ws[0][1], 3), "end": round(prev_end, 3)})
END = round(prev_end + 4.5, 2)
(HERE / "stage" / "words.js").write_text("window.WORDS = " + json.dumps(words) + ";\nwindow.SECTIONS = " + json.dumps(sections) + ";\nwindow.FILM_END = " + str(END) + ";\n")
(HERE / "vo_plan.json").write_text(json.dumps({"end": END, "plan": plan, "sections": sections}, indent=1))
for s in sections: print(f"{s['k']:6} card {s['card'] or '':>7}  voice {s['start']:7.2f}-{s['end']:7.2f}")
print("film end", END, "=", f"{int(END // 60)}:{END % 60:05.2f}")
