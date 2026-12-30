"""Speed up the head of the reel (owner 29 Dec 2026: "speed up the first 15 seconds to 1.15x").

Every video clip that ends by `cut` (reel seconds, a clip boundary) gets CAST's `speed`; audio items
inside that part get the same speed (pitch kept by CAST's atempo), and their starts, plus every text and
overlay time, are squeezed by the same factor. Everything after `cut` moves earlier by cut - cut/speed.
No item may cross `cut` (checked). Used by tl.py and on the live timeline alike.
"""


def apply(tl, cut, speed):
    new_cut = cut / speed
    f = lambda t: round(t / speed if t <= cut + 1e-6 else t - cut + new_cut, 3)
    t = 0.0
    for v in tl["video"]:   # clips play back to back; a transition overlaps the clip before it
        tr = v.get("transition") or {}
        ov = tr.get("duration", 0.0) if tr.get("type", "cut") != "cut" else 0.0
        t -= ov
        length = (v["trim_out"] - v["trim_in"]) / v.get("speed", 1.0)
        if t + length <= cut + 1e-6:
            assert ov == 0.0, "a transition inside the sped-up part"
            v["speed"] = speed
        t += length
    for a in tl["audio"]:
        end = a["start"] + (a["trim_out"] - a["trim_in"]) / a.get("speed", 1.0)
        if a["start"] < cut - 1e-6:
            # tl.py writes trim_out 30 for "to the end of the file" (CAST clamps it on save), so only real ends are checked
            assert a["trim_out"] >= 29.9 or end <= cut + 0.02, f"{a['id']} crosses the cut"
            a["speed"] = speed
        a["start"] = f(a["start"])
    for x in tl["text"] + tl["overlay"]:
        assert not (x["start"] < cut - 1e-6 < x["end"] - 0.02), f"{x['id']} crosses the cut"
        x["start"], x["end"] = f(x["start"]), f(x["end"])
    return tl
