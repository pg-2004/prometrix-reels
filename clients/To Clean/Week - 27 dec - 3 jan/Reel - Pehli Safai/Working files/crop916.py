"""Crops the 2:3 gpt-image stills to the 9:16 first frames uploaded to CAST (ids in state.json as <key>_916).   python crop916.py"""
from PIL import Image
X = {"s_hook": 80, "s_hob": 60, "s_tiles": 80, "s_tap": 80, "s_pour": 80, "s_mop": 80, "s_end": 160}
for k, x in X.items(): Image.open(f"{k}.png").convert("RGB").crop((x, 0, x + 864, 1536)).resize((1080, 1920), Image.LANCZOS).save(f"{k}_916.png")
