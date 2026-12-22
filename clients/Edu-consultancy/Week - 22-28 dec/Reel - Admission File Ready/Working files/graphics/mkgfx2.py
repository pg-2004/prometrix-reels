"""Second half graphics + end card for "Ask before you pay" (chips adapted from Reel 1's mkgfx2.py / mkcard.py).
Run from this folder after mkgfx.py; writes gfx/."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from mkgfx import card, shadowed, rounded, font, save, F, POP, BIR, YEL, BLK, WHT, S


def icon_chip(text, icon, px=38, bg=(12, 12, 12, 240), padx=28, pady=16, radius=46):
    """Pill with a yellow round icon on the left ('check' or 'phone')."""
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
    d.text((cx0 + d0 + gap, pady * S), text, font=f, fill=WHT)
    return shadowed(im)


def badge(lines, px, bg):
    """Centred block badge (Biryani), lines of (text, colour)."""
    f = font(BIR, px)
    boxes = [f.getbbox(t, anchor="ms") for t, _ in lines]  # ink boxes around the baseline (Biryani's descent is huge)
    lh = max(b[3] - b[1] for b in boxes) + 10 * S; pad = 30 * S
    W = int(max(f.getlength(t) for t, _ in lines) + 2 * 46 * S); H = int(lh * len(lines) + 2 * pad)
    im = rounded(W, H, 32 * S, bg); d = ImageDraw.Draw(im); y = pad
    for (t, c), b in zip(lines, boxes): d.text((W / 2, y - b[1] + 5 * S), t, font=f, fill=c, anchor="ms"); y += lh
    return shadowed(im)


def end_card():
    W, H = 1080, 1920
    im = Image.new("RGB", (W, H), (10, 10, 10)); d = ImageDraw.Draw(im)
    glow = Image.new("L", (W, H), 0); ImageDraw.Draw(glow).ellipse([W / 2 - 420, 300, W / 2 + 420, 1140], fill=60)
    glow = glow.filter(ImageFilter.GaussianBlur(160)); im.paste(Image.new("RGB", (W, H), (70, 56, 8)), (0, 0), glow)
    logo = Image.open("gfx/logo_box.png"); lw = 380; lh = int(logo.height * lw / logo.width); lg = logo.resize((lw, lh), Image.LANCZOS)
    im.paste(lg, ((W - lw) // 2, 300), lg)
    y = 300 + lh + 90
    bir = ImageFont.truetype(F + "Biryani-Black.ttf", 80)
    d.text((W / 2, y), "Ask before you pay.", font=bir, fill="white", anchor="mt"); y += 108
    d.text((W / 2, y), "We check it with you.", font=ImageFont.truetype(F + "Biryani-Black.ttf", 64), fill=YEL, anchor="mt"); y += 150
    bf = ImageFont.truetype(F + "Poppins-SemiBold.ttf", 44); txt = "Call / WhatsApp  +91 90309 75889"
    bw = int(bf.getlength(txt)) + 110; bh = 116
    d.rounded_rectangle([(W - bw) / 2, y, (W + bw) / 2, y + bh], radius=58, fill=YEL)
    d.text((W / 2, y + bh / 2), txt, font=bf, fill=(10, 10, 10), anchor="mm"); y += bh + 70
    d.text((W / 2, y), "100% free admission guidance · All UG & PG", font=ImageFont.truetype(F + "Poppins-SemiBold.ttf", 34), fill=(225, 225, 225), anchor="mt"); y += 64
    d.text((W / 2, y), "@edu_educationalservices", font=ImageFont.truetype(F + "Poppins-SemiBold.ttf", 40), fill=YEL, anchor="mt")
    d.text((W / 2, 1745), "Some scenes made with AI", font=ImageFont.truetype(F + "Poppins-SemiBold.ttf", 26), fill=(150, 150, 150), anchor="mt")
    im.save("gfx/end_card.png"); print("end_card", y)


def chime_wav(path, sr=48000):
    """A soft two-note bell (E6 then B6 partials), 1.4 s, for the end card."""
    import wave
    import numpy as np
    t = np.arange(int(sr * 1.4)) / sr; y = np.zeros_like(t)
    for start, f0 in ((0.0, 1318.5), (0.12, 1975.5)):
        tt = np.clip(t - start, 0, None); on = t >= start
        for mult, amp in ((1, 1.0), (2.76, 0.25), (5.4, 0.08)):
            y += on * amp * np.sin(2 * np.pi * f0 * mult * tt) * np.exp(-tt * (3.2 + mult))
    y *= 0.3 / np.abs(y).max(); y[: int(sr * 0.003)] *= np.linspace(0, 1, int(sr * 0.003))
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((y * 32767).astype("<i2").tobytes())


if __name__ == "__main__":
    chime_wav("gfx/chime.wav"); print("chime.wav")
    save(icon_chip("We check it with you", "check", px=42), "check_with_you")
    save(card([[("Genuine guidance", WHT)], [("Transparent process", YEL)]], 44, POP, gap=2), "promise")
    save(badge([("100% FREE", BLK)], 76, YEL), "free")
    save(icon_chip("Call / WhatsApp  +91 90309 75889", "phone", px=40), "cta")
    end_card()
