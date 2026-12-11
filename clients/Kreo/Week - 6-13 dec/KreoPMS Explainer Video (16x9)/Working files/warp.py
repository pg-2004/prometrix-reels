"""One pacing rule for the whole film: old stage time -> new, from the paced VO (OUTDIR/maps.json).
Writes stage/warp.js + out/warp.json (vo entries carry the upload key)."""
import json, os
OD = os.environ.get("OUTDIR", "out/vo_p3"); PREFIX = os.environ.get("PREFIX", "p3_")
M = json.load(open(f"{OD}/maps.json"))
XC = 28.0; N8 = 64.0 + XC; END_OLD = 72.0 + XC
LINES = [("nivaan_n1_1", 1.2), ("nivaan_p2_2", 7.15), ("nivaan_p3_1", 13.6), ("nivaan_p4_1", 19.2), ("nivaan_p5_1", 26.0), ("kanika_r1_2", 30.6),
         ("nivaan_n5_1", 45.6), ("nivaan_p7_4", 53.0), ("nivaan_p8_1", 58.6), ("nivaan_n9_2", 65.0), ("nivaan_p10_2", 71.3), ("nivaan_n10_2", 75.3),
         ("nivaan_n12_6", 83.0), ("nivaan_p13_2", N8)]
GAP0 = float(os.environ.get("GAP0", 0.4)); GAPK = float(os.environ.get("GAPK", 0.5)); LEAD = 0.8
def gap(g): return max(GAP0, GAP0 + GAPK * (g - GAP0))
anchors = [[0.0, 0.0]]; vo = []; pe_old = pe_new = None
for name, s_old in LINES:
    mp = M[name]["map"]; a0 = s_old + mp[0][0]
    p = LEAD if pe_old is None else pe_new + gap(a0 - pe_old)
    for o, n in mp: anchors.append([round(s_old + o, 4), round(p + n, 4)])
    vo.append([PREFIX + name, round(p, 3)]); pe_old, pe_new = s_old + mp[-1][0], p + mp[-1][1]
# after the last line: the lines lift at N8+5.1, the logo comes at N8+5.5; hold the logo ~2.6 s
anchors += [[N8 + 5.05, round(pe_new + 0.8, 4)], [END_OLD, round(pe_new + 3.7, 4)], [END_OLD + 1, round(pe_new + 4.7, 4)]]
for i in range(1, len(anchors)): assert anchors[i][0] > anchors[i-1][0] and anchors[i][1] >= anchors[i-1][1], anchors[i-1:i+1]
def fwd(t):
    for (a, b), (c, d) in zip(anchors, anchors[1:]):
        if a <= t <= c: return b + (d - b) * (t - a) / (c - a)
    return anchors[-1][1] + (t - anchors[-1][0])
end = round(fwd(END_OLD), 3); shift = round(END_OLD + 1 - anchors[-1][1], 3)
out = {"anchors": anchors, "vo": vo, "end": end, "shift": shift,
       "marks": {"arp": [fwd(18.4), fwd(N8)], "quiet": [fwd(30.6), fwd(44.5)], "resolve": fwd(69.35 + XC)}}
json.dump(out, open("out/warp.json", "w"), indent=1)
open("stage/warp.js", "w").write("window.WARP=" + json.dumps(out) + ";")
words = {"intro": 29, "explainer": 170, "close": 13}
segs = {"intro": (0, 18.1), "explainer": (18.1, N8), "close": (N8, END_OLD)}
for k, (a, b) in segs.items(): print(k, "new", round(fwd(b) - fwd(a), 2), "s  ->", round(words[k] / (fwd(b) - fwd(a)), 2), "words/s")
print("end", end); print(vo)
