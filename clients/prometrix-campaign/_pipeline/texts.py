"""Every word of the clip as a CAST Reel Lab text item (Poppins SemiBold, CAST's own font). The stage draws only
shapes. Sizes are given as the pixel height the old Arial design used, then scaled to Poppins (wider)."""
from PIL import ImageFont

FONT = "D:/My Agent/CAST/src/assets/fonts/Poppins-SemiBold.ttf"
S = 0.88                      # Arial px -> Poppins px, so the same words take the same room
ORANGE, WHITE, SOFT = "#E07A1F", "#FFFFFF", "#D5DEEA"
_fonts = {}


def width(text, g):
    f = _fonts.setdefault(g, ImageFont.truetype(FONT, g))
    return f.getlength(text)


def wrap(text, g, maxw):
    lines, cur = [], ""
    for w in text.split(" "):
        t = (cur + " " + w).strip()
        if width(t, g) > maxw and cur:
            lines.append(cur); cur = w
        else:
            cur = t
    return lines + [cur]


def build_texts(c):
    W, H, BH = c["OW"], c["OH"], c["BAR_H"]
    out = []

    def tx(text, t0, t1, x, base, px, color=WHITE, mode="center", vis=False):
        """x: centre (mode center) or left edge (mode left) in px; base: baseline y in px
        (vis=True: base is the visual middle of the line instead)."""
        g = round(px * S); w = width(text, g)
        box = min(W - 20, w * 1.15 + 60)
        yc = (base + 0.05 * g) if vis else (base - 0.254 * g)
        cx = x if mode == "center" else x + box / 2
        out.append({"id": f"t{len(out) + 1:02d}", "text": text, "start": round(t0, 3), "end": round(max(t1, t0 + 0.35), 3),
                    "x": round(cx / W, 4), "y": round(yc / H, 4), "w": round(box / W, 4), "em": round(g / W, 4),
                    "align": "center", "font": "poppins", "text_align": "center" if mode == "center" else "left",
                    "color": color, "stroke": 0.0, "shadow": False, "background": False})
        return g, w

    # ---- the top bar (its navy band is drawn by the stage) ---------------------------------------
    ty = BH * 0.62
    tx(c["ASKED"], c["T_HOOK"], c["T_SEND"], W / 2, ty, 54, vis=True)
    tx("\u2026for " + c["LOCALITY"], c["T_SEND"], c["T_ANS"], W / 2, ty, 54, vis=True)
    tx(f"{c['N']} {c['SPECIALTY']} recommended", c["T_SCROLL0"], c["T_PULL_END"], W / 2, ty, 54, vis=True)
    tx("Your clinic isn\u2019t one of them.", c["T_PULL_END"], c["T_KEY_END"], W / 2, ty, 54, vis=True)
    for a, b in ((c["T_HOOK"], c["T_ANS"]), (c["T_SCROLL0"], c["T_KEY_END"])):
        tx(c["RECORDED"], a, b, W / 2, BH - 40, 26, SOFT, vis=True)

    # ---- hook: the first frame (WhatsApp's thumbnail) ---------------------------------------------
    th = c["T_HOOK"]; cy = H * 0.42
    tx(c["HOOK_LABEL"], 0, th, W / 2, cy - 190 * 1.18, 32 * 1.18)
    L = wrap("Is your clinic on ChatGPT\u2019s list?", round(92 * 1.18 * S), W - 150)
    for j, s_ in enumerate(L):
        tx(s_, 0, th, W / 2, cy - 70 * 1.18 + j * 106 * 1.18, 92 * 1.18)
    tx("We asked it. Here\u2019s what it said.", 0, th, W / 2, cy - 70 * 1.18 + len(L) * 106 * 1.18 + 48, 40, SOFT)
    tx("BEACON", 0, th, W / 2, H - 170, 80, ORANGE)
    tx("by Prometrix", 0, th, W / 2, H - 170 + 56, 34, SOFT)

    # ---- result panel beside the list ---------------------------------------------------------------
    px_, pw = c["PANEL"]["x"], c["PANEL"]["w"]
    ph = min(640, (H - BH) * 0.62); py = BH + (H - BH - ph) / 2; cx = px_ + pw / 2
    t0, t1 = c["T_PULL_END"], c["T_KEY_END"]
    tx("ChatGPT recommended", t0 + 0.25, t1, cx, py + ph * 0.15, pw * 0.068 / S * 0.94)
    tx(str(c["N"]), t0 + 0.4, t1, cx, py + ph * 0.40, ph * 0.30 / S, ORANGE)
    tx(c["SPECIALTY"], t0 + 0.55, t1, cx, py + ph * 0.50, pw * 0.066 / S * 0.94, WHITE)
    tx("Your clinic", t0 + 0.8, t1, cx, py + ph * 0.73, pw * 0.074 / S * 0.94)
    g = round(pw * 0.07 * 0.94); r = ph * 0.055; lw = width("Not on the list", g)
    ix = cx - (lw + r * 2 + 16) / 2 + r; iy = py + ph * 0.855
    tx("Not on the list", t0 + 1.1, t1, ix + r + 16, iy, g / S, ORANGE, mode="left")
    panel_geo = {"x": px_, "y": py, "w": pw, "h": ph, "icon": {"x": ix, "y": iy - r * 0.35, "r": r}}

    # ---- end card -------------------------------------------------------------------------------------
    e0, tall = c["T_END_IN"], True; sc = 1.24
    top = H * 0.13
    tx("BEACON", e0 + 0.15, c["T_TOTAL"], W / 2, top, 58 * sc * 1.1, ORANGE)
    tx("by Prometrix", e0 + 0.15, c["T_TOTAL"], W / 2, top + 58 * sc * 0.62 + 4, 58 * sc * 0.42, SOFT)
    y1 = top + H * 0.17
    L1 = wrap("More patients now ask AI before they ask a friend.", round(58 * sc * S), W - 110)
    for j, s_ in enumerate(L1):
        tx(s_, e0 + 0.45, c["T_TOTAL"], W / 2, y1 + j * 70 * sc, 58 * sc)
    y2 = y1 + len(L1) * 70 * sc + 30 * sc
    tx("Where does your clinic stand?", e0 + 0.75, c["T_TOTAL"], W / 2, y2, 52 * sc, ORANGE)
    y3 = y2 + 92 * sc
    tx("Your FREE 1-page visibility report:", e0 + 1.05, c["T_TOTAL"], W / 2, y3, 36 * sc)
    items = ["Google Maps & Search", "AI assistants (ChatGPT, Gemini)", "Social media", "Website"]
    gi = round(34 * sc * S)
    colw = max(width(s_, gi) for s_ in items) + 60 * sc
    x0 = W / 2 - colw / 2; ticks = []
    for j, s_ in enumerate(items):
        yy = y3 + (66 + j * 54) * sc
        tx(s_, e0 + 1.25 + j * 0.14, c["T_TOTAL"], x0 + 46 * sc, yy, 34 * sc, mode="left")
        ticks.append({"x": x0 + 16 * sc, "y": yy - 11 * sc, "r": 16 * sc, "t0": 1.05 + j * 0.14})
    by = H - 330 * sc; bw, bh = 560 * sc, 112 * sc
    tx("Reply YES", e0 + 2.1, c["T_TOTAL"], W / 2, by, 54 * sc, vis=True)
    tx("Free  \u00b7  No obligation", e0 + 2.3, c["T_TOTAL"], W / 2, by + bh / 2 + 62 * sc, 30 * sc, SOFT)
    end_geo = {"ticks": ticks, "button": {"x": W / 2, "y": by, "w": bw, "h": bh, "t0": 1.8}}
    return {"texts": out, "panel_geo": panel_geo, "end_geo": end_geo}
