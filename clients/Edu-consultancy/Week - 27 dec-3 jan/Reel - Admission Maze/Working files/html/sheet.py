"""Contact sheet of out/st_<t>.jpg stills:  python sheet.py t1 t2 ...  -> out/sheet.jpg"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw
HERE = Path(__file__).parent; ts = sys.argv[1:]; cols = 7; w, h = 270, 480
sh = Image.new("RGB", (cols * w, -(-len(ts) // cols) * (h + 24)), "#111")
for i, t in enumerate(ts):
    im = Image.open(HERE / "out" / f"st_{t}.jpg").resize((w, h)); x, y = (i % cols) * w, (i // cols) * (h + 24)
    sh.paste(im, (x, y + 24)); ImageDraw.Draw(sh).text((x + 6, y + 5), f"{t} s", fill="#ddd")
sh.save(HERE / "out" / "sheet.jpg", quality=90)
