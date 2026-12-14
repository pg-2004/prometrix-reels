"""Part 3's graphics from stage/visual2.html, drawn frame by frame in Chrome. Run with _tools/pwenv, after clean2.py.
  python visual2.py stills myth|list1|cornea|femto <seconds> ...   -> qc/vis2_<name>.png
  python visual2.py make <name> [name ...]                               -> out/<shot>_vis.mp4 (24 fps, same frames as the clip), or out/femto.mp4"""
import io, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
URL = (Path(__file__).parent / "stage/visual2.html").resolve().as_uri(); W, H = 1920, 1080; FAR = 99
# name: (clip, output, page mode, when the panel and its lines appear in seconds of the output, first and last second with the graphic)
JOB = {"myth": ("d_myth_hd", "d_myth_vis", "myth", None, 1.2, 5.2), "list1": ("JOIN", "d_list1_vis", "list", [.05, 1.15, 3.2, 5.1, FAR, FAR], 0, 99),
       "cornea": ("d_lasik2_hd", "d_lasik2_vis", "list", [-9, -9, -9, -9, .55, 4.4], 0, 99), "femto": (None, "femto", "femto", None, 0, 99)}
# list1 joins two takes from the same camera: "Umar ..." (d_umar from frame 17, 68 frames), then "Number ... Pregnancy ..." (d_lasik1 from frame 97, 104 frames), with a very short dissolve
U0, UN, L0, LN, X = 17, 68, 97, 104, 4
NF = 332                                                              # the full-screen part: 415 frames at 30
def enc(o): return subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "24", "-i", "-", "-c:v", "libx264", "-crf", "14", "-preset", "medium", "-pix_fmt", "yuv420p", o], stdin=subprocess.PIPE)
def grab(k, f0, n): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"out/{k}.mp4", "-vf", f"select=between(n\\,{f0}\\,{f0+n-1})", "-fps_mode", "passthrough", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout, np.uint8).reshape(-1, H, W, 3)
def frames(j):
    if j[0] == "JOIN":
        h = X // 2; u, l = grab("d_umar_hd", U0, UN + h), grab("d_lasik1_hd", L0 - h, LN + h)
        for k in range(UN + LN):
            w = min(1, max(0, (k - (UN - h) + 1) / (X + 1))); yield u[k] if w == 0 else l[k - UN + h] if w == 1 else np.rint(u[k] * (1 - w) + l[k - UN + h] * w).astype(np.uint8)
    elif j[0]:
        r = subprocess.Popen(["ffmpeg", "-v", "error", "-i", f"out/{j[0]}.mp4", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
        while len(f := r.stdout.read(W * H * 3)) == W * H * 3: yield np.frombuffer(f, np.uint8).reshape(H, W, 3)
    else: yield from (None for _ in range(NF))
def put(j, k, f):
    t = k / 24
    if f is None: return np.asarray(shot(j, t).convert("RGB"))
    return np.asarray(Image.alpha_composite(Image.fromarray(f).convert("RGBA"), shot(j, t)).convert("RGB")) if j[4] <= t <= j[5] else f
with sync_playwright() as pw:
    b = pw.chromium.launch(channel="chrome"); p = b.new_page(viewport={"width": W, "height": H}); p.goto(URL); p.evaluate("window.ready")
    def shot(j, t): p.evaluate("([m,t,T])=>render(m,t,T)", [j[2], t, j[3]]); return Image.open(io.BytesIO(p.screenshot(omit_background=True))).convert("RGBA")
    if sys.argv[1] == "stills":
        j, ks = JOB[sys.argv[2]], [round(float(x) * 24) for x in sys.argv[3:]]; s = Image.new("RGB", (2 * 960, 540 * ((len(ks) + 1) // 2))); i = 0
        for k, f in enumerate(frames(j)):
            if k in ks: s.paste(Image.fromarray(put(j, k, f)).resize((960, 540), Image.LANCZOS), (960 * (i % 2), 540 * (i // 2))); i += 1
        s.save(f"qc/vis2_{sys.argv[2]}.png"); print("ok")
    else:
        for n in sys.argv[2:]:
            j = JOB[n]; o = enc(f"out/{j[1]}.mp4"); c = 0
            for k, f in enumerate(frames(j)): o.stdin.write(put(j, k, f).tobytes()); c += 1
            o.stdin.close(); o.wait(); print(j[1], "frames", c, flush=True)
    b.close()
