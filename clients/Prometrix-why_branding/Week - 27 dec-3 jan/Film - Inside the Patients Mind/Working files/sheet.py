"""Contact sheet of stage stills: python sheet.py out/sheet.jpg t1 t2 ...  (reads out/st_<t>.png, 4 per row, 480x270 each)"""
import sys
from PIL import Image, ImageDraw
ts = sys.argv[2:]; W, H, C = 480, 270, 4; R = (len(ts) + C - 1) // C
sh = Image.new("RGB", (W * C, (H + 22) * R), "#222"); d = ImageDraw.Draw(sh)
for i, t in enumerate(ts):
    im = Image.open(f"out/st_{t}.png").convert("RGB").resize((W, H)); x, y = (i % C) * W, (i // C) * (H + 22)
    sh.paste(im, (x, y + 22)); d.text((x + 6, y + 5), f"{t}s", fill="white")
sh.save(sys.argv[1], quality=88); print(sys.argv[1])
