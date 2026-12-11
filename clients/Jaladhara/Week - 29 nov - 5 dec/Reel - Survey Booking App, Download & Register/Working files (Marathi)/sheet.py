"""Contact sheet of out/st_<t>.png stills: python sheet.py <name> <cols> t1 t2 ..."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw
HERE = Path(__file__).parent
name, cols, ts = sys.argv[1], int(sys.argv[2]), sys.argv[3:]
W, H = 1080 // cols, 1920 // cols
sheet = Image.new("RGB", (W * cols, H * ((len(ts) + cols - 1) // cols)), "white")
for i, t in enumerate(ts):
    im = Image.open(HERE / "out" / f"st_{t}.png").convert("RGB").resize((W, H)); ImageDraw.Draw(im).text((5, 5), t, fill="red")
    sheet.paste(im, ((i % cols) * W, (i // cols) * H))
sheet.save(HERE / "out" / f"{name}.jpg", quality=86)
