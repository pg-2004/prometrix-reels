"""Edu Consultancy reel graphics as transparent PNGs (drawn at 1080-wide frame scale x2)."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F = r"C:/Users/ryash/OneDrive/Documents/GitHub/CAST/src/assets/fonts/"
POP = F + "Poppins-SemiBold.ttf"; BIR = F + "Biryani-Black.ttf"
YEL = (245, 197, 24, 255); BLK = (12, 12, 12, 255); WHT = (255, 255, 255, 255)
S = 2  # supersample: PNGs are 2x their on-screen pixel size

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

def runs_width(runs, f):
    return sum(f.getlength(t) for t, _ in runs)

def card(lines, px, fontpath, bg, padx=34, pady=22, gap=10, radius=26, align="left"):
    """lines: list of [(text, color), ...] runs."""
    f = font(fontpath, px); asc, desc = f.getmetrics(); lh = asc + desc
    widths = [runs_width(r, f) for r in lines]
    W = int(max(widths) + padx * 2 * S); H = int(lh * len(lines) + gap * S * (len(lines) - 1) + pady * 2 * S)
    im = rounded(W, H, radius * S, bg); d = ImageDraw.Draw(im)
    y = pady * S
    for r, w in zip(lines, widths):
        x = padx * S if align == "left" else (W - w) / 2
        for t, c in r:
            d.text((x, y), t, font=f, fill=c); x += f.getlength(t)
        y += lh + gap * S
    return shadowed(im)

def save(im, name): im.save(f"gfx/{name}.png"); print(name, im.size)

if __name__ == "__main__":
    # 0-5 s hook headline
    save(card([[("CAN YOU AFFORD A", WHT)], [("WRONG", YEL), (" ADMISSION?", WHT)]], 46, BIR, (10, 10, 10, 235), padx=34, pady=26, gap=4, align="left"), "headline")
    # 5-10 s question pills (white, black text, yellow "?" dot)
    for i, q in enumerate(["Which course", "Which college", "What fees", "Admission process"]):
        save(card([[(q, WHT), ("?", YEL)]], 36, POP, (12, 12, 12, 238), padx=30, pady=14, radius=44), f"pill{i+1}")
