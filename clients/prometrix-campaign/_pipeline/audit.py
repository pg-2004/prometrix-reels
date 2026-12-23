"""Audit every clip of a cohort: file, frames, size, plus count on screen vs names the builder now finds."""
import json, os, re, subprocess, sys
from pathlib import Path
os.environ["COHORT"] = sys.argv[1]
from cohort import C, LOCS, folder
FF = "D:/My Agent/CAST/backend/venv/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v7.1.exe"
bad = []
for loc in LOCS:
    reel = Path(__file__).parent.parent / folder(loc); wf = reel / "Working files" / "rec"
    mp4 = list(reel.glob("*WhatsApp*.mp4"))
    src = open("timeline.py", encoding="utf-8").read()
    sys.argv = ["x", str(wf), loc]
    g = {}
    try:
        exec(src[:src.index("N = len(names)")], g); newn = len(g["names"])
    except Exception as e:
        newn = f"ERR {e}"
    shown = None
    if (wf / "texts.json").exists():
        shown = json.load(open(wf / "texts.json", encoding="utf-8")).get("n")
    size = round(mp4[0].stat().st_size / 1048576, 1) if mp4 else None
    why = []
    if not mp4: why.append("no file")
    if mp4 and size > 15: why.append("big")
    if isinstance(newn, str) or newn < 2: why.append("names?")
    if shown != newn: why.append("count differs")
    print(f"{loc:20} file={'Y' if mp4 else 'N'} MB={size} shown={shown} found={newn} {'REDO: ' + ','.join(why) if why else 'ok'}")
    if why: bad.append(loc)
print("REDO", bad)
