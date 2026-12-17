"""Build plan.json: for every output frame, which real recorded frame to show, where the camera is,
which boxes are on, what the top bar says. The stage (stage/ai_test.html) only draws what this says.

  python timeline.py rec/take4 [W H]     (default 1080 1350 = 4:5)
"""
import json, math, os, sys

D = sys.argv[1]
# ---- per clip: what the bar says (keep every line under 40 characters) -----------------------
LOCALITY = "Defence Colony"
SPECIALTY_PLURAL = "dermatologists"
RECORDED = "Recorded 17 Dec 2026 \u00b7 Delhi"     # the true date of the recording
ASKED = "We asked ChatGPT\u2026"                   # Gemini variant: "We asked Google's Gemini\u2026"
OW, OH = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (1080, 1350)
FPS = 30
frames = json.load(open(os.path.join(D, "frames.json")))
ev = json.load(open(os.path.join(D, "events.json")))
offs = {o["file"]: o["s"] for o in json.load(open(os.path.join(D, "offsets.json")))}
layout = json.load(open(os.path.join(D, "layout.json"), encoding="utf-8"))

# ---- the recommended names: boxes in content CSS px, from the page's own layout --------------
import re
names = []
for it in layout["items"]:
    if re.fullmatch(r"\d+\.", it["own"] or "") and it["x"] > 50:
        row = [x for x in layout["items"] if abs(x["y"] - it["y"]) < 3 and x["x"] >= it["x"] and x["tag"] != "IMG"]
        names.append({"n": int(it["own"][:-1]), "label": " ".join(x["own"] for x in row[1:]),
                      "x0": it["x"] - 7, "x1": max(x["x"] + x["w"] for x in row) + 7,
                      "y0": it["y"] - 6, "y1": it["y"] + it["h"] + 6})
names.sort(key=lambda b: b["n"])
N = len(names)

BAR_H = round(OH * 0.15)
K_LIVE = OW / 390.0                       # the phone screen fills the width
WIN = OH / K_LIVE                         # visible screen height in CSS px

# ---- time map: output seconds -> source seconds (piecewise linear) ----------------------------
TS, TE, SEND, AF = ev["type_start"], ev["type_end"], ev["send"], ev["answer_first"]
SS, SE = ev["scroll_start"], ev["scroll_end"]
seg = [  # (out_start, out_end, src_start, src_end)
    (0.00, 2.00, 0.80, 2.80),             # empty chat
    (2.00, 4.90, 2.90, TE + 0.10),        # typing, sped up
    (4.90, 5.60, TE + 0.10, SEND - 0.02), # the whole question, readable
    (5.60, 7.10, SEND - 0.02, AF - 0.20), # sent, searching the web
    (7.10, 8.90, AF - 0.20, AF + 1.60),   # the answer appears (1x)
    (8.90, 9.50, AF + 1.60, SS),          # settle
    (9.50, 16.00, SS, SE + 0.3),          # one real scroll through the list
]
T_SCROLL_END = 16.00
T_HOLD_END = 16.40
T_PULL_END = 17.60
T_KEY_END = 20.80
T_END_IN = 21.30
T_TOTAL = 24.30


def src_time(t):
    for a, b, sa, sb in seg:
        if a <= t < b:
            return sa + (t - a) / (b - a) * (sb - sa)
    return SE + 0.3


ftimes = [f["t"] for f in frames]


def frame_at(ts, blend):
    import bisect
    i = max(0, bisect.bisect_right(ftimes, ts) - 1)
    f0 = frames[i]
    if blend and i + 1 < len(frames):
        f1 = frames[i + 1]
        a = (ts - f0["t"]) / max(1e-6, f1["t"] - f0["t"])
        a = min(1, max(0, a))
        return f0["file"], f1["file"], a
    return f0["file"], None, 0.0


def ease(x):
    x = min(1, max(0, x))
    return x * x * (3 - 2 * x)


def lerp(a, b, x):
    return a + (b - a) * x


