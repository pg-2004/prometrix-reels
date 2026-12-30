"""Graphics for "The Admission Maze" (card helpers copied from Reels 2-3: mkgfx.py, mkgfx2.py). Run from this folder; writes gfx/."""
from PIL import ImageDraw
from mkgfx import card, shadowed, rounded, font, save, POP, BIR, YEL, BLK, WHT, CARD, S
RED = (232, 52, 38, 255)


def x_card(main):
    """A dead-end chip: red disc with a white cross, then the mistake in white."""
    fm = font(POP, 44); disc = 72 * S; padx, pady, gap = 24 * S, 20 * S, 22 * S
    am, dm = fm.getmetrics(); th = am + dm
    H = int(max(disc, th) + pady * 2); W = int(padx + disc + gap + fm.getlength(main) + padx + 6 * S)
    im = rounded(W, H, 30 * S, CARD); d = ImageDraw.Draw(im)
    cx0, cy0 = padx, (H - disc) / 2; k = disc / 100
    d.ellipse([cx0, cy0, cx0 + disc, cy0 + disc], fill=RED)
    for a, b in (((32, 32), (68, 68)), ((68, 32), (32, 68))):
        d.line([(cx0 + a[0] * k, cy0 + a[1] * k), (cx0 + b[0] * k, cy0 + b[1] * k)], fill=WHT, width=int(11 * k))
    d.text((padx + disc + gap, (H - th) / 2), main, font=fm, fill=WHT)
    return shadowed(im)


if __name__ == "__main__":
    save(card([[("AFTER 12TH, ADMISSION", WHT)], [("FEELS LIKE A ", WHT), ("MAZE", YEL)]], 50, BIR), "hook")
    save(x_card("Missed a counselling date"), "x1")
    save(x_card("\u201cPay today to block your seat\u201d"), "x2")
    save(x_card("Popular course, wrong for you"), "x3")
