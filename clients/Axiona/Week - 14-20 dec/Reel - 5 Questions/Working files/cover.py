"""Cover for the Axiona "5 questions" reel: the hook frame with the logo bottom-centre (the brief's reel-cover rule),
everything inside Instagram's 3:4 grid crop (y 240-1680). Writes ../cover.jpg and ../cover 3x4-safe.jpg (the same image).
  python cover.py"""
import numpy as np
from PIL import Image
import q5, kit
img = q5.backdrop(0.0)
q5.paste(img, q5.HOOK1, 540, 620); q5.paste(img, q5.HOOK2, 540, 760)
q5.paste(img, q5.HOOK3, 540, 910 + q5.HOOK3.shape[0] / 2 - 30)
q5.paste(img, q5.HOOK_PILL, 540, 1150)
L = kit.LOGO_S; s = 520 / L.shape[1]
lg = np.stack([np.asarray(Image.fromarray(L[..., k], "F").resize((520, int(L.shape[0] * s)), Image.LANCZOS)) for k in range(4)], -1)
q5.paste(img, lg, 540, 1480)
im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
for name in ("cover.jpg", "cover 3x4-safe.jpg"): im.save(kit.HERE.parent / name, quality=92)
print("covers")
