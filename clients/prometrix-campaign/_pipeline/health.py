"""Is a ChatGPT recording usable? ChatGPT sometimes collapses its own layout while images or a map load
(text turns vertical, the page goes blank). Counts scroll frames whose reading area is blank.
  python health.py rec_dir [...]   -> prints 'GOOD'/'BAD' and the blank share. Importable: bad(rec_dir)."""
import json, os, sys
import numpy as np
from PIL import Image


def blank_share(rec):
    f = json.load(open(os.path.join(rec, "frames.json"))); ev = json.load(open(os.path.join(rec, "events.json")))
    sel = [x for x in f if ev["scroll_start"] < x["t"] < ev["scroll_end"]]
    sel = sel[::max(1, len(sel) // 120)]
    n = bad = 0
    for x in sel:
        im = np.asarray(Image.open(os.path.join(rec, "frames", x["file"])).convert("L").resize((130, 281)), dtype=np.float32)
        body = im[30:255]                       # below the header, above the composer
        n += 1; bad += int(body.std() < 12 or (body < 200).mean() < 0.012)
    return bad / max(n, 1)


def raw_markup(rec):
    """ChatGPT sometimes shows its own unrendered markup ('<box gap=3> <row align=start ...') instead of the answer."""
    p = os.path.join(rec, "answer.txt")
    t = open(p, encoding="utf-8").read() if os.path.exists(p) else ""
    return "<box" in t or "<row" in t or "<AsyncImage" in t


def bad(rec, limit=0.03):
    return blank_share(rec) > limit or raw_markup(rec)


if __name__ == "__main__":
    for r in sys.argv[1:]:
        s = blank_share(r); print("BAD " if s > 0.03 else "GOOD", f"{s:.0%}", r)
