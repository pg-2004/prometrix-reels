"""Timing for the Prometrix "Countdown to 2027" reel, from the picked voice takes. Writes stage/timing.js and out/plan_<kind>.json.
  python timing.py [sample|full]
Intro (title + voice) -> 10 beats: the number lands as the voice says it; the cyan logo bar rises and wipes the number into the
agent's NAME exactly when the voice says the name, then rests as its full stop; the job line fades in -> 0: the four logo bars rise,
burst into bar-fireworks and settle as the full stop of "2027." with "Happy New Year!" -> end card (logo, line, Demo book kijiye).
The voice plays at VSPEED (CAST audio speed, pitch kept), so every alignment time is divided by it."""
import json, sys
from pathlib import Path
HERE = Path(__file__).parent
VSPEED = 1.1
PICK = {"intro": "aarush_intro_2", "a10": "aarush_a10_2", "a9": "aarush_a9_2", "a8": "aarush_a8b_1", "a7": "aarush_a7_1", "a6": "aarush_a6_2",
        "a5": "aarush_a5_1", "a4": "aarush_a4_1", "a3": "aarush_a3_1", "a2": "aarush_a2_1", "a1": "aarush_a1_1", "zero": "aarush_zero_2", "cta": "aarush_cta_1"}
AGENTS = [  # key, number, NAME on screen, the word the voice says it with, job line (prometrix.ai/agents, 31 Dec)
    ("a10", 10, "LexAI", "Lex", "Legal drafting · Delhi High Court"),
    ("a9", 9, "VIDYA", "Vidya", "Coaching institute, aapki awaaz pe"),
    ("a8", 8, "CAST", "Cast", "Podcast: script se publish tak"),
    ("a7", 7, "PRISM", "Prism", "Text · image · video · PDF · code"),
    ("a6", 6, "CRM", "CRM", "Leads & follow-ups.\nKoi number invent nahi."),
    ("a5", 5, "VOXA", "Voxa", "Calls uthaye, leads qualify kare"),
    ("a4", 4, "NEXUS", "Nexus", "13 platforms. Ek conversation."),
    ("a3", 3, "FLARE", "Flare", "Reels · captions · hashtags"),
    ("a2", 2, "REACH", "Reach", "SEO & organic growth"),
    ("a1", 1, "BEACON", "Beacon", "Google + AI search pe\naapki local presence"),
]
HOLD = 0.28          # after the line ends, before the next number lands
VO = json.loads((HERE / "vo.json").read_text(encoding="utf-8"))
SB = json.loads((HERE / "out" / "speech_bounds.json").read_text())

def take(k):
    key, n = PICK[k].rsplit("_", 1); e = next(x for x in VO[key] if str(x["n"]) == n)["alignment"]
    return "".join(e["characters"]), e["character_start_times_seconds"]

def word_at(k, word):                     # when the voice starts `word`, in reel seconds after the take starts
    s, st = take(k); i = s.find(word); assert i >= 0, (k, word); return st[i] / VSPEED

def length(k):                            # spoken length at VSPEED (speech end from the loudness envelope)
    return SB[PICK[k].split("_", 1)[1]][1] / VSPEED

kind = sys.argv[1] if len(sys.argv) > 1 else "full"
agents = AGENTS[:3] if kind == "sample" else AGENTS
vo = []; beats = []
t = 0.3; vo.append([PICK["intro"], t]); intro_end = t + length("intro") + 0.35
t = intro_end
for k, num, name, word, job in agents:
    v = t + 0.04; vo.append([PICK[k], round(v, 3)])
    na = v + word_at(k, word)
    end = v + length(k) + HOLD
    beats.append({"k": k, "num": num, "name": name, "job": job, "at": round(t, 3), "name_at": round(na, 3), "end": round(end, 3)})
    t = end
cue = {"intro_end": round(intro_end, 3), "beats": beats}
if kind == "sample":
    end_t = t + 0.6
else:
    z0 = t; burst = z0 + 0.75; land = burst + 0.35            # "0" holds, the bars rise and burst, "2027." lands
    v = land - 0.05; vo.append([PICK["zero"], round(v, 3)])
    sub = v + word_at("zero", "Twenty")                      # "...आपकी team में AI भी" line on screen with the voice
    e0 = v + length("zero") + 0.45                           # end card
    vc = e0 + 0.45; vo.append([PICK["cta"], round(vc, 3)])
    end_t = vc + length("cta") + 2.6
    cue.update({"z0": round(z0, 3), "burst": round(burst, 3), "land": round(land, 3), "sub": round(sub, 3), "e0": round(e0, 3), "cta": round(vc, 3)})
cue["END"] = round(end_t, 3)
(HERE / "stage" / "timing.js").write_text("window.CUE=" + json.dumps(cue, ensure_ascii=False) + ";\n", encoding="utf-8")
(HERE / "out").mkdir(exist_ok=True)
(HERE / "out" / f"plan_{kind}.json").write_text(json.dumps({"vo": vo, "vspeed": VSPEED, "cue": cue, "end": round(end_t, 3)}, indent=1, ensure_ascii=False), encoding="utf-8")
print(kind, "end", round(end_t, 2), "| intro_end", round(intro_end, 2))
for b in beats: print(f"{b['num']:>2} {b['name']:<7} at {b['at']:6.2f}  name {b['name_at']:6.2f}  end {b['end']:6.2f}")
if kind != "sample": print({k: cue[k] for k in ("z0", "burst", "land", "sub", "e0", "cta")})
