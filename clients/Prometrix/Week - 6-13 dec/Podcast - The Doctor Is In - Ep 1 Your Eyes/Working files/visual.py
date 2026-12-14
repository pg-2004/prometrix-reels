"""Visual 1 (cataract) from stage/visual1.html, drawn frame by frame in Chrome. Run with _tools/pwenv.
  python visual.py stills panel 5.0 6.5 ... | stills full 0.8 ...   -> qc/vis_<mode>.png
  python visual.py panel   -> out/d_cat1_vis2.mp4 (the diagram beside the doctor, over out/d_cat1_c.mp4)
  python visual.py full    -> out/signs.mp4 (184 frames at 24 fps: what a patient sees)"""
import io, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
URL = (Path(__file__).parent / "stage/visual1.html").resolve().as_uri(); W, H = 1920, 1080
def enc(o): return subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "24", "-i", "-", "-c:v", "libx264", "-crf", "14", "-preset", "medium", "-pix_fmt", "yuv420p", o], stdin=subprocess.PIPE)
with sync_playwright() as pw:
    b = pw.chromium.launch(channel="chrome"); p = b.new_page(viewport={"width": W, "height": H}); p.goto(URL); p.evaluate("window.ready")
    def shot(m, t): p.evaluate(f"render('{m}',{t})"); return Image.open(io.BytesIO(p.screenshot(omit_background=True))).convert("RGBA")
    def base(t): return Image.open(io.BytesIO(subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", "out/d_cat1_c.mp4", "-frames:v", "1", "-f", "image2pipe", "-c:v", "png", "-"], capture_output=True).stdout)).convert("RGBA")
    if sys.argv[1] == "stills":
        m, ts = sys.argv[2], [float(x) for x in sys.argv[3:]]; s = Image.new("RGB", (3 * 800, 450 * ((len(ts) + 2) // 3)))
        for i, t in enumerate(ts):
            im = shot(m, t); im = Image.alpha_composite(base(t), im) if m == "panel" else im; s.paste(im.convert("RGB").resize((800, 450), Image.LANCZOS), (800 * (i % 3), 450 * (i // 3)))
        s.save(f"qc/vis_{m}.png"); print("ok")
    elif sys.argv[1] == "full":
        o = enc("out/signs.mp4")
        for k in range(184): o.stdin.write(np.asarray(shot("full", k / 24).convert("RGB")).tobytes())
        o.stdin.close(); o.wait(); print("signs 184 frames")
    else:
        r = subprocess.Popen(["ffmpeg", "-v", "error", "-i", "out/d_cat1_c.mp4", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE); o = enc("out/d_cat1_vis2.mp4"); k = 0
        while len(f := r.stdout.read(W * H * 3)) == W * H * 3:
            t = k / 24
            if t >= 4.2: f = np.asarray(Image.alpha_composite(Image.frombytes("RGB", (W, H), f).convert("RGBA"), shot("panel", min(t, 9.74))).convert("RGB")).tobytes()
            o.stdin.write(f); k += 1
        o.stdin.close(); o.wait(); print("panel frames", k)
    b.close()
