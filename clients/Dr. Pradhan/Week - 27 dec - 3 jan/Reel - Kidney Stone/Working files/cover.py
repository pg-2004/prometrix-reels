"""Covers for the Dr Pradhan "Kidney Stone" reel, from the 3D body first frame (no new AI).
  python cover.py  -> ../cover.jpg (full 9:16) and ../cover 3x4-safe.jpg (all text inside Instagram's 3:4 grid crop, y 240-1680)"""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
HERE = Path(__file__).parent; W, H = 1080, 1920; NAVY = (18, 44, 64); YELLOW = (255, 212, 0)
SERIF = "C:/Windows/Fonts/times.ttf"; SANS = "C:/Windows/Fonts/segoeui.ttf"


def shade(img, top, bottom):
    y = np.linspace(0, 1, H)
    a = np.maximum(np.clip((top - y) / top, 0, 1) ** 1.2 * 0.9, np.clip((y - bottom) / (1 - bottom), 0, 1) ** 1.2 * 0.92)
    s = np.zeros((H, W, 4), np.uint8); s[..., :3] = NAVY; s[..., 3] = (np.repeat(a[:, None], W, 1) * 255).astype(np.uint8)
    return Image.alpha_composite(img.convert("RGBA"), Image.fromarray(s))


def centre(d, y, txt, font, fill):
    for line in txt.split("\n"):
        w = d.textlength(line, font=font); d.text(((W - w) / 2, y), line, font=font, fill=fill); y += font.size * 1.15
    return y


def make(name, y_title, y_name, top, bottom, drop=0, name_px=72, role_px=34,
         role="Robotic Uro-Oncologist · Shalby International Hospital, Gurugram"):
    src = Image.open(HERE / "body_first.png").convert("RGB"); base = Image.new("RGB", (W, H), NAVY); base.paste(src, (0, drop))   # drop: photo moved down
    img = shade(base, top, bottom); d = ImageDraw.Draw(img)
    y = centre(d, y_title, "Pathri hai…\npar dard nahin?", ImageFont.truetype(SERIF, 96), (255, 255, 255))
    centre(d, y + 14, "A kidney stone, but no pain?", ImageFont.truetype(SERIF, 44), YELLOW)
    y = centre(d, y_name, "Dr Aditya Pradhan", ImageFont.truetype(SERIF, name_px), (255, 255, 255))
    centre(d, y + 4, role, ImageFont.truetype(SERIF, role_px), (230, 236, 242))
    img.convert("RGB").save(HERE.parent / name, quality=92); print("wrote", name)


make("cover.jpg", 1180, 1690, 0.10, 0.58, drop=0)   # title low, over the dark lower body; kidney and stone stay clear above
make("cover 3x4-safe.jpg", 1060, 1500, 0.10, 0.52, drop=0, name_px=60, role_px=32, role="Robotic Uro-Oncologist")   # all text inside y 240-1680
