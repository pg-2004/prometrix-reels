"""Blue-ballpoint handwriting composited onto the sheet. Coordinates are in the 864x1536 plate (page.json); everything is
rendered at the output size (1080x1920 -> scale 1.25). Ink multiplies into the paper, so the paper's own light shows through,
and it is hidden wherever the hand is (occlusion mask from difference against the clean plate).
"""
import json, random
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).parent
PAGE = json.loads((HERE / "page.json").read_text())
LINES, MX = PAGE["lines"], PAGE["margin_x"]
OUT_W, OUT_H = 1080, 1920; S = OUT_W / PAGE["size"][0]          # 1.25
FONT = "C:/Windows/Fonts/Inkfree.ttf"
INK = np.array([18, 32, 112], np.float32)                         # ballpoint blue

# the list (hook). line index -> text. Line 2 is the title.
HOOK = [(2, "Career options", 30, True), (3, "1. Doctor", 30, False), (4, "2. Engineer", 30, False), (5, "3. CA", 30, False), (6, "4.", 30, False)]

# illustrative real occupations for the fill (open item: client checks them). Two columns, from line 8 down.
NAMES = ["Psychologist", "Architect", "Data Scientist", "Animator", "Journalist", "Wildlife Biologist", "Chef", "UX Designer",
         "Lawyer", "Audiologist", "Pilot", "Fashion Designer", "Actuary", "Urban Planner", "Physiotherapist", "Game Designer",
         "Forensic Scientist", "Economist", "Event Manager", "Interior Designer", "Speech Therapist", "Agricultural Scientist",
         "Occupational Therapist", "Ethical Hacker", "Content Writer", "Nutritionist", "Product Manager", "Archaeologist",
         "Translator", "Hotel Manager", "Photographer", "Sports Coach", "Geologist", "Diplomat", "Teacher", "Veterinarian",
         "Policy Analyst", "Graphic Designer", "Film Editor", "Marine Biologist", "Sound Designer", "Pharmacist"]


def _font(px): return ImageFont.truetype(FONT, int(round(px * S)))


def layer(items, reveal=None):
    """items: list of (text, x, baseline_y, size_px, bold, angle_deg) in plate px. reveal: list of 0..1 per item (left-to-right
    write-on). Returns float alpha HxW (0..1) at output size."""
    canvas = Image.new("L", (OUT_W, OUT_H), 0)
    for i, (text, x, by, size, bold, ang) in enumerate(items):
        r = 1.0 if reveal is None else reveal[i]
        if r <= 0: continue
        f = _font(size); asc, desc = f.getmetrics()
        w = int(f.getlength(text)) + 12; h = asc + desc + 12
        tile = Image.new("L", (w, h), 0); d = ImageDraw.Draw(tile)
        d.text((4, 4), text, font=f, fill=255); d.text((5, 4), text, font=f, fill=150)   # ballpoint weight
        if bold: d.text((5, 5), text, font=f, fill=255)
        if bold:  # underline, a little wobbly
            uy = 4 + asc + 5; d.line([(4, uy), (w * 0.55, uy + 1), (w - 8, uy - 1)], fill=200, width=max(2, int(2 * S)))
        if r < 1:  # write-on: soft wipe from the left
            ramp = np.clip((np.arange(w) / w - r) / 0.04, 0, 1)
            tile = Image.fromarray((np.asarray(tile, np.float32) * (1 - ramp)[None, :]).astype(np.uint8))
        tile = tile.rotate(ang, resample=Image.BICUBIC, expand=True)
        canvas.paste(tile, (int(x * S) - 4, int(by * S) - 4 - asc + int(2 * S)), tile)
    canvas = canvas.filter(ImageFilter.GaussianBlur(0.7))
    return np.asarray(canvas, np.float32) / 255 * 0.92


def hook_items():
    rnd = random.Random(7)
    return [(t, MX + 14 + (0 if i else 6), LINES[li] - 3, sz, b, rnd.uniform(-0.7, 0.7)) for i, (li, t, sz, b) in enumerate(HOOK)]


def fill_items():
    """names on lines 8.. in two columns, then squeezed small extras in the gaps and margins."""
    rnd = random.Random(11); out = []
    names = NAMES[:]; k = 0
    col_x = [MX + 14, MX + 14 + 300]
    for li in range(8, len(LINES)):
        for cx in col_x:
            if k >= len(names): break
            out.append((names[k], cx + rnd.uniform(-4, 6), LINES[li] - 3, 27, False, rnd.uniform(-1.2, 1.2))); k += 1
    return out


def overflow_items():
    """smaller names squeezed where there is still room: after short names in each column, the top and bottom margins,
    and sideways up the right margin. Nothing overlaps a main name: the page just can't hold them."""
    rnd = random.Random(5); out = []; pool = NAMES[::-1]; j = 0
    f = _font(27)
    for (text, x, by, size, b, ang) in fill_items():
        room = (300 if x < MX + 200 else PAGE["sheet"][2] - 30 - (MX + 314)) - f.getlength(text) / S
        if room > 95:
            nm = pool[j % len(pool)]; j += 1
            out.append((nm, x + f.getlength(text) / S + 14, by - 1, 16, False, rnd.uniform(-3, 3)))
    sx0, sy0, sx1, sy1 = PAGE["sheet"]
    for k, y in enumerate([sy0 + 26, sy0 + 50, sy1 - 30]):
        for xx in ([MX + 20, MX + 210, MX + 400] if k < 2 else [MX + 20, MX + 260]):
            out.append((pool[j % len(pool)], xx + rnd.uniform(-8, 8), y, 16, False, rnd.uniform(-3, 3))); j += 1
    for k in range(7):   # up the right margin, sideways
        out.append((pool[j % len(pool)], sx1 - 22, 330 + k * 120, 15, False, 90 + rnd.uniform(-2, 2))); j += 1
    return out


def comp(frame, alpha, occl=None):
    """frame float HxWx3 at output size; alpha HxW; occl HxW 0..1 where the hand is (ink hidden)."""
    a = alpha if occl is None else alpha * (1 - occl)
    return frame * (1 - a[..., None]) + (frame * INK / 255) * a[..., None]


def occlusion(frame, plate, thresh=34.0):
    d = np.abs(frame - plate).max(axis=2)
    m = (d > thresh).astype(np.float32)
    im = Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(3))
    return np.asarray(im, np.float32) / 255


if __name__ == "__main__":   # preview: hook on fA, full page on fB
    up = lambda p: np.asarray(Image.open(HERE / p).convert("RGB").resize((OUT_W, OUT_H), Image.LANCZOS), np.float32)
    fa, fb = up("fA9.png"), up("fB9.png")
    hm = np.asarray(Image.open(HERE / "hand_mask9.png").resize((OUT_W, OUT_H)), np.float32) / 255
    a1 = comp(fa, layer(hook_items()), hm)
    a2 = comp(fb, np.clip(layer(hook_items()) + layer(fill_items()) + layer(overflow_items()), 0, 0.92))
    Image.fromarray(np.hstack([a1, a2]).clip(0, 255).astype(np.uint8)).resize((1080, 960)).save(HERE / "out" / "ink_preview.jpg", quality=90)
    print("out/ink_preview.jpg")
