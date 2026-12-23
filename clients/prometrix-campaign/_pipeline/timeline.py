"""v2 (17 Dec 2026, owner: "improve it, sales perspective, good music, in my CAST Reel Lab").
Builds plan_<W>x<H>.json: for every output frame, which real recorded frame to show, where the camera is,
which boxes are on, what the top bar says, and the hook / panel / end-card state. The stage
(stage/ai_test.html) only draws what this says.

  python timeline.py rec/take4 [W H]     (1080 1350 = 4:5 for WhatsApp; 1080 1920 = 9:16 for the CAST project)
"""
import bisect, json, math, os, re, sys

D = sys.argv[1]
LOCALITY = sys.argv[2]
OW, OH = 1080, 1920                       # 9:16: the only shape Reel Lab can make (all words are CAST text items)
FPS = 30
from cohort import C
SPECIALTY_PLURAL = sys.argv[3] if len(sys.argv) > 3 else C["plural"]   # "skin practices" when ChatGPT also names clinics
HOOK_LABEL = f"{LOCALITY.upper()} \u00b7 {C['hook']}"
ASKED = "We asked ChatGPT\u2026"
# music beats (music/beats.npy: 92 BPM track, half-beats every 0.325 s from 0.186 s); key cuts snap to them
BEAT0, BEAT = 0.186, 0.325


def snap(t):
    return round(BEAT0 + round((t - BEAT0) / BEAT) * BEAT, 4)


frames = json.load(open(os.path.join(D, "frames.json")))
ev = json.load(open(os.path.join(D, "events.json")))
offs = {o["file"]: o["s"] for o in json.load(open(os.path.join(D, "offsets.json")))}
layout = json.load(open(os.path.join(D, "layout.json"), encoding="utf-8"))
_d = ev["recorded_at"][:10].split("-")
RECORDED = f"Recorded {int(_d[2])} {['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'][int(_d[1])-1]} {_d[0]} \u00b7 Delhi"

# ---- the recommended names: boxes in content CSS px, from the page's own layout --------------
# Single-specialty answers number the names 1, 2, 3. A combined cohort (Eye & ENT) comes back in sections, each
# numbered from 1 under a heading, and often with no numbers at all (just "Dr. ..."). So a name row is a bare
# "N." or "Dr."/"Dr" at the list indent; a "Dr." within 120 px under a number is the same doctor; a repeat of the
# same surname is the same doctor (clinic line). n is the running count on screen.
def _row(it):
    return [x for x in layout["items"] if abs(x["y"] - it["y"]) < 3 and x["x"] >= it["x"] and x["tag"] != "IMG"]


anchors = sorted((it for it in layout["items"]
                  if ((re.fullmatch(r"(\d+\.|Dr\.?)", (it["own"] or "").strip()) and 125 <= it["x"] <= 260)
                      or (C.get("combined") and re.fullmatch(r"\d+\.", (it["own"] or "").strip()) and 10 <= it["x"] < 125
                          and any(re.match(r"Dr\b", x["own"] or "") for x in layout["items"] if abs(x["y"] - it["y"]) < 3 and x["x"] > it["x"]))
                      or (C.get("combined") and re.match(r"(Dr\b|Prof\.)", it["own"] or "") and len(it["own"]) < 110 and "|" not in it["own"]
                          and it["tag"] in ("SPAN", "STRONG", "B", "H3", "H4", "P", "LI", "A", "DIV") and 20 <= it["x"] <= 260 and it["w"] > 40))
                  and it["y"] < layout["msgBottom"] - 200), key=lambda it: it["y"])
