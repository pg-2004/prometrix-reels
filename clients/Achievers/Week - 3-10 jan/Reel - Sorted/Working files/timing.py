"""Timing for the "Sorted." reel, from the picked voice takes. Writes stage/timing.js (window.PAIRS, window.END_T) and out/plan.json (voice starts, swings).
  python timing.py [sample|full]
Each pair: the mic arrives on the left (question fully shown) -> the voice reads the question -> the mic swings right and lands as the
full stop of "Sorted." -> hold -> swings left to the next question. The last pair is the end card ("WhatsApp karo" + mic as full stop)."""
import json, sys
from pathlib import Path
HERE = Path(__file__).parent
PICK = {"q1": "aarush_q1_2", "q2": "aarush_q2_1", "q3": "aarush_q3d_1", "q4": "aarush_q4_2", "q5": "aarush_q5_2",
        "q6": "aarush_q6_1", "q7": "aarush_q7_2", "end": "aarush_end_2"}
TEXT = {"q1": "Podcast?", "q2": "Lights?", "q3": "Achhe mics?", "q4": "Camera bhi?", "q5": "Guest ke saath record karna hai?",
        "q6": "Recording ki files usi din chahiye?", "q7": "Podcast shuru karna hai... par setup nahi hai?"}
SWING, HOLD, GAP = 0.5, 0.6, 0.12    # swing time, "Sorted." hold, voice end -> swing start

def speech(take):                     # spoken length from the ElevenLabs alignment
    d = json.loads((HERE / "vo.json").read_text(encoding="utf-8"))
    key, n = take.rsplit("_", 1)
    e = next(x for x in d[key] if str(x["n"]) == n)
    return e["alignment"]["character_end_times_seconds"][-1]

kind = sys.argv[1] if len(sys.argv) > 1 else "full"
keys = ["q1", "q2", "q3"] if kind == "sample" else ["q1", "q2", "q3", "q4", "q5", "q6", "q7"]
t = 0.35; pairs = []; vo = []
for k in keys:
    d = speech(PICK[k]); vo.append([PICK[k], round(t + 0.05, 3)])
    go = t + 0.05 + d + GAP                                       # swing right after the question is said
    pairs.append({"q": TEXT[k], "a": "Sorted", "show": round(t, 3), "go": round(go, 3), "land": round(go + SWING, 3)})
    t = go + SWING + HOLD + SWING                                 # back on the left: next question shown
if kind == "sample":
    end_t = pairs[-1]["land"] + 1.4
else:
    # end card: swing left onto an empty line, voice "WhatsApp karo." as the mic swings back and lands as its full stop
    d = speech(PICK["end"]); go = t + 0.1
    vo.append([PICK["end"], round(go + 0.05, 3)])
    pairs.append({"q": "", "a": "WhatsApp karo", "show": round(t, 3), "go": round(go, 3), "land": round(go + SWING, 3), "end": True})
    end_t = go + SWING + 3.6
(HERE / "stage" / "timing.js").write_text(f"window.PAIRS={json.dumps(pairs, ensure_ascii=False)};\nwindow.SWING={SWING};window.END_T={end_t:.3f};\n", encoding="utf-8")
(HERE / "out").mkdir(exist_ok=True)
(HERE / "out" / f"plan_{kind}.json").write_text(json.dumps({"vo": vo, "pairs": pairs, "end": round(end_t, 3)}, indent=1))
print(kind, "end", round(end_t, 2)); [print(p["q"] or p["a"], p["show"], p["go"], p["land"]) for p in pairs]
