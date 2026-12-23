"""Print a prop document onto a white sheet in a frame, keeping the frame's own light and shadow (multiply).
  python paste_doc.py <frame.png> <doc name> <x0> <y0> <x1> <y1> <out.png> [rotate_deg]
The box is the sheet's corners in the frame's pixels (find it with the white-pixel bbox)."""
import sys
import numpy as np
from PIL import Image, ImageFilter

frame, doc, x0, y0, x1, y1, out = sys.argv[1], sys.argv[2], *map(int, sys.argv[3:7]), sys.argv[7]
rot = float(sys.argv[8]) if len(sys.argv) > 8 else 0.0
im = Image.open(frame).convert("RGB"); W, H = im.size
d = Image.open(f"gfx/doc_{doc}.png").convert("RGB").resize((x1 - x0, y1 - y0), Image.LANCZOS)
if rot: d = d.rotate(rot, Image.BICUBIC, expand=False, fillcolor=(252, 251, 246))
d = d.filter(ImageFilter.GaussianBlur(0.6))                       # match the clip's softness
region = np.asarray(im.crop((x0, y0, x1, y1))).astype(float)
shade = region.mean(2, keepdims=True); shade = shade / np.percentile(shade, 95)   # paper light, 1.0 = brightest paper
ink = np.asarray(d).astype(float) / 255.0
mix = np.clip(ink * shade * 255 * 1.0, 0, 255)
mask = np.ones((y1 - y0, x1 - x0)); edge = 3
mask[:edge] *= np.linspace(0, 1, edge)[:, None]; mask[-edge:] *= np.linspace(1, 0, edge)[:, None]
mask[:, :edge] *= np.linspace(0, 1, edge)[None]; mask[:, -edge:] *= np.linspace(1, 0, edge)[None]
res = region * (1 - mask[..., None]) + mix * mask[..., None]
im.paste(Image.fromarray(res.astype(np.uint8)), (x0, y0)); im.save(out); print("saved", out)
