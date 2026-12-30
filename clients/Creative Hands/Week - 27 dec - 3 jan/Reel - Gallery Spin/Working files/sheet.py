"""Contact sheet of out/st_<t>.jpg stills.  python sheet.py out/sheet.jpg t1 t2 ..."""
import sys
from PIL import Image, ImageDraw
ts = sys.argv[2:]; W, H = 270, 480; cols = 8; rows = (len(ts) + cols - 1) // cols
S = Image.new("RGB", (cols * W, rows * (H + 24)), "white"); d = ImageDraw.Draw(S)
for i, t in enumerate(ts):
    im = Image.open(f"out/st_{t}.jpg").resize((W, H)); x, y = (i % cols) * W, (i // cols) * (H + 24)
    S.paste(im, (x, y)); d.text((x + 4, y + H + 4), f"t={t}", fill="black")
S.save(sys.argv[1], quality=88)
