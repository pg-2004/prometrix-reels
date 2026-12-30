"""Ep 2's HTML graphics (stage/visual_ep2.html), drawn frame by frame in Chrome over a clip. Run with _tools/pwenv from this folder.
  python visual_ep2.py stills <job> <seconds> ...   -> qc/vis_<job>.png
  python visual_ep2.py make <job> [job ...]         -> out/<output>.mp4 (24 fps; over a clip, the same frames as the clip)"""
import io, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
HERE = Path(__file__).parent; (HERE / "qc").mkdir(exist_ok=True)
URL = (HERE / "stage/visual_ep2.html").resolve().as_uri(); W, H = 1920, 1080
FFMPEG = "ffmpeg"
# job: (clip under it or None, output, page mode, option, first second with the graphic, frames when there is no clip)
JOB = {"stones": ("d_stone2_hd", "d_stone2_vis", "list", "stones", 0.0, 0), "prevent": ("d_stone3_hd", "d_stone3_vis", "list", "prevent", 0.0, 0),
       "rob1": ("d_rob1_hd", "d_rob1_vis", "list", "rob1", 0.0, 0), "rob2": ("d_rob2_hd", "d_rob2_vis", "list", "rob2", 0.0, 0),
       "recap": ("p_close_hd", "p_close_vis", "list", "recap", 0.0, 0), "tstones": ("d_bph1_hd", "x", "list", "stones", 0.0, 0), "trob2": ("d_bph1_hd", "x", "list", "rob2", 0.0, 0), "trecap": ("p_bph2_hd", "x", "list", "recap", 0.0, 0), "tprev": ("d_bph1_hd", "x", "list", "prevent", 0.0, 0),
       "endcard": (None, "endcard_ep2", "end", None, 0, 216)}
def enc(o): return subprocess.Popen([FFMPEG, "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "24", "-i", "-", "-c:v", "libx264", "-crf", "14", "-preset", "medium", "-pix_fmt", "yuv420p", o], stdin=subprocess.PIPE)
def frames(j):
    if j[0]:
        r = subprocess.Popen([FFMPEG, "-v", "error", "-i", str(HERE / f"out/{j[0]}.mp4"), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
        while len(f := r.stdout.read(W * H * 3)) == W * H * 3: yield np.frombuffer(f, np.uint8).reshape(H, W, 3)
    else: yield from (None for _ in range(j[5]))
with sync_playwright() as pw:
    b = pw.chromium.launch(channel="chrome"); p = b.new_page(viewport={"width": W, "height": H}); p.goto(URL); p.evaluate("window.ready")
    def shot(j, t): p.evaluate("([m,t,k])=>render(m,t,k)", [j[2], t, j[3]]); return Image.open(io.BytesIO(p.screenshot(omit_background=True))).convert("RGBA")
    def put(j, k, f):
        t = k / 24
        if f is None: return np.asarray(shot(j, t).convert("RGB"))
        return np.asarray(Image.alpha_composite(Image.fromarray(f).convert("RGBA"), shot(j, t)).convert("RGB")) if t >= j[4] else f
    if sys.argv[1] == "stills":
        j, ks = JOB[sys.argv[2]], [round(float(x) * 24) for x in sys.argv[3:]]; s = Image.new("RGB", (2 * 960, 540 * ((len(ks) + 1) // 2))); i = 0
        for k, f in enumerate(frames(j)):
            if k in ks: s.paste(Image.fromarray(put(j, k, f)).resize((960, 540), Image.LANCZOS), (960 * (i % 2), 540 * (i // 2))); i += 1
        s.save(HERE / f"qc/vis_{sys.argv[2]}.png"); print("ok")
    else:
        for n in sys.argv[2:]:
            j = JOB[n]; o = enc(str(HERE / f"out/{j[1]}.mp4")); c = 0
            for k, f in enumerate(frames(j)): o.stdin.write(put(j, k, f).tobytes()); c += 1
            o.stdin.close(); o.wait(); print(j[1], "frames", c, flush=True)
    b.close()
