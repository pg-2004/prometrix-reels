"""Prop documents for the folder: generic, made-up layouts that read as Indian school documents at a glance.
No real board, school, seal or person: the heading says only the document type, names are dotted blanks,
seals are plain rings. Drawn upright at A4 shape (1000 x 1414); writes gfx/doc_*.png.
Run from this folder with CAST's venv python."""
import random
from PIL import Image, ImageDraw, ImageFont

F = r"C:/Users/ryash/OneDrive/Documents/GitHub/CAST/src/assets/fonts/"
SERIF = "C:/Windows/Fonts/times.ttf"; SERIFB = "C:/Windows/Fonts/timesbd.ttf"
W, H = 1000, 1414
INK = (28, 36, 64); FAINT = (150, 160, 185); PAPER = (252, 251, 246)


def f(path, px): return ImageFont.truetype(path, px)


def base(tint=(238, 242, 250)):
    im = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(im)
    d.rectangle([28, 28, W - 28, H - 28], outline=INK, width=4)          # double border, like printed certificates
    d.rectangle([42, 42, W - 42, H - 42], outline=FAINT, width=2)
    d.rectangle([44, 44, W - 44, 250], fill=tint)                        # header band
    return im, d


def seal(d, cx, cy, r=70):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(150, 40, 60), width=5)
    d.ellipse([cx - r + 14, cy - r + 14, cx + r - 14, cy + r - 14], outline=(150, 40, 60), width=2)
    d.regular_polygon((cx, cy, r * 0.38), 5, outline=(150, 40, 60), width=3)


def signature(d, x, y, seed):
    rnd = random.Random(seed); pts = [(x, y)]
    for i in range(14): pts.append((x + 14 * (i + 1), y + rnd.randint(-22, 22)))
    d.line(pts, fill=INK, width=3, joint="curve")
    d.line([x - 10, y + 40, x + 230, y + 40], fill=FAINT, width=2)


def field(d, x, y, label, w=560):
    d.text((x, y), label, font=f(SERIF, 32), fill=INK)
    lw = d.textlength(label, font=f(SERIF, 32))
    d.text((x + lw + 12, y), "." * int((w - lw) / 9), font=f(SERIF, 32), fill=FAINT)


def marksheet(title_class, subjects, seed, name):
    im, d = base()
    d.text((W / 2, 110), "STATEMENT OF MARKS", font=f(SERIFB, 64), fill=INK, anchor="mm")
    d.text((W / 2, 190), title_class, font=f(SERIF, 38), fill=INK, anchor="mm")
    y = 300
    for lab in ("Name of Candidate", "Roll No.", "Date of Birth", "School"):
        field(d, 90, y, lab, 820); y += 62
    # marks table
    x0, x1, x2, x3 = 90, 520, 700, 910; y = 580
    d.rectangle([x0, y, x3, y + 64], fill=(225, 231, 244)); d.rectangle([x0, y, x3, y + 64 + 72 * len(subjects) + 72], outline=INK, width=3)
    for x, t in ((x0 + 20, "Subject"), (x1 + 20, "Max."), (x2 + 20, "Marks")):
        d.text((x, y + 14), t, font=f(SERIFB, 34), fill=INK)
    for x in (x1, x2): d.line([x, y, x, y + 64 + 72 * len(subjects) + 72], fill=INK, width=2)
    rnd = random.Random(seed); total = 0; yy = y + 64
    for s in subjects:
        d.line([x0, yy, x3, yy], fill=FAINT, width=2)
        m = rnd.randint(71, 96); total += m
        d.text((x0 + 20, yy + 18), s, font=f(SERIF, 34), fill=INK)
        d.text((x1 + 30, yy + 18), "100", font=f(SERIF, 34), fill=INK)
        d.text((x2 + 30, yy + 18), str(m), font=f(SERIF, 34), fill=INK)
        yy += 72
    d.line([x0, yy, x3, yy], fill=INK, width=3)
    d.text((x0 + 20, yy + 18), "Total", font=f(SERIFB, 34), fill=INK)
    d.text((x1 + 30, yy + 18), str(100 * len(subjects)), font=f(SERIFB, 34), fill=INK)
    d.text((x2 + 30, yy + 18), str(total), font=f(SERIFB, 34), fill=INK)
    d.text((x3, yy + 100), "Result:  PASS", font=f(SERIFB, 36), fill=INK, anchor="ra")
    seal(d, 220, H - 210); signature(d, 640, H - 230, seed)
    d.text((660, H - 160), "Controller of Examinations", font=f(SERIF, 26), fill=INK)
    im.save(f"gfx/doc_{name}.png"); print(name)


TC_FIELDS = ("Name of Student", "Father's / Mother's Name", "Class last attended", "Date of leaving", "Conduct", "Date of issue")


def certificate(title, lines, seed, name, tint=(244, 238, 226), fields=TC_FIELDS, signer="Principal"):
    im, d = base(tint)
    d.text((W / 2, 145), title, font=f(SERIFB, 60), fill=INK, anchor="mm")
    y = 330
    field(d, 90, y, "Certificate No.", 500); y += 90
    for t in lines:
        d.text((90, y), t, font=f(SERIF, 34), fill=INK); y += 58
    y += 30
    for lab in fields:
        field(d, 90, y, lab, 820); y += 70
    seal(d, 220, H - 210); signature(d, 640, H - 230, seed)
    d.text((760, H - 160), signer, font=f(SERIF, 28), fill=INK, anchor="ma")
    im.save(f"gfx/doc_{name}.png"); print(name)


