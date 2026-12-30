"""Edu Consultancy "Ask before you pay" graphics: transparent PNGs drawn at 2x, plus a synthesized pop.
Same look as Reel 1 (black cards, yellow accents, Biryani Black / Poppins). Run from this folder; writes gfx/."""
import wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

F = r"C:/Users/ryash/OneDrive/Documents/GitHub/CAST/src/assets/fonts/"
POP = F + "Poppins-SemiBold.ttf"; BIR = F + "Biryani-Black.ttf"
YEL = (245, 197, 24, 255); BLK = (12, 12, 12, 255); WHT = (255, 255, 255, 255); CARD = (10, 10, 10, 235)
S = 2  # PNGs are 2x their on-screen pixel size (frame is 1080 wide)


def font(path, px): return ImageFont.truetype(path, px * S)


def shadowed(img, blur=10, off=6, alpha=110):
    pad = (blur + off) * S * 2
    out = Image.new("RGBA", (img.width + pad * 2, img.height + pad * 2), (0, 0, 0, 0))
    sh = Image.new("RGBA", img.size, (0, 0, 0, alpha)); sh.putalpha(img.getchannel("A").point(lambda v: v * alpha // 255))
    out.alpha_composite(sh, (pad, pad + off * S)); out = out.filter(ImageFilter.GaussianBlur(blur * S))
    out.alpha_composite(img, (pad, pad)); return out.crop(out.getbbox())


def rounded(w, h, r, fill):
    m = Image.new("L", (w * 2, h * 2), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w * 2 - 1, h * 2 - 1], r * 2, fill=255)
    m = m.resize((w, h), Image.LANCZOS); im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); im.paste(Image.new("RGBA", (w, h), fill), (0, 0), m); return im


def card(lines, px, fontpath, padx=34, pady=26, gap=4, radius=26):
    """lines: list of [(text, colour), ...] runs, left-aligned."""
    f = font(fontpath, px); asc, desc = f.getmetrics(); lh = asc + desc
    widths = [sum(f.getlength(t) for t, _ in r) for r in lines]
    W = int(max(widths) + padx * 2 * S); H = int(lh * len(lines) + gap * S * (len(lines) - 1) + pady * 2 * S)
    im = rounded(W, H, radius * S, CARD); d = ImageDraw.Draw(im); y = pady * S
    for r in lines:
        x = padx * S
        for t, c in r: d.text((x, y), t, font=f, fill=c); x += f.getlength(t)
        y += lh + gap * S
    return shadowed(im)


def qcard(num, main, sub):
    """Question card: a yellow disc with the black number, then a white question and a small yellow hint."""
    fm, fs, fn = font(POP, 40), font(POP, 28), font(BIR, 50)
    disc = 86 * S; padx, pady, gap = 28 * S, 22 * S, 26 * S
    mw, sw = fm.getlength(main), fs.getlength(sub)
    am, dm = fm.getmetrics(); as_, ds = fs.getmetrics()
    th = am + dm + 4 * S + as_ + ds
    H = int(max(disc, th) + pady * 2); W = int(padx + disc + gap + max(mw, sw) + padx + 6 * S)
    im = rounded(W, H, 30 * S, CARD); d = ImageDraw.Draw(im)
    cx, cy = padx + disc / 2, H / 2
    d.ellipse([cx - disc / 2, cy - disc / 2, cx + disc / 2, cy + disc / 2], fill=YEL)
    d.text((cx, cy + 4 * S), str(num), font=fn, fill=BLK, anchor="mm")
    tx = padx + disc + gap; ty = (H - th) / 2
    d.text((tx, ty), main, font=fm, fill=WHT)
    d.text((tx, ty + am + dm + 4 * S), sub, font=fs, fill=YEL)
    return shadowed(im)


def pop_wav(path, sr=48000):
    """A soft, short 'pop': a falling sine blip with a fast decay."""
    t = np.arange(int(sr * 0.4)) / sr  # 0.4 s: CAST drops audio items shorter than its minimum
    f = 900 * np.exp(-t * 28) + 260
    y = np.sin(2 * np.pi * np.cumsum(f) / sr) * np.exp(-t * 38) * 0.6
    y[: int(sr * 0.002)] *= np.linspace(0, 1, int(sr * 0.002))
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((y * 32767).astype("<i2").tobytes())


def save(im, name): im.save(f"gfx/{name}.png"); print(name, im.size)


if __name__ == "__main__":
    save(card([[("ASK ", WHT), ("4", YEL), (" QUESTIONS", WHT)], [("BEFORE YOU ", WHT), ("PAY", YEL)]], 50, BIR), "hook")
    save(qcard(1, "College & course approved?", "Check UGC · AICTE"), "q1")
    save(qcard(2, "Total fee, all years?", "Hostel · exams · other fees"), "q2")
    save(qcard(3, "Refund rule?", "If you leave midway"), "q3")
    save(qcard(4, "Right for YOU?", "Or just popular?"), "q4")
    pop_wav("gfx/pop.wav"); print("pop.wav")
