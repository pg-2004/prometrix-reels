"""Parallel runs in one process (one state.json).  python batch.py gen fB fC fD | clip cB cC cD   (6 s Omni each, first frame f?_916)"""
import sys
from concurrent.futures import ThreadPoolExecutor
import studio as S
def job(k):
    if sys.argv[1] == "gen": S.gen(k, f"prompts/{k}.txt", "nurse_ref")
    else: S.clip(k, f"prompts/{k}.txt", 6, "f" + k[1:] + "_916")
with ThreadPoolExecutor(3) as ex:
    for f in [ex.submit(job, k) for k in sys.argv[2:]]: f.result()
