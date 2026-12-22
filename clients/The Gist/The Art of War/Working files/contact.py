import sys
from PIL import Image
files = sys.argv[2:]; cols = 4; w, h = 640, 360
rows = (len(files) + cols - 1) // cols; sheet = Image.new("RGB", (cols * w, rows * h), "black")
for i, f in enumerate(files): sheet.paste(Image.open(f).convert("RGB").resize((w, h)), ((i % cols) * w, (i // cols) * h))
sheet.save(sys.argv[1], quality=88); print(sheet.size)
