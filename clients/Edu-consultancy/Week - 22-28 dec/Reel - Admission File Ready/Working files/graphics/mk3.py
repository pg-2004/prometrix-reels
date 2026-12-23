"""Graphics for "Is your admission file ready?" (helpers copied from Reel 2: mkgfx.py cards + pop, mkgfx2.py chips + chime).
Run from this folder; writes gfx/."""
from PIL import ImageDraw
from mkgfx import card, shadowed, rounded, font, save, pop_wav, POP, BIR, YEL, BLK, WHT, CARD, S
from mkgfx2 import chime_wav, icon_chip
from PIL import Image, ImageFont, ImageFilter
from mkgfx import F


def tick_card(main, sub=None):
    """A document chip: yellow disc with a black tick, white name, optional small yellow hint."""
    fm, fs = font(POP, 40), font(POP, 28)
    disc = 70 * S; padx, pady, gap = 26 * S, 20 * S, 22 * S
    am, dm = fm.getmetrics(); as_, ds = fs.getmetrics()
    th = am + dm + ((4 * S + as_ + ds) if sub else 0)
    tw = max(fm.getlength(main), fs.getlength(sub) if sub else 0)
    H = int(max(disc, th) + pady * 2); W = int(padx + disc + gap + tw + padx + 6 * S)
    im = rounded(W, H, 30 * S, CARD); d = ImageDraw.Draw(im)
    cx0, cy0 = padx, (H - disc) / 2; k = disc / 100
    d.ellipse([cx0, cy0, cx0 + disc, cy0 + disc], fill=YEL)
    d.line([(cx0 + 27 * k, cy0 + 52 * k), (cx0 + 43 * k, cy0 + 68 * k), (cx0 + 74 * k, cy0 + 34 * k)], fill=BLK, width=int(11 * k), joint="curve")
    tx = padx + disc + gap; ty = (H - th) / 2
    d.text((tx, ty), main, font=fm, fill=WHT)
    if sub: d.text((tx, ty + am + dm + 4 * S), sub, font=fs, fill=YEL)
    return shadowed(im)


def end_card():
    W, H = 1080, 1920
    im = Image.new("RGB", (W, H), (10, 10, 10)); d = ImageDraw.Draw(im)
    glow = Image.new("L", (W, H), 0); ImageDraw.Draw(glow).ellipse([W / 2 - 420, 300, W / 2 + 420, 1140], fill=60)
    glow = glow.filter(ImageFilter.GaussianBlur(160)); im.paste(Image.new("RGB", (W, H), (70, 56, 8)), (0, 0), glow)
    logo = Image.open("gfx/logo_box.png"); lw = 380; lh = int(logo.height * lw / logo.width); lg = logo.resize((lw, lh), Image.LANCZOS)
    im.paste(lg, ((W - lw) // 2, 300), lg)
    y = 300 + lh + 90
    d.text((W / 2, y), "Is your file ready?", font=ImageFont.truetype(F + "Biryani-Black.ttf", 80), fill="white", anchor="mt"); y += 108
    d.text((W / 2, y), "We'll guide you, free.", font=ImageFont.truetype(F + "Biryani-Black.ttf", 64), fill=YEL, anchor="mt"); y += 150
    bf = ImageFont.truetype(F + "Poppins-SemiBold.ttf", 44); txt = "Call / WhatsApp  +91 90309 75889"
    bw = int(bf.getlength(txt)) + 110; bh = 116
    d.rounded_rectangle([(W - bw) / 2, y, (W + bw) / 2, y + bh], radius=58, fill=YEL)
    d.text((W / 2, y + bh / 2), txt, font=bf, fill=(10, 10, 10), anchor="mm"); y += bh + 70
    d.text((W / 2, y), "Admission guidance · All UG & PG courses", font=ImageFont.truetype(F + "Poppins-SemiBold.ttf", 34), fill=(225, 225, 225), anchor="mt"); y += 64
    d.text((W / 2, y), "@edu_educationalservices", font=ImageFont.truetype(F + "Poppins-SemiBold.ttf", 40), fill=YEL, anchor="mt")
    d.text((W / 2, 1745), "Some scenes made with AI", font=ImageFont.truetype(F + "Poppins-SemiBold.ttf", 26), fill=(150, 150, 150), anchor="mt")
    im.save("gfx/end_card.png"); print("end_card")


if __name__ == "__main__":
    save(card([[("IS YOUR ADMISSION", WHT)], [("FILE ", YEL), ("READY?", YEL)]], 50, BIR), "hook")
    save(tick_card("10th & 12th marksheets", "10th also proves date of birth"), "d1")
    save(tick_card("Transfer certificate", "From your last school or college"), "d2")
    save(tick_card("Migration certificate", "If changing board or university"), "d3")
    save(tick_card("Entrance scorecard", "If your course needs one"), "d4")
    save(tick_card("Category / income certificate", "If applicable"), "d5")
    save(tick_card("ID proof + passport photos"), "d6")
    pop_wav("gfx/pop.wav"); chime_wav("gfx/chime.wav"); print("sounds ok")
    save(card([[("TIP: ", YEL), ("keep photocopies + scans", WHT)]], 38, POP, padx=30, pady=18, radius=40), "tip")
    save(card([[("Every college has its own list.", WHT)], [("Check yours.", YEL)]], 42, POP, gap=2), "own_list")
    save(icon_chip("We guide you through it", "check", px=42), "guide")
    save(icon_chip("Call / WhatsApp  +91 90309 75889", "phone", px=40), "cta")
    end_card()
