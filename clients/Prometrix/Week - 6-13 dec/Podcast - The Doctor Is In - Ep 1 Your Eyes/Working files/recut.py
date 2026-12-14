"""Opening v2: only footage where the doctor's face is his own (he turned sideways at 1.4-8.8 s of w1_open, and that side face is invented).
  0.00-2.92 s  camera A, wide, lights come up: his half comes from 0-1.17 s of the same clip, slowed down; Piyush's half is untouched
  2.92-8.96 s  camera C on Piyush (same crop as camC_piyush.png) while he speaks
  8.96-end     camera A again: the doctor faces front
  python recut.py          -> out/w1_recut.mp4 (720p source picture, lights not applied) and out/w1_open_v2.mp4 (1080p)"""
import subprocess, numpy as np
from PIL import Image, ImageFilter
import opening as op
W, H, FPS = 1280, 720, 24
CUT1, CUT2 = 70, 215                     # frames
C = (453, 202, 827, 465)                 # camera C inside the wide
SEAM = (575, 600)                        # between the two men, nothing moves here
def read(args, w, h):
    b = subprocess.run(["ffmpeg", "-v", "error", *args, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE, stdin=subprocess.DEVNULL).stdout
    return np.frombuffer(b, np.uint8).reshape(-1, h, w, 3)
if __name__ == "__main__":
    f = read(["-i", "out/w1_open.mp4"], W, H); k = 28 / CUT1
    slow = read(["-t", "1.25", "-i", "out/w1_open.mp4", "-vf", f"setpts=PTS/{k:.5f},minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1"], W, H)
    print("frames", len(f), "slowed", len(slow)); assert len(slow) >= CUT1
    m = np.clip((SEAM[1] - np.arange(W)) / (SEAM[1] - SEAM[0]), 0, 1).astype(np.float32)[None, :, None]
    out = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1920x1080", "-r", "24", "-i", "-", "-c:v", "libx264", "-crf", "12", "-preset", "medium", "-pix_fmt", "yuv420p", "out/w1_open_v2.mp4"], stdin=subprocess.PIPE)
    # the two mugs never move: use the sharp ones from the still, so their logo stays readable
    still = {k: np.asarray(Image.open(f"frames_src/{p}").convert("RGB").resize((1920, 1080), Image.LANCZOS), np.float32) for k, p in (("A", "camA_wide.png"), ("C", "camC_piyush.png"))}
    def mugmask(boxes):
        z = Image.new("L", (1920, 1080)); [z.paste(255, b) for b in boxes]; return (np.asarray(z.filter(ImageFilter.GaussianBlur(4)), np.float32) / 255)[..., None]
    A = [(788, 868, 910, 986), (1100, 868, 1222, 986)]
    c = lambda b: tuple(int(v) for v in ((b[0] / 1.5 - C[0]) * 1920 / C[2], (b[1] / 1.5 - C[1]) * 1080 / C[3], (b[2] / 1.5 - C[0]) * 1920 / C[2], (b[3] / 1.5 - C[1]) * 1080 / C[3]))
    MA, MC = mugmask(A), mugmask([c(b) for b in A])
    S = op.Set(f[0].astype(np.float32))
    for i in range(len(f)):
        g = f[i].astype(np.float32)
        if i < CUT1: g = slow[i].astype(np.float32) * m + g * (1 - m); g = S.light(g, i / FPS) if i / FPS < 2.7 else g
        im = Image.fromarray(np.clip(g, 0, 255).astype(np.uint8))
        if CUT1 <= i < CUT2: im = im.crop((C[0], C[1], C[0] + C[2], C[1] + C[3])).resize((1920, 1080), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2.2, 70, 2))
        else: im = im.resize((1920, 1080), Image.LANCZOS)
        mk, st = (MC, still["C"]) if CUT1 <= i < CUT2 else (MA, still["A"])
        a = np.asarray(im, np.float32)
        if i >= 66: a = a * (1 - mk) + st * mk          # from the moment the lights are fully up
        out.stdin.write(np.clip(a, 0, 255).astype(np.uint8).tobytes())
    out.stdin.close(); out.wait()