# camera top (screen CSS y) while showing live frames
def wy_at(t):
    if t < 5.60:
        return 180.0
    if t < 6.30:
        return lerp(180.0, 0.0, ease((t - 5.60) / 0.70))
    if t < 9.50:
        return lerp(0.0, 100.0, ease((t - 7.6) / 1.9))
    return 100.0


# overview: the whole list in the area under the bar
LIST_TOP = names[0]["y0"] - 60
LIST_BOT = names[-1]["y1"] + 30
K_OV = (OH - BAR_H - 40) / (LIST_BOT - LIST_TOP)
K_OV = min(K_OV, K_LIVE)


def cam_overview(push):
    k = K_OV * (1 + 0.05 * push)
    cy = (LIST_TOP + LIST_BOT) / 2
    oy = BAR_H + (OH - BAR_H) / 2
    return k, 195 - (OW / 2) / k, cy - oy / k


plan = []
pop_t = {}
for fi in range(int(round(T_TOTAL * FPS))):
    t = fi / FPS
    item = {"t": round(t, 4)}
    # ---- picture -------------------------------------------------------------------------
    if t < T_SCROLL_END:
        ts = src_time(t)
        blend = 7.10 <= t < 8.90
        f0, f1, a = frame_at(ts, blend)
        s = offs.get(f0, 0.0 if ts < SS else offs.get(f0, 0.0))
        if ts >= SS and f0 not in offs:
            s = 0.0
        wy = wy_at(t)
        item.update(mode="frame", f0=f0, f1=f1, a=round(a, 3), s=s,
                    k=K_LIVE, X0=0.0, Y0=s + wy)
    else:
        last = item_last
        if t < T_HOLD_END:
            item.update({k: last[k] for k in ("mode", "f0", "f1", "a", "s", "k", "X0", "Y0")})
        else:
            # pull back from the live view to the whole list (on the stitched real strip)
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
                push = ease((t - T_PULL_END) / (T_END_IN + 1.0 - T_PULL_END))
                k, X0, Y0 = cam_overview(push)
                item.update(mode="strip", k=k, X0=X0, Y0=Y0)
    # ---- boxes: each one appears when its name is well inside the window ------------------
    on = []
    for b in names:
        if b["n"] in pop_t:
            on.append({"n": b["n"], "p": round(min(1, (t - pop_t[b["n"]]) / 0.25), 3)})
            continue
        if item.get("mode") == "frame" and t >= 9.50:
            scr = b["y1"] - item["s"]                    # bottom of the name on the phone screen
            if scr <= 100 + WIN * 0.80:
                pop_t[b["n"]] = t
                on.append({"n": b["n"], "p": 0.0})
    item["boxes"] = on
    # ---- top bar ---------------------------------------------------------------------------
    if t < 5.60:
        text = "We asked ChatGPT…"
    elif t < 7.10:
        text = "…for Defence Colony"
    elif t < 9.50:
        text = ""
    elif t < T_PULL_END:
        text = f"{N} {SPECIALTY_PLURAL} recommended"
    else:
        text = "Your clinic isn’t one of them."
    item["bar"] = text
    item["end"] = round(ease((t - T_KEY_END) / (T_END_IN - T_KEY_END)), 3) if t >= T_KEY_END else 0.0
    plan.append(item)
    item_last = item
    if item.get("mode") == "frame":
        last_live = item

out = {"W": OW, "H": OH, "FPS": FPS, "BAR_H": BAR_H, "names": names, "frames_dir": "frames",
       "strip": "canvas.png", "recorded": "Recorded 17 Dec 2026 · Delhi", "plan": plan}
json.dump(out, open(os.path.join(D, f"plan_{OW}x{OH}.json"), "w"), indent=0)
print("frames", len(plan), "seconds", T_TOTAL, "names", [(b["n"], b["label"]) for b in names],
      "pops", pop_t, "K_OV", round(K_OV, 3))
