from PIL import Image, ImageDraw
from mkgfx import card, shadowed, rounded, font, save, POP, BIR, YEL, BLK, WHT, S

def icon_chip(text, icon, px=36, bg=(12, 12, 12, 238), fg=WHT, padx=26, pady=14, radius=44):
    """Pill with a drawn round icon on the left ('check' or 'phone')."""
    f = font(POP, px); asc, desc = f.getmetrics(); lh = asc + desc
    d0 = int(lh * 0.86); gap = 16 * S
    W = int(padx * S + d0 + gap + f.getlength(text) + padx * S); H = int(lh + 2 * pady * S)
    im = rounded(W, H, radius * S, bg); d = ImageDraw.Draw(im)
    cx0 = padx * S; cy0 = (H - d0) // 2
    d.ellipse([cx0, cy0, cx0 + d0, cy0 + d0], fill=YEL)
    k = d0 / 100.0
    if icon == "check":
        d.line([(cx0 + 27 * k, cy0 + 52 * k), (cx0 + 43 * k, cy0 + 68 * k), (cx0 + 74 * k, cy0 + 34 * k)], fill=BLK, width=int(11 * k), joint="curve")
    else:  # simple handset
        d.rounded_rectangle([cx0 + 30 * k, cy0 + 22 * k, cx0 + 70 * k, cy0 + 78 * k], radius=int(9 * k), outline=BLK, width=int(8 * k))
        d.line([(cx0 + 44 * k, cy0 + 68 * k), (cx0 + 56 * k, cy0 + 68 * k)], fill=BLK, width=int(6 * k))
    d.text((cx0 + d0 + gap, pady * S), text, font=f, fill=fg)
    return shadowed(im)

if __name__ == "__main__":
    save(card([[("DON’T WORRY!", BLK)]], 64, BIR, YEL, padx=44, pady=24, radius=30, align="center"), "dont_worry")
    save(card([[("Complete admission guidance", WHT)]], 34, POP, (12, 12, 12, 238), padx=30, pady=14, radius=44), "sub_guidance")
    for i, t in enumerate(["Right course", "Right college", "Fee details", "Scholarships", "Admission process"]):
        save(icon_chip(t, "check"), f"chk{i+1}")
    for i, t in enumerate(["B.Tech", "MBA", "MCA", "Degree courses"]):
        save(card([[(t, BLK)]], 38, POP, YEL, padx=30, pady=14, radius=44), f"course{i+1}")
    save(card([[("All UG & PG courses", WHT)], [("Across India", YEL)]], 40, POP, (12, 12, 12, 238), padx=34, pady=18, gap=2, radius=30, align="center"), "ugpg")
    save(card([[("100% FREE", BLK)], [("GUIDANCE", BLK)]], 70, BIR, YEL, padx=50, pady=12, gap=-34, radius=34, align="center"), "free")
    save(icon_chip("Call / WhatsApp  +91 90309 75889", "phone", px=40, bg=(12, 12, 12, 245)), "cta")
