"""Timing for "Countdown to 2027", pendulum version (owner 31 Dec: "just like Achievers Studio's Sorted reel ... in place of Sorted show
the countdown number, on each turn one agent name ... a bulb at the end of the string, changing its light on each full oscillation").
  python timing.py [sample|full]   -> stage/timing.js (window.PAIRS, SWING, END_T, FINAL) and out/plan_<kind>.json
Each pair works like "Sorted.": the bulb waits on the left with the pair's line on the right of the string (the title, then one agent's
name and job) while the voice says it; the bulb swings right, wipes it into the next countdown NUMBER and lands as its full stop, the voice
says the number, and the bulb's light changes colour. The last pair lands "2027." with Happy New Year!, then Demo book kijiye.
Every voice take is split at the quiet gap after the number (out/split.json, checked by transcription): the number half plays as the bulb
lands on it, the name half when that agent swings in. The voice plays at VSPEED (CAST audio speed, pitch kept)."""
import json, sys
from pathlib import Path
HERE = Path(__file__).parent
VSPEED = 1.1; SWING = 0.5; GAP = 0.12; LEAD = 0.04
AGENTS = [  # number, NAME, job line (prometrix.ai/agents, 31 Dec), take key in out/split.json
    (10, "LexAI", "Legal drafting · Delhi High Court", "a10"),
    (9, "VIDYA", "Coaching institute, aapki awaaz pe", "a9"),
    (8, "CAST", "Podcast: script se publish tak", "a8"),
    (7, "PRISM", "Text · image · video · PDF · code", "a7"),
    (6, "CRM", "Leads & follow-ups.\nKoi number invent nahi.", "a6"),
    (5, "VOXA", "Calls uthaye, leads qualify kare", "a5"),
    (4, "NEXUS", "13 platforms. Ek conversation.", "a4"),
    (3, "FLARE", "Reels · captions · hashtags", "a3"),
    (2, "REACH", "SEO & organic growth", "a2"),
    (1, "BEACON", "Google + AI search pe\naapki local presence", "a1"),
]
SPLIT = json.loads((HERE / "out" / "split.json").read_text()); SB = json.loads((HERE / "out" / "speech_bounds.json").read_text())
FILE = {"intro": "aarush_intro_2", "zero": "aarush_zero_2", "cta": "aarush_cta_1"}
spoken = lambda k: SB[FILE[k].split("_", 1)[1]][1] / VSPEED

kind = sys.argv[1] if len(sys.argv) > 1 else "full"
agents = AGENTS[:3] if kind == "sample" else AGENTS
vo = []          # [take, start, trim_in, trim_out]  (trim times in the file's own seconds)
pairs = []
# pair 0: title on the right of the string, the bulb swings in "10."
t = 0.35; vo.append([FILE["intro"], round(t + 0.05, 3), 0.0, None])
go = t + 0.05 + spoken("intro") + GAP
pairs.append({"q": {"title": "Countdown to 2027", "sub": "10 AI agents for your business"}, "a": str(agents[0][0]), "back": None, "show": round(t, 3),
              "go": round(go, 3), "land": round(go + SWING, 3)})
for i, (num, name, job, k) in enumerate(agents):
    sp = SPLIT[k]; land = pairs[-1]["land"]
    vo.append([sp["take"], round(land - LEAD, 3), 0.0, sp["cut"]])                       # the number, as the bulb lands on it
    back = land + max(0.5, sp["num_end"] / VSPEED + 0.15)                                  # then the bulb swings back left
    show = back + SWING
    v = show - (sp["name_start"] - sp["cut"]) / VSPEED                                     # the name is said as the swing ends
    vo.append([sp["take"], round(v, 3), sp["cut"], None])
    go = v + (sp["end"] - sp["cut"]) / VSPEED + GAP
    last = i == len(agents) - 1
    nxt = ("2027" if kind == "full" else "") if last else str(agents[i + 1][0])
    pairs.append({"q": {"name": name, "job": job}, "a": nxt, "back": round(back, 3), "show": round(show, 3), "go": round(go, 3), "land": round(go + SWING, 3)})
final = None
if kind == "sample":
    pairs[-1]["a"] = ""; pairs[-1].pop("go"); pairs[-1].pop("land"); end_t = go + 0.3     # the sample stops on CAST's line
else:
    L = pairs[-1]["land"]; vz = L - 0.05; vo.append([FILE["zero"], round(vz, 3), 0.0, None])
    vc = vz + spoken("zero") + 0.35; vo.append([FILE["cta"], round(vc, 3), 0.0, None])
    end_t = vc + spoken("cta") + 2.4
    final = {"hny": round(L + 0.15, 3), "cta": round(vc, 3), "url": round(vc + 0.45, 3)}
(HERE / "stage" / "timing.js").write_text(f"window.PAIRS={json.dumps(pairs, ensure_ascii=False)};\nwindow.SWING={SWING};window.END_T={end_t:.3f};window.FINAL={json.dumps(final)};\n", encoding="utf-8")
(HERE / "out").mkdir(exist_ok=True)
(HERE / "out" / f"plan_{kind}.json").write_text(json.dumps({"vo": vo, "vspeed": VSPEED, "pairs": pairs, "final": final, "end": round(end_t, 3)}, indent=1, ensure_ascii=False), encoding="utf-8")
print(kind, "end", round(end_t, 2))
for p in pairs: print(f"{(p['q'].get('name') or p['q'].get('title')):<18} show {p['show']:6.2f}  go {p.get('go', 0):6.2f}  land {p.get('land', 0):6.2f}  -> {p['a']}")
