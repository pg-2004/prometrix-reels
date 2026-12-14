"""Hook words as transparent PNGs: "To" in the logo's orange, the rest white.  words/<key>.png"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter
H = Path(__file__).parent; (H / "words").mkdir(exist_ok=True); F = str(H / "brand" / "YoungSerif-Regular.ttf")
def word(key, parts, size, pad=50):
    f = ImageFont.truetype(F, size); w = sum(f.getlength(t) for t, _ in parts); im = Image.new("RGBA", (int(w) + 2 * pad, int(size * 1.35) + 2 * pad))
    def draw(l, shade=None):
        d = ImageDraw.Draw(l); x = pad
        for t, c in parts: d.text((x, pad), t, font=f, fill=shade or c); x += f.getlength(t)
        return l
    for blur, a in ((22, 130), (6, 120)):
        sh = draw(Image.new("RGBA", im.size), (0, 0, 0, a)).filter(ImageFilter.GaussianBlur(blur)); im = Image.alpha_composite(im, sh)
    draw(im); im.save(H / "words" / f"{key}.png"); print(key, im.size)
O, Wt = "#F4901E", "#FFFFFF"
word("cook", [("To", O), (" cook.", Wt)], 166); word("play", [("To", O), (" play.", Wt)], 166); word("splash", [("To", O), (" splash.", Wt)], 166)
for k, t in (("kitchen", "Kitchen"), ("taps", "Taps & tiles"), ("floors", "Floors"), ("lavender", "Lavender"), ("rose", "Rose"), ("lemon", "Lemon"), ("teatree", "Tea tree"), ("hands", "Hands"), ("shower", "Shower")): word(k, [(t, Wt)], 150)
N = "#04247E"
def plain(key, t, size, col=N):
    f = ImageFont.truetype(F, size); im = Image.new("RGBA", (int(f.getlength(t)) + 40, int(size * 1.4))); ImageDraw.Draw(im).text((20, 0), t, font=f, fill=col); im.save(H / "words" / f"{key}.png"); print(key, im.size)
plain("welcome", "Welcome to", 112); plain("tagline", "Everyday cleaning, made simpler.", 56)
b = Image.new("RGBA", (1600, 280)); d = ImageDraw.Draw(b); d.rounded_rectangle((4, 4, 1596, 276), 136, fill=N); f = ImageFont.truetype(str(H / "brand" / "Poppins-SemiBold.ttf"), 112); t = "Shop at toclean.in"
d.text((800, 140), t, font=f, fill="white", anchor="mm"); b.resize((800, 140), Image.LANCZOS).save(H / "words" / "button.png"); print("button", (800, 140))
