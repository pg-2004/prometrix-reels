"""Finishing pass, second version: 1080p, colours matched to a clean clip of the same camera, sharp sign and mugs, clean chair and pot.
Shots that were chained from the last frame of the one before come out greenish, with a rough pattern on the chair: this repairs them for free.
  python clean2.py <clip key> <A|B|C> <reference key> <out name> [still]   -> out/<out name>.mp4 (same 24 fps frames), or qc/c2_<out name>.png (before | after | reference)
The colour match is a full colour map (any colour to any colour), learnt from what never moves plus the gown, shirt and skin."""
import io, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter
key, cam, ref, name = sys.argv[1:5]; W, H = 1920, 1080; TS = (0.2, 1.2, 2.2, 3.2, 4.2); SOFT = key in ("d_common", "d_cat1", "d_cat2", "p_sach", "p_number", "p_pakne")
STILL = Image.open({"A": "frames_src/camA_wide.png", "B": "frames_src/camB_doctor.png", "C": "frames_src/camC_piyush.png"}[cam]).convert("RGB").resize((W, H), Image.LANCZOS)
BOX = {"A": [(500, 46, 815, 392), (527, 581, 606, 655), (734, 581, 812, 655)], "B": [(755, 30, 1250, 310), (790, 580, 918, 700), (1105, 580, 1232, 700)], "C": [(70, 15, 580, 305), (112, 582, 236, 705), (430, 582, 558, 705)]}[cam]
CHAIR = {"A": [], "B": [(95, 345, 300, 720), (600, 535, 805, 655), (1185, 540, 1280, 655), (962, 572, 1066, 682)], "C": [(0, 520, 126, 655), (525, 505, 665, 665), (1070, 330, 1262, 720), (286, 574, 400, 690)]}[cam]
FACE = {"A": [(210, 220, 370, 390), (950, 220, 1100, 400)], "B": [(330, 60, 520, 290)], "C": [(760, 60, 1000, 290)]}[cam]
BODY = {"A": [(150, 400, 440, 680), (880, 440, 1180, 660)], "B": [(200, 320, 680, 690)], "C": [(680, 340, 1150, 700)]}[cam]
def mask(bs, blur): m = Image.new("L", (W, H)); [m.paste(255, tuple(int(v * 1.5) for v in b)) for b in bs]; return np.asarray(m.filter(ImageFilter.GaussianBlur(blur)), np.float32)[..., None] / 255
def med(src, w, h, flt):
    fs = []
    for t in TS:
        b = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", src, "-frames:v", "1", "-vf", flt, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, stdin=subprocess.DEVNULL).stdout
        if len(b) == w * h * 3: fs.append(np.frombuffer(b, np.uint8).reshape(h, w, 3).astype(np.float32))
    return np.median(fs, 0)
