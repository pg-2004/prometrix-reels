"""The whole picture, 300 frames = 10.0 s, 1080x1920, 30 fps: shot cA wide (0-CUT), the same take 1.2x closer (CUT-201), end card (201-300).
Clip sound is dropped (thuds are in bed.py).   python pic.py [CUT frame]   -> out/pic.mp4"""
import subprocess, sys
from pathlib import Path
from PIL import Image
from cast_paths import FFMPEG as FF
import endcard
OUT = Path(__file__).parent / "out"; W, H = 1080, 1920; CUT = int(sys.argv[1]) if len(sys.argv) > 1 else 114; CARD = 201
FX, FY, Z = 0.60, 0.36, 1.2                    # centre of the closer framing
rd = subprocess.Popen([FF, "-v", "error", "-i", str(OUT / "cA.mp4"), "-vf", f"fps=30,scale={W}:{H}:flags=lanczos", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
wr = subprocess.Popen([FF, "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
    "-c:v", "libx264", "-crf", "15", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-t", "10", str(OUT / "pic.mp4")], stdin=subprocess.PIPE)
SH = Image.linear_gradient("L").resize((W, 620)).point(lambda v: round(v * 0.72)); BLK = Image.new("RGB", (W, 620), (3, 10, 24))
def grab(i):
    im = frame(i); im.paste(BLK, (0, H - 620), SH); return im                 # dark foot so the white lines read
def frame(i):
    im = Image.frombytes("RGB", (W, H), rd.stdout.read(W * H * 3))
    if i < CUT: return im
    w, h = W / Z, H / Z; x = min(max(FX * W - w / 2, 0), W - w); y = min(max(FY * H - h / 2, 0), H - h)
    return im.resize((W, H), Image.LANCZOS, box=(x, y, x + w, y + h))
for i in range(CARD): im = grab(i); wr.stdin.write(im.tobytes())
rd.stdout.close(); n = CARD
for im in endcard.frames(im): wr.stdin.write(im.tobytes()); n += 1
wr.stdin.close(); wr.wait(); print("frames", n)