def scorecard(seed, name="scorecard"):
    im, d = base((236, 236, 250))
    d.text((W / 2, 110), "SCORE CARD", font=f(SERIFB, 64), fill=INK, anchor="mm")
    d.text((W / 2, 190), "Entrance Examination", font=f(SERIF, 38), fill=INK, anchor="mm")
    # photo box (plain silhouette, no face)
    d.rectangle([700, 290, 900, 520], outline=INK, width=3); silhouette(d, 700, 290, 200, 230)
    y = 300
    for lab in ("Application No.", "Name of Candidate", "Category", "Date of Birth"):
        field(d, 90, y, lab, 560); y += 62
    x0, x1, x3, y = 90, 560, 910, 600
    d.rectangle([x0, y, x3, y + 64], fill=(225, 228, 244)); d.rectangle([x0, y, x3, y + 64 + 4 * 72], outline=INK, width=3)
    d.text((x0 + 20, y + 14), "Section", font=f(SERIFB, 34), fill=INK); d.text((x1 + 20, y + 14), "Score", font=f(SERIFB, 34), fill=INK)
    d.line([x1, y, x1, y + 64 + 4 * 72], fill=INK, width=2)
    rnd = random.Random(seed); yy = y + 64
    for s in ("Section A", "Section B", "Section C", "Total"):
        d.line([x0, yy, x3, yy], fill=FAINT, width=2)
        d.text((x0 + 20, yy + 18), s, font=f(SERIFB if s == "Total" else SERIF, 34), fill=INK)
        d.text((x1 + 30, yy + 18), f"{rnd.randint(60, 95)}.{rnd.randint(10, 99)}" if s != "Total" else "Percentile  91.45", font=f(SERIFB if s == "Total" else SERIF, 34), fill=INK)
        yy += 72
    d.text((90, yy + 60), "Status:  QUALIFIED", font=f(SERIFB, 36), fill=INK)
    seal(d, 220, H - 210); signature(d, 640, H - 230, seed)
    d.text((690, H - 160), "Examination Authority", font=f(SERIF, 26), fill=INK)
    im.save(f"gfx/doc_{name}.png"); print(name)


def silhouette(d, x, y, w, h, bg=(214, 228, 242), fg=(150, 160, 175)):
    d.rectangle([x + 3, y + 3, x + w - 3, y + h - 3], fill=bg)
    cx = x + w / 2; r = w * 0.2
    d.ellipse([cx - r, y + h * 0.18, cx + r, y + h * 0.18 + 2 * r], fill=fg)
    d.pieslice([x + w * 0.12, y + h * 0.62, x + w * 0.88, y + h * 1.25], 180, 360, fill=fg)


def id_card(name="idcard"):
    CW, CH = 856, 540
    from PIL import Image as I
    im = I.new("RGB", (CW, CH), (246, 248, 252)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, CW, 110], fill=(40, 70, 130)); d.text((CW / 2, 55), "IDENTITY CARD", font=f(SERIFB, 54), fill=(255, 255, 255), anchor="mm")
    silhouette(d, 40, 150, 220, 280)
    for i, lab in enumerate(("Name", "Date of Birth", "ID No.", "Address")):
        d.text((300, 160 + i * 75), lab, font=f(SERIF, 32), fill=INK)
        d.line([300 + d.textlength(lab, font=f(SERIF, 32)) + 14, 192 + i * 75, CW - 40, 192 + i * 75], fill=FAINT, width=3)
    d.rectangle([0, CH - 40, CW, CH], fill=(40, 70, 130))
    im.save(f"gfx/doc_{name}.png"); print(name)


def photo(name="photo"):
    from PIL import Image as I
    im = I.new("RGB", (350, 450), (255, 255, 255)); d = ImageDraw.Draw(im)
    silhouette(d, 12, 12, 326, 426, bg=(198, 222, 244), fg=(120, 132, 150))
    im.save(f"gfx/doc_{name}.png"); print(name)


if __name__ == "__main__":
    marksheet("Class X Examination", ["English", "Hindi", "Mathematics", "Science", "Social Science"], 10, "class10")
    marksheet("Class XII Examination", ["English", "Physics", "Chemistry", "Mathematics", "Computer Science"], 12, "class12")
    certificate("TRANSFER CERTIFICATE", ["This is to certify that the student named", "below was a bonafide student of this school", "and has left with no dues pending."], 3, "tc")
    certificate("MIGRATION CERTIFICATE", ["The board has no objection to the student", "named below continuing studies at any", "other board or university."], 4, "migration", tint=(232, 242, 236), signer="Registrar")
    scorecard(7)
    certificate("INCOME CERTIFICATE", ["This is to certify that the annual income", "of the family of the person named below,", "from all sources, is as stated here."], 5, "income", tint=(240, 236, 248),
                fields=("Name", "Father's / Mother's Name", "Address", "Annual family income", "Date of issue"), signer="Issuing Authority")
    id_card(); photo()
