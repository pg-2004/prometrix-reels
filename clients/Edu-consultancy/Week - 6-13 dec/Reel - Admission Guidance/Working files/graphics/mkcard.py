from PIL import Image, ImageDraw, ImageFont
F = r"C:/Users/ryash/OneDrive/Documents/GitHub/CAST/src/assets/fonts/"
W, H = 1080, 1920; YEL = (245, 197, 24); BG = (10, 10, 10)
im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
# soft yellow glow behind the logo
glow = Image.new("L", (W, H), 0); ImageDraw.Draw(glow).ellipse([W/2-420, 330, W/2+420, 1170], fill=60)
from PIL import ImageFilter
glow = glow.filter(ImageFilter.GaussianBlur(160)); im.paste(Image.new("RGB", (W, H), (70, 56, 8)), (0, 0), glow)
logo = Image.open("gfx/logo_box.png"); lw = 400; lh = int(logo.height * lw / logo.width)
im.paste(logo.resize((lw, lh), Image.LANCZOS), ((W - lw) // 2, 330), logo.resize((lw, lh), Image.LANCZOS))
y = 330 + lh + 90
bir = ImageFont.truetype(F + "Biryani-Black.ttf", 76); pop = ImageFont.truetype(F + "Poppins-SemiBold.ttf", 40)
d.text((W/2, y), "Begin your career", font=bir, fill="white", anchor="mt"); y += 104
d.text((W/2, y), "the right way", font=bir, fill=YEL, anchor="mt"); y += 150
# button
bf = ImageFont.truetype(F + "Poppins-SemiBold.ttf", 44); txt = "Call / WhatsApp  +91 90309 75889"
bw = int(bf.getlength(txt)) + 110; bh = 116
d.rounded_rectangle([(W-bw)/2, y, (W+bw)/2, y+bh], radius=58, fill=YEL)
d.text((W/2, y + bh/2), txt, font=bf, fill=(10, 10, 10), anchor="mm"); y += bh + 70
d.text((W/2, y), "100% free admission guidance · All UG & PG", font=ImageFont.truetype(F + "Poppins-SemiBold.ttf", 34), fill=(225, 225, 225), anchor="mt"); y += 64
d.text((W/2, y), "@edu_educationalservices", font=pop, fill=YEL, anchor="mt")
im.save("gfx/end_card.png"); print("card ok", y)