small = lambda k: med(f"out/{k}.mp4", 1280, 720, "scale=1280:720,gblur=sigma=2")
luma = lambda a: a @ np.array([.3, .59, .11], np.float32)
def feat(p): r, g, b = (p / 255).T; return np.stack([np.ones_like(r), r, g, b, r * r, g * g, b * b, r * g, r * b, g * b], 1)
def bands(a, boxes, kind, n=8):                                           # mean colour of the dark to light parts of the skin or the clothes
    out = []
    for x0, y0, x1, y1 in boxes:
        v = a[y0:y1, x0:x1].reshape(-1, 3); r, g, b = v.T; l = luma(v)
        m = (r > b * 1.22) & (r > g * 1.04) & (l > 60) & (l < 225) if kind == "skin" else ((b > r * 1.7) & (b > 55)) if kind == "gown" else (l < 42)
        v = v[m]; v = v[np.argsort(luma(v))]; out += [c.mean(0) for c in np.array_split(v[len(v) // 20: -len(v) // 20], n)] if len(v) > 800 else [None] * n
    return out
def colour_map():
    P, Q = small(key), small(ref); p, q = P.reshape(-1, 3)[::3], Q.reshape(-1, 3)[::3]; keep = np.abs(p - q).mean(1) < 22; X = None
    prs = [(a, b, w) for kind, bs, w in (("skin", FACE, 5.0), ("gown" if cam == "B" else "dark", BODY, 1.5)) for a, b in zip(bands(P, bs, kind), bands(Q, bs, kind)) if a is not None and b is not None]
    A2, B2, w2 = (np.array([x[i] for x in prs], np.float32) for i in range(3)); I = np.zeros((10, 3)); I[1, 0] = I[2, 1] = I[3, 2] = 1
    for _ in range(5):
        a, b = p[keep], q[keep]; cell = (a // 16).astype(int) @ np.array([256, 16, 1]); _, inv, cnt = np.unique(cell, return_inverse=True, return_counts=True); w = 1 / cnt[inv] * np.minimum(cnt[inv], 60) / 60
        F = np.concatenate([feat(a), feat(A2)]); T = np.concatenate([b, B2]) / 255; w = np.r_[w, w2 * 1.2]; G = F * w[:, None]
        X = np.linalg.solve(G.T @ F + .02 * np.eye(10), G.T @ T + .02 * I); r = np.abs(feat(p) @ X * 255 - q).mean(1); keep = r < 7
    print(key, "kept", round(keep.mean(), 2), "off before", round(float(np.abs(p - q).mean(1)[keep].mean()), 2), "after", round(float(r[keep].mean()), 2),
          "| gown/skin before", np.abs(A2 - B2).mean().round(1), "after", np.abs(feat(A2) @ X * 255 - B2).mean().round(1)); return X
X = colour_map(); N = 33; g = np.linspace(0, 255, N, dtype=np.float32); b_, g_, r_ = np.meshgrid(g, g, g, indexing="ij"); V = np.stack([r_.ravel(), g_.ravel(), b_.ravel()], 1); T = np.clip(.88 * feat(V) @ X + .12 * V / 255, 0, 1)     # a little short of the full match: keeps highlights on skin from going pink
Path("out/lut").mkdir(exist_ok=True); cube = f"out/lut/{name}.cube"; Path(cube).write_text(f"LUT_3D_SIZE {N}\n" + "\n".join("%.5f %.5f %.5f" % tuple(v) for v in T))
R = 16; blur = lambda im, r: np.asarray(im.filter(ImageFilter.GaussianBlur(r)), np.float32); still_low = blur(STILL, R); hf = np.asarray(STILL, np.float32) - still_low; mk = mask(BOX, 6); mc = mask(CHAIR, 3)
beige = lambda a: (np.abs(a[..., 0] - a[..., 2]) < 62) & (a[..., 0] > a[..., 2] + 6) & (a[..., 0] - a[..., 1] < 34) & (luma(a) > 58)
if CHAIR: plate = med(f"out/{ref}.mp4", W, H, f"scale={W}:{H}:flags=lanczos"); pim = Image.fromarray(plate.astype(np.uint8)).filter(ImageFilter.UnsharpMask(1.6, 35, 2)); plate = np.asarray(pim, np.float32); plow = blur(pim, 5); pb = beige(plow)
def finish(im):
    im = im.resize((W, H), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6, 22 if SOFT else 45, 2)); a = np.asarray(im, np.float32)
    if CHAIR:                                                             # the chair and pot never move: where nothing covers them, use the clean clip's
        l5 = blur(im, 5); m = pb & beige(l5) & (np.abs(l5 - plow).mean(2) < 17); m = np.clip(blur(Image.fromarray((m * 255).astype(np.uint8)), 4) / 255 * 2 - 1, 0, 1)[..., None] * mc; a = a * (1 - m) + plate * m
    l = blur(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)), R); k = mk * np.clip(1 - (np.abs(l - still_low).mean(2, keepdims=True) - 14) / 14, 0, 1)
    return np.clip(a * (1 - k) + (l + hf) * k, 0, 255).astype(np.uint8)
def frame(k, t, vf="null"): return Image.open(io.BytesIO(subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", f"out/{k}.mp4", "-frames:v", "1", "-vf", vf, "-f", "image2pipe", "-c:v", "png", "-"], capture_output=True).stdout)).convert("RGB")
if len(sys.argv) > 5:
    t = float(sys.argv[5]); s = Image.new("RGB", (3 * 960, 540)); old = f"{key}_hd" if Path(f"out/{key}_hd.mp4").exists() else key
    for i, im in enumerate((frame(old, t), Image.fromarray(finish(frame(key, t, f"lut3d={cube}:interp=tetrahedral"))), frame(ref, t))): s.paste(im.resize((960, 540), Image.LANCZOS), (960 * i, 0))
    s.save(f"qc/c2_{name}.png"); sys.exit()
raw = subprocess.Popen(["ffmpeg", "-v", "error", "-i", f"out/{key}.mp4", "-vf", f"lut3d={cube}:interp=tetrahedral", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE, stdin=subprocess.DEVNULL)
out = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "24", "-i", "-", "-c:v", "libx264", "-crf", "14", "-preset", "medium", "-pix_fmt", "yuv420p", f"out/{name}.mp4"], stdin=subprocess.PIPE); n = 0
from collections import deque
from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor(6) as ex:                                       # several frames at once, written in order
    q = deque(); more = True
    while more or q:
        while more and len(q) < 12:
            b = raw.stdout.read(1280 * 720 * 3); more = len(b) == 1280 * 720 * 3
            if more: q.append(ex.submit(finish, Image.frombytes("RGB", (1280, 720), b)))
        if q: out.stdin.write(q.popleft().result().tobytes()); n += 1
out.stdin.close(); out.wait(); print(name, "frames", n)
