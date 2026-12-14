"""Crops the 2:3 gpt-image stills to the 9:16 first frames uploaded to CAST (ids in state.json as <key>_916).
  pwenv python crop916.py   -> <key>_916.png  (the _916 files are not kept in git: run this to get them back)"""
from PIL import Image
X = {"f1": 40, "f2": 130, "f3": 160, "room": 80, "wet": 80, "mess1": 40, "mess2": 130, "mess3": 160}      # left edge of the 864 px wide crop
for k, x in X.items(): Image.open(f"{k}.png").convert("RGB").crop((x, 0, x + 864, 1536)).resize((1080, 1920), Image.LANCZOS).save(f"{k}_916.png")
