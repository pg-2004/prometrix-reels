"""Cards + end overlay for the Edu "New Year 2027" greeting, in the Edu look (black rounded cards, Biryani Black / Poppins SemiBold,
white + yellow #F5C518). Reuses the helpers of Reel 4's mkgfx_html.py. PNGs at 2x on-screen size. Writes ../gfx/.
  CAST python mkgfx_ny.py"""
import importlib.util
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("g4", HERE.parents[2] / "Reel - Admission Maze" / "Working files" / "html" / "mkgfx_html.py")
g4 = importlib.util.module_from_spec(spec); spec.loader.exec_module(g4)
G = HERE.parent / "gfx"; G.mkdir(exist_ok=True)
POP, BIR, YEL, BLK, WHT, S = g4.POP, g4.BIR, g4.YEL, g4.BLK, g4.WHT, g4.S


def save(im, name): im.save(G / f"{name}.png"); print(name, im.size, f"w={im.width / 2 / 1080:.3f}")


def count(n):
    """Countdown tile: a black rounded square with a big yellow number."""
    f = g4.font(BIR, 150); side = 210 * S
    im = g4.rounded(side, side, 40 * S, g4.CARD); d = ImageDraw.Draw(im)
    bb = f.getbbox(str(n), anchor="ms"); d.text((side / 2, side / 2 - (bb[1] + bb[3]) / 2), str(n), font=f, fill=YEL, anchor="ms")
    return g4.shadowed(im)


def hny():
    """HAPPY NEW YEAR (white) over a big 2027 (yellow), centred on one card."""
    f1, f2 = g4.font(BIR, 56), g4.font(BIR, 120)
    b1, b2 = f1.getbbox("HAPPY NEW YEAR", anchor="ms"), f2.getbbox("2027", anchor="ms")
    h1, h2 = b1[3] - b1[1], b2[3] - b2[1]; gap = 22 * S; pad = 34 * S
    W = int(max(f1.getlength("HAPPY NEW YEAR"), f2.getlength("2027")) + 2 * 48 * S); H = int(h1 + gap + h2 + 2 * pad)
    im = g4.rounded(W, H, 30 * S, g4.CARD); d = ImageDraw.Draw(im)
    d.text((W / 2, pad - b1[1]), "HAPPY NEW YEAR", font=f1, fill=WHT, anchor="ms")
    d.text((W / 2, pad + h1 + gap - b2[1]), "2027", font=f2, fill=YEL, anchor="ms")
    return g4.shadowed(im)


def end_overlay():
    W, H = 1080, 1920
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    logo = Image.open(G / "logo_box.png"); lw = 300; lh = int(logo.height * lw / logo.width); lg = logo.resize((lw, lh), Image.LANCZOS)
    y = 640; im.alpha_composite(lg, ((W - lw) // 2, y)); y += lh + 70

    def shadow_text(txt, f, col, y):
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).text((W / 2, y + 4), txt, font=f, fill=(0, 0, 0, 210), anchor="mt")
        im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8))); d.text((W / 2, y), txt, font=f, fill=col, anchor="mt")
    shadow_text("Happy New Year", ImageFont.truetype(BIR, 84), WHT, y); y += 112
    shadow_text("2027", ImageFont.truetype(BIR, 120), YEL, y); y += 168
    shadow_text("Wishing every student the right path.", ImageFont.truetype(POP, 38), (236, 236, 236, 255), y); y += 92
    bf = ImageFont.truetype(POP, 44); txt = "Call / WhatsApp  +91 90309 75889"
    bw = int(bf.getlength(txt)) + 110; bh = 116
    d.rounded_rectangle([(W - bw) / 2, y, (W + bw) / 2, y + bh], radius=58, fill=YEL)
    d.text((W / 2, y + bh / 2), txt, font=bf, fill=BLK, anchor="mm"); y += bh + 50
    shadow_text("@edu_educationalservices", ImageFont.truetype(POP, 40), YEL, y)
    im.save(G / "end_overlay.png"); print("end_overlay bottom", y + 50)


if __name__ == "__main__":
    for n in (3, 2, 1): save(count(n), f"count{n}")
    save(hny(), "hny")
    save(g4.card([[("Naya saal, ", WHT), ("sahi raasta.", YEL)]], 46, POP), "line")
    end_overlay()
