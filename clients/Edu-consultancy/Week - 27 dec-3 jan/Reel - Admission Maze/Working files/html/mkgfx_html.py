"""Cards for beats 5-7 + the end-card overlay of the 3D HTML "Admission Maze", in the opening's look
(black rounded cards, Biryani Black / Poppins SemiBold, yellow #F5C518). PNGs at 2x their on-screen size. Writes ../gfx/.
  CAST python mkgfx_html.py"""
import os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

F = os.environ.get("CAST_FONTS", "D:/My Agent/CAST/src/assets/fonts/")
POP = F + "Poppins-SemiBold.ttf"; BIR = F + "Biryani-Black.ttf"
YEL = (245, 197, 24, 255); BLK = (12, 12, 12, 255); WHT = (255, 255, 255, 255); CARD = (21, 21, 21, 240)
S = 2; G = Path(__file__).resolve().parent.parent / "gfx"


def font(path, px): return ImageFont.truetype(path, int(px * S))


def shadowed(img, blur=10, off=6, alpha=110):
    pad = (blur + off) * S * 2
    out = Image.new("RGBA", (img.width + pad * 2, img.height + pad * 2), (0, 0, 0, 0))
    sh = Image.new("RGBA", img.size, (0, 0, 0, alpha)); sh.putalpha(img.getchannel("A").point(lambda v: v * alpha // 255))
    out.alpha_composite(sh, (pad, pad + off * S)); out = out.filter(ImageFilter.GaussianBlur(blur * S))
    out.alpha_composite(img, (pad, pad)); return out.crop(out.getbbox())


def rounded(w, h, r, fill):
    m = Image.new("L", (w * 2, h * 2), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w * 2 - 1, h * 2 - 1], r * 2, fill=255)
    m = m.resize((w, h), Image.LANCZOS); im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); im.paste(Image.new("RGBA", (w, h), fill), (0, 0), m); return im


def card(lines, px, fontpath, padx=34, pady=26, gap=4, radius=26, center=False):
    f = font(fontpath, px); asc, desc = f.getmetrics(); lh = asc + desc
    widths = [sum(f.getlength(t) for t, _ in r) for r in lines]
    W = int(max(widths) + padx * 2 * S); H = int(lh * len(lines) + gap * S * (len(lines) - 1) + pady * 2 * S)
    im = rounded(W, H, radius * S, CARD); d = ImageDraw.Draw(im); y = pady * S
    for r, w in zip(lines, widths):
        x = (W - w) / 2 if center else padx * S
        for t, c in r: d.text((x, y), t, font=f, fill=c); x += f.getlength(t)
        y += lh + gap * S
    return shadowed(im)


def icon_chip(runs, icon, px=38, padx=28, pady=18, radius=46):
    """Pill with a yellow round icon on the left ('check' or 'phone'); runs = [(text, colour), ...]."""
    f = font(POP, px); asc, desc = f.getmetrics(); lh = asc + desc
    d0 = int(lh * 0.86); gap = 16 * S; tw = sum(f.getlength(t) for t, _ in runs)
    W = int(padx * S + d0 + gap + tw + padx * S); H = int(lh + 2 * pady * S)
    im = rounded(W, H, radius * S, CARD); d = ImageDraw.Draw(im)
    cx0 = padx * S; cy0 = (H - d0) // 2; k = d0 / 100.0
    d.ellipse([cx0, cy0, cx0 + d0, cy0 + d0], fill=YEL)
    if icon == "check":
        d.line([(cx0 + 27 * k, cy0 + 52 * k), (cx0 + 43 * k, cy0 + 68 * k), (cx0 + 74 * k, cy0 + 34 * k)], fill=BLK, width=int(11 * k), joint="curve")
    else:
        d.rounded_rectangle([cx0 + 30 * k, cy0 + 22 * k, cx0 + 70 * k, cy0 + 78 * k], radius=int(9 * k), outline=BLK, width=int(8 * k))
        d.line([(cx0 + 44 * k, cy0 + 68 * k), (cx0 + 56 * k, cy0 + 68 * k)], fill=BLK, width=int(6 * k))
    x = cx0 + d0 + gap
    for t, c in runs: d.text((x, pady * S), t, font=f, fill=c); x += f.getlength(t)
    return shadowed(im)


def end_overlay():
    """Full-frame transparent overlay for the end card: it sits on the darkened, lit college of the 3D stage."""
    W, H = 1080, 1920
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    logo = Image.open(G / "logo_box.png"); lw = 300; lh = int(logo.height * lw / logo.width); lg = logo.resize((lw, lh), Image.LANCZOS)
    y = 720; im.alpha_composite(lg, ((W - lw) // 2, y)); y += lh + 70
    bir1, bir2 = ImageFont.truetype(BIR, 76), ImageFont.truetype(BIR, 76)
    for txt, f, col, step in (("Admission is a maze.", bir1, WHT, 104), ("Get a guide.", bir2, YEL, 150)):
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).text((W / 2, y + 4), txt, font=f, fill=(0, 0, 0, 200), anchor="mt")
        im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8))); d.text((W / 2, y), txt, font=f, fill=col, anchor="mt"); y += step
    bf = ImageFont.truetype(POP, 44); txt = "Call / WhatsApp  +91 90309 75889"
    bw = int(bf.getlength(txt)) + 110; bh = 116
    d.rounded_rectangle([(W - bw) / 2, y, (W + bw) / 2, y + bh], radius=58, fill=YEL)
    d.text((W / 2, y + bh / 2), txt, font=bf, fill=BLK, anchor="mm"); y += bh + 56
    d.text((W / 2, y), "Free admission guidance · All UG & PG courses", font=ImageFont.truetype(POP, 34), fill=(232, 232, 232, 255), anchor="mt"); y += 60
    d.text((W / 2, y), "@edu_educationalservices", font=ImageFont.truetype(POP, 40), fill=YEL, anchor="mt")
    im.save(G / "end_overlay.png"); print("end_overlay", y)


def save(im, name): im.save(G / f"{name}.png"); print(name, im.size, f"w={im.width / 2 / 1080:.3f}")


if __name__ == "__main__":
    save(card([[("YOU DON'T NEED ", WHT), ("LUCK.", WHT)], [("YOU NEED A ", WHT), ("GUIDE", YEL)]], 50, BIR, center=True), "turn")
    save(icon_chip([("All UG & PG courses", WHT)], "check", px=40), "ok1")
    save(icon_chip([("Admissions across India", WHT)], "check", px=40), "ok2")
    save(card([[("Genuine guidance · ", WHT), ("100% FREE", YEL)]], 42, POP), "free")
    save(icon_chip([("Call / WhatsApp  ", WHT), ("+91 90309 75889", YEL)], "phone", px=40), "cta")
    end_overlay()
