"""End-card graphics as transparent PNGs (CAST overlays): the price (₹ from Poppins, which has the sign; Young Serif has none) and the button.  words/<key>.png"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter
H = Path(__file__).parent; (H / "words").mkdir(exist_ok=True); B = H.parents[2] / "Week - 14-20 dec" / "Reel - To Cook To Play ToClean" / "Working files" / "brand"
SERIF, SANS = str(B / "YoungSerif-Regular.ttf"), str(B / "Poppins-SemiBold.ttf"); N = "#04247E"
def shadowed(im):
    a = im.split()[3]; sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); sh.putalpha(a.point(lambda v: v * 0.55).filter(ImageFilter.GaussianBlur(10))); return Image.alpha_composite(sh, im)
# price: "₹749" big, white; "MRP ₹1,299" small, struck through
fr, fd, fm = ImageFont.truetype(SANS, 150), ImageFont.truetype(SERIF, 210), ImageFont.truetype(SANS, 62)
w1, w2 = fr.getlength("₹"), fd.getlength("749"); mrp = "MRP ₹1,299"; w3 = fm.getlength(mrp); gap = 50
im = Image.new("RGBA", (int(w1 + 14 + w2 + gap + w3) + 80, 330)); d = ImageDraw.Draw(im); x = 40
d.text((x, 78), "₹", font=fr, fill="white"); x += w1 + 14; d.text((x, 20), "749", font=fd, fill="white"); x += w2 + gap
d.text((x, 172), mrp, font=fm, fill=(255, 255, 255, 210)); d.line((x - 4, 172 + 46, x + w3 + 4, 172 + 40), fill=(255, 255, 255, 230), width=6)
shadowed(im).save(H / "words" / "price.png"); print("price", im.size)
b = Image.new("RGBA", (1600, 280)); d = ImageDraw.Draw(b); d.rounded_rectangle((4, 4, 1596, 276), 136, fill="white"); f = ImageFont.truetype(SANS, 112)
d.text((800, 140), "Shop at toclean.in", font=f, fill=N, anchor="mm"); b.resize((800, 140), Image.LANCZOS).save(H / "words" / "button.png"); print("button", (800, 140))