if C.get("combined"):
    groups = []
    for it in anchors:
        if groups and it["y"] - groups[-1][-1]["y"] < 120:
            groups[-1].append(it)
        else:
            groups.append([it])
    names, seen = [], []
    for g in groups:
        it = g[0]
        row = _row(it)
        lab = " ".join(x["own"] for x in (row[1:] if re.fullmatch(r"\d+\.", it["own"]) else row) if x["own"])
        for x in g[1:]:
            lab += " " + " ".join(y["own"] for y in _row(x))
        toks = set(re.findall(r"[a-z]{3,}", lab.lower())) - {"the", "and", "clinic", "centre", "center", "eye", "ent", "hospital", "care"}
        if toks and any(len(toks & p) >= 2 or toks <= p or p <= toks for p in seen if p):
            continue
        seen.append(toks)
        names.append({"n": len(names) + 1, "label": lab.strip(),
                      "x0": it["x"] - 7, "x1": max(x["x"] + x["w"] for x in row) + 7,
                      "y0": it["y"] - 6, "y1": it["y"] + it["h"] + 6})
    # the written list ends at a gap of > 450 px after 3+ names (what follows is the map card / sources, not the answer)
    cut = []
    for b in names:
        gaps = sorted(cut[k + 1]["y0"] - cut[k]["y0"] for k in range(len(cut) - 1))
        if len(cut) >= 3 and b["y0"] - cut[-1]["y0"] > max(450, 1.8 * gaps[len(gaps) // 2]):
            break
        cut.append(b)
    names = [dict(b, n=k + 1) for k, b in enumerate(cut)]
else:
    names = []
    for it in layout["items"]:
        if re.fullmatch(r"\d+\.", it["own"] or "") and it["x"] > 50:
            row = [x for x in layout["items"] if abs(x["y"] - it["y"]) < 3 and x["x"] >= it["x"] and x["tag"] != "IMG"]
            names.append({"n": int(it["own"][:-1]), "label": " ".join(x["own"] for x in row[1:]),
                          "x0": it["x"] - 7, "x1": max(x["x"] + x["w"] for x in row) + 7,
                          "y0": it["y"] - 6, "y1": it["y"] + it["h"] + 6})
    names.sort(key=lambda b: b["y0"])
    seq = []                               # the real list is 1, 2, 3... in order (a phone number's "28073." is not a name)
    for b in names:
        if b["n"] == len(seq) + 1:
            seq.append(b)
    names = seq
N = len(names)
if N == 1:
    SPECIALTY_PLURAL = re.sub(r"practices$", "practice", SPECIALTY_PLURAL)

BAR_H = round(OH * 0.15)
K_LIVE = OW / 390.0                       # the phone screen fills the width
WIN = OH / K_LIVE                         # visible screen height in CSS px
BAR_CSS = BAR_H / K_LIVE
WY_EMPTY = 180 - (WIN - 487) / 2          # empty chat: title + composer in the middle
WY_SENT = min(0.0, 82 - BAR_CSS)          # after send: the question bubble just under the bar
WY_SCROLL = min(100.0, 722 - WIN)         # scroll: stay clear of ChatGPT's composer and its down-arrow

# ---- time map: output seconds -> source seconds (piecewise linear) ----------------------------
TE, SEND, AF = ev["type_end"], ev["send"], ev["answer_first"]
SS, SE = ev["scroll_start"], ev["scroll_end"]
T_HOOK = snap(1.8)                        # hook card, then it slides away on a beat
T0 = T_HOOK
seg = [  # (out_start, out_end, src_start, src_end)
    (T0 + 0.00, T0 + 1.10, 0.80, 2.90),          # empty chat
    (T0 + 1.10, T0 + 3.60, 2.90, TE + 0.10),     # typing, sped up
    (T0 + 3.60, T0 + 4.20, TE + 0.10, SEND - 0.02),  # the whole question, readable
    (T0 + 4.20, T0 + 5.60, SEND - 0.02, AF - 0.20),  # sent, searching the web
    (T0 + 5.60, T0 + 7.30, AF - 0.20, AF + 1.60),    # the answer appears (1x)
    (T0 + 7.30, T0 + 7.70, AF + 1.60, SS),           # settle
    (T0 + 7.70, T0 + 13.50, SS, SE + 0.3),           # one real scroll through the list
]
T_SEND = T0 + 4.20
T_ANS = T0 + 5.60
T_SCROLL0 = T0 + 7.70
T_SCROLL_END = T0 + 13.50
T_HOLD_END = T_SCROLL_END + 0.35
T_PULL_END = snap(T_HOLD_END + 1.15)      # whole list on screen; key line + panel land on a beat
T_KEY_END = snap(T_PULL_END + 3.6)
T_END_IN = T_KEY_END + 0.45               # end card wipes up
T_TOTAL = round(T_END_IN + 4.8, 2)


def src_time(t):
    for a, b, sa, sb in seg:
        if a <= t < b:
            return sa + (t - a) / (b - a) * (sb - sa)
    return 0.80 if t < seg[0][0] else SE + 0.3


ftimes = [f["t"] for f in frames]


def frame_at(ts, blend):
    i = max(0, bisect.bisect_right(ftimes, ts) - 1)
    f0 = frames[i]
    if blend and i + 1 < len(frames):
        f1 = frames[i + 1]
        a = min(1, max(0, (ts - f0["t"]) / max(1e-6, f1["t"] - f0["t"])))
        return f0["file"], f1["file"], a
    return f0["file"], None, 0.0


def ease(x):
    x = min(1, max(0, x))
    return x * x * (3 - 2 * x)


def lerp(a, b, x):
    return a + (b - a) * x


SENT_T = ev["sent_layout"]          # set by align.py: the frame where the question bubble appears


def wy_at(t, f_t):
    """Camera top. It cuts (no move) on the very frame where ChatGPT's layout jumps after sending,
    so the question bubble never slides under the bar."""
    if f_t < SENT_T:
        return WY_EMPTY
    if t < T_SCROLL0:
        return lerp(WY_SENT, WY_SCROLL, ease((t - (T_ANS + 0.5)) / 1.9))
    return WY_SCROLL


# overview: the whole list on the left, the result panel on the right
LIST_TOP = names[0]["y0"] - 60
LIST_BOT = names[-1]["y1"] + 30
K_OV = min((OH - BAR_H - 60) / (LIST_BOT - LIST_TOP), K_LIVE, 1.25)   # leave room for the panel
MARGIN = 44
STRIP_W = 390 * K_OV
STRIP_CX = MARGIN + STRIP_W / 2
PANEL = {"x": MARGIN + STRIP_W + 36, "w": OW - (MARGIN + STRIP_W + 36) - MARGIN}


def cam_overview(push):
    k = K_OV * (1 + 0.04 * push)
    cy = (LIST_TOP + LIST_BOT) / 2
    oy = BAR_H + (OH - BAR_H) / 2
    return k, 195 - STRIP_CX / k, cy - oy / k


plan, pop_t, last_live, item_last = [], {}, None, None
for fi in range(int(round(T_TOTAL * FPS))):
    t = fi / FPS
    item = {"t": round(t, 4)}
    # ---- picture -------------------------------------------------------------------------
    if t < T_SCROLL_END:
        ts = src_time(t)
        f0, f1, a = frame_at(ts, T_ANS <= t < T_ANS + 1.7)
        s = offs.get(f0, 0.0) if ts >= SS else 0.0
        wy = wy_at(t, next(x["t"] for x in frames if x["file"] == f0))
        item.update(mode="frame", f0=f0, f1=f1, a=round(a, 3), s=s, k=K_LIVE, X0=0.0, Y0=s + wy)
    elif t < T_HOLD_END:
        item.update({k: item_last[k] for k in ("mode", "f0", "f1", "a", "s", "k", "X0", "Y0")})
    else:
        k1, X1, Y1 = cam_overview(0)
        if t < T_PULL_END:
            x = ease((t - T_HOLD_END) / (T_PULL_END - T_HOLD_END))
            k0, X0, Y0 = last_live["k"], last_live["X0"], last_live["Y0"]
            c0 = (X0 + OW / 2 / k0, Y0 + OH / 2 / k0)
            c1 = (X1 + OW / 2 / k1, Y1 + OH / 2 / k1)
            k = math.exp(lerp(math.log(k0), math.log(k1), x))
            cx, cy = lerp(c0[0], c1[0], x), lerp(c0[1], c1[1], x)
            item.update(mode="strip", k=k, X0=cx - OW / 2 / k, Y0=cy - OH / 2 / k)
        else:
            k, X0, Y0 = cam_overview(ease((t - T_PULL_END) / (T_END_IN - T_PULL_END)))
            item.update(mode="strip", k=k, X0=X0, Y0=Y0)
    # ---- boxes: each one appears when its name is well inside the window ------------------
    on = []
    for b in names:
        if b["n"] in pop_t:
            on.append({"n": b["n"], "p": round(min(1, (t - pop_t[b["n"]]) / 0.25), 3)})
        elif item["mode"] == "frame" and t >= T_SCROLL0 and b["y1"] - item["s"] <= WY_SCROLL + WIN * 0.80:
            pop_t[b["n"]] = t
            on.append({"n": b["n"], "p": 0.0})
    item["boxes"] = on
    # ---- top bar ---------------------------------------------------------------------------
    if t < T_HOOK:
        text = ""
    elif t < T_SEND:
        text = ASKED
    elif t < T_ANS:
        text = f"…for {LOCALITY}"
    elif t < T_SCROLL0:
        text = ""
    elif t < T_PULL_END:
        text = f"{N} {SPECIALTY_PLURAL} recommended"
    else:
        text = "Your clinic isn’t one of them."
    item["bar"] = text
    # ---- hook card (slides up on a beat), result panel, end card ---------------------------
    item["hook"] = round(1 - ease((t - T_HOOK) / 0.40), 4) if t < T_HOOK + 0.40 else 0.0
    item["hook_t"] = round(t, 3)
    item["panel"] = round(t - T_PULL_END, 3) if t >= T_PULL_END else -1
    item["end"] = round(ease((t - T_KEY_END) / (T_END_IN - T_KEY_END)), 3) if t >= T_KEY_END else 0.0
    item["end_t"] = round(t - T_END_IN, 3) if t >= T_KEY_END else -9
    plan.append(item)
    item_last = item
    if item["mode"] == "frame":
        last_live = item

from texts import build_texts
geo = build_texts(dict(OW=OW, OH=OH, BAR_H=BAR_H, N=N, LOCALITY=LOCALITY, SPECIALTY=SPECIALTY_PLURAL, HOOK_LABEL=HOOK_LABEL,
                       ASKED=ASKED, RECORDED=RECORDED, PANEL=PANEL, T_HOOK=T_HOOK, T_SEND=T_SEND, T_ANS=T_ANS,
                       T_SCROLL0=T_SCROLL0, T_PULL_END=T_PULL_END, T_KEY_END=T_KEY_END, T_END_IN=T_END_IN, T_TOTAL=T_TOTAL))
out = {"W": OW, "H": OH, "FPS": FPS, "BAR_H": BAR_H, "names": names, "frames_dir": "frames",
       "strip": "canvas.png", "n": N, "panel_geo": geo["panel_geo"], "end_geo": geo["end_geo"], "plan": plan}
json.dump(out, open(os.path.join(D, f"plan_{OW}x{OH}.json"), "w"), indent=0)
json.dump({"texts": geo["texts"], "frames": len(plan), "seconds": T_TOTAL, "n": N}, open(os.path.join(D, "texts.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(f"{OW}x{OH}: frames {len(plan)} seconds {T_TOTAL} names {N} texts {len(geo['texts'])} pops", {k: round(v, 2) for k, v in pop_t.items()})
