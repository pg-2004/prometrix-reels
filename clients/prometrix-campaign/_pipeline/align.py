"""Find each recorded frame's real scroll offset by image matching, and stitch the scrolled answer
into one tall strip (real pixels only, nothing redrawn).

  "D:/My Agent/CAST/backend/venv/Scripts/python.exe" align.py rec/take2

Writes rec/take2/offsets.json  [{file, t, s}]  s = scroll offset in CSS px (screen_y = content_y - s)
       rec/take2/canvas.png    content strip, 3x device px, rows = content y * 3
"""
import json, os, sys
import numpy as np
from PIL import Image

D = sys.argv[1]
DPR = 3
frames = json.load(open(os.path.join(D, "frames.json")))
ev = json.load(open(os.path.join(D, "events.json")))
log = json.load(open(os.path.join(D, "scroll_log.json")))


def gray(fn, step=1):
    a = np.asarray(Image.open(os.path.join(D, "frames", fn)).convert("L"), dtype=np.float32)
    return a[::step, ::step]


t0, t1 = ev["scroll_start"] - 0.3, ev["scroll_end"] + 1.0
seq = [f for f in frames if t0 <= f["t"] <= t1]
BAND = (150 * DPR, 650 * DPR)          # screen rows used for matching (clear of header and composer)

# Estimate each frame's offset from the page's own scroll log, then refine +-8 CSS px by matching
# the frame against the strip stitched so far (anchored, so no drift on blank areas).
lt = np.array([x[0] for x in log]); ls = np.array([x[1] for x in log], dtype=float)
def est(t):
    if t <= lt[0]: return 0.0 if t < ev["scroll_start"] else ls[0]
    return float(np.interp(t, lt, ls))

first = np.asarray(Image.open(os.path.join(D, "frames", seq[0]["file"])).convert("RGB"))
Hc = int((ls.max() + 844 + 50) * DPR)
canvas = np.zeros((Hc, first.shape[1], 3), np.uint8)
canvas[: first.shape[0]] = first
filled = 700 * DPR
a0, a1 = BAND
out = [{**seq[0], "s": 0.0, "err": 0.0}]
for f in seq[1:]:
    im = np.asarray(Image.open(os.path.join(D, "frames", f["file"])).convert("RGB"))
    g = im[a0:a1, ::2].mean(axis=2)
    e = int(round(est(f["t"]) * DPR))
    best, bs = None, e
    for sd in range(max(0, e - 8 * DPR), e + 8 * DPR + 1):
        if sd + a1 > filled:
            continue
        ref = canvas[sd + a0: sd + a1, ::2].mean(axis=2)
        diff = float(np.mean(np.abs(g - ref)))
        if best is None or diff < best:
            best, bs = diff, sd
    if best is None:
        bs, best = e, -1.0
    out.append({**f, "s": bs / DPR, "est": e / DPR, "err": round(best, 2)})
    r0, r1 = 100 * DPR, 700 * DPR
    canvas[bs + r0: bs + r1] = im[r0:r1]
    filled = max(filled, bs + r1)

final_log = log[-1][1]
print("matched end offset", out[-1]["s"], "scroll log end", final_log, "max err", max(o.get("err", 0) for o in out))
json.dump(out, open(os.path.join(D, "offsets.json"), "w"), indent=0)

canvas = canvas[:filled]

# When ChatGPT's layout jumps after Enter (the question bubble appears at the top). The edit cuts the
# camera on exactly this frame. Frames between Enter and this one still show the empty-chat layout.
for f in frames:
    if f["t"] > ev["send"] and gray(f["file"])[85 * DPR:140 * DPR].std() > 10:
        ev["sent_layout"] = f["t"]
        break
json.dump(ev, open(os.path.join(D, "events.json"), "w"), indent=1)
print("sent_layout", ev.get("sent_layout"))
Image.fromarray(canvas).save(os.path.join(D, "canvas.png"))
print("canvas", canvas.shape)
