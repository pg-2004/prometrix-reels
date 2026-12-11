"""Renders the picture of the reel up to the end card, 30 fps, 1080x1920:
  0 - C1_END      hook clip c1 (Omni)
  C1_END - C2_AT  the clean plate (softened to match the 720p clips) while the poster's words appear on the wall
  C2_AT - END     clip c2 (Omni, if made), the poster's words staying on the wall
The words are the poster's own pixels: per word, a cross-fade from the clean plate to the with-text plate (they differ only
in the text). A slow push-in runs from C1_END to the end so the wall, its words and the clip move together.
  python mid.py words           -> prints the word boxes found
  python mid.py render <end> <name>"""
import json, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image
HERE = Path(__file__).parent; OUT = HERE / "out"
FF = "d:/My Agent/CAST/backend/venv/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v7.1.exe"
FPS = 30
C1_END = 5.0
C2_AT = 11.4
ZOOM = (1.0, 1.07)              # push-in from C1_END to the reel's picture end
ZOOM_END = 19.0
CENTER = (540, 860)
# when each word of the poster appears (reel seconds): (line, word index) -> t
REVEAL = {(0, 0): 6.10, (0, 1): 6.42,                       # Three streams.      ("teen raaste")
          (1, 0): 9.78, (1, 1): 10.10,                      # Nothing to          ("kisi ke paas nahi")
          (2, 0): 10.32, (2, 1): 10.56,                     # choose by.
          (3, 0): 12.25, (4, 0): 13.90}                     # the subline, set per line by the full reel (see SUB)
SUB_AT = [11.75, 16.85]         # subline line 1 ("Career assessment, then a") with n3, line 2 with n4; overridden by full()
RISE = 0.32                     # seconds a word takes to appear

clean = np.asarray(Image.open(HERE / "plate_clean_9x16.png").convert("RGB")).astype(np.float32)
text = np.asarray(Image.open(HERE / "plate_text_9x16.png").convert("RGB")).astype(np.float32)
soft = np.asarray(Image.fromarray(clean.astype(np.uint8)).resize((720, 1280), Image.LANCZOS).resize((1080, 1920), Image.LANCZOS)).astype(np.float32)


LINES = [(285, 402), (415, 578), (578, 728), (740, 798), (799, 860)]   # centroid rows of the 5 text lines


def words():
    """[(line, [word masks])]: each word = (y0, y1, x0, x1, soft ink mask) found by connected components"""
    from scipy import ndimage
    diff = np.abs(text - clean).max(2); ink = diff > 40; ink[:, :40] = False
    lab, n = ndimage.label(ndimage.binary_dilation(ink, iterations=2))
    objs = ndimage.find_objects(lab); out = []
    for (r0, r1) in LINES:
        comps = []
        for i, sl in enumerate(objs):
            cy = (sl[0].start + sl[0].stop) / 2
            if r0 <= cy < r1: comps.append((sl[1].start, sl[1].stop, i + 1, sl))
        comps.sort(); groups = []
        gap = 22 if r1 - r0 > 80 else 14
        for c in comps:
            if groups and c[0] - groups[-1][-1][1] <= gap: groups[-1].append(c)
            else: groups.append([c])
        ws = []
        for g in groups:
            m = np.isin(lab, [c[2] for c in g])
            m = ndimage.binary_dilation(m, iterations=4)
            ys, xs = np.where(m); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
            soft = np.clip(diff[y0:y1, x0:x1] / 60, 0, 1) * m[y0:y1, x0:x1]
            ws.append((int(y0), int(y1), int(x0), int(x1), soft[..., None]))
        out.append(ws)
    return out


def ease(x): x = min(1, max(0, x)); return 1 - (1 - x) ** 3


def frame_text(base, t, W, reveal):
    img = base.copy()
    for li, ws in enumerate(W):
        for wi, (y0, y1, x0, x1, m) in enumerate(ws):
            at = reveal.get((li, wi), reveal.get((li, 0)) if li >= 3 else None)
            if at is None or t < at: continue
            k = ease((t - at) / RISE); dy = int(round((1 - k) * 14))
            ya, yb = y0 + dy, y1 + dy
            if yb > 1920: continue
            img[ya:yb, x0:x1] = img[ya:yb, x0:x1] * (1 - m * k) + text[y0:y1, x0:x1] * (m * k)
    return img


def zoom(img, t):
    if t <= C1_END: return img
    z = ZOOM[0] + (ZOOM[1] - ZOOM[0]) * min(1, (t - C1_END) / (ZOOM_END - C1_END))
    w, h = 1080 / z, 1920 / z; cx, cy = CENTER
    box = (cx - w * cx / 1080, cy - h * cy / 1920, cx - w * cx / 1080 + w, cy - h * cy / 1920 + h)
    return np.asarray(Image.fromarray(img.astype(np.uint8)).resize((1080, 1920), Image.BICUBIC, box=box))


def clip_frames(name, n):
    """decode out/<name>.mp4 to n frames at 30 fps, 1080x1920"""
    raw = subprocess.run([FF, "-v", "error", "-i", str(OUT / f"{name}.mp4"), "-vf", "fps=30,scale=1080:1920:flags=lanczos",
                          "-frames:v", str(n), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    a = np.frombuffer(raw, np.uint8).reshape(-1, 1920, 1080, 3)
    if len(a) < n: a = np.concatenate([a, np.repeat(a[-1:], n - len(a), 0)])
    return a


def render(end, name, reveal=None):
    reveal = reveal or REVEAL; W = words(); N = round(end * FPS)
    c1 = clip_frames("c1", round(C1_END * FPS))
    c2 = clip_frames("c2", N - round(C2_AT * FPS)) if end > C2_AT and (OUT / "c2.mp4").exists() else None
    ff = subprocess.Popen([FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-framerate", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "slow", "-crf", "14", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
                           str(OUT / f"{name}.mp4")], stdin=subprocess.PIPE)
    for i in range(N):
        t = i / FPS
        if t < C1_END: img = c1[i].astype(np.float32)
        elif c2 is not None and t >= C2_AT: img = frame_text(c2[i - round(C2_AT * FPS)].astype(np.float32), t, W, reveal)
        else:
            img = frame_text(soft, t, W, reveal)
            k = (t - C1_END) / 0.17                      # 5-frame cross-fade out of the hook clip
            if 0 <= k < 1: img = c1[-1].astype(np.float32) * (1 - k) + img * k
        ff.stdin.write(np.clip(zoom(img, t), 0, 255).astype(np.uint8).tobytes())
    ff.stdin.close(); ff.wait(); print("wrote", name, N, "frames")


if __name__ == "__main__":
    if sys.argv[1] == "words":
        for i, ws in enumerate(words()): print(i, [(w[0], w[1], w[2], w[3]) for w in ws])
    else: render(float(sys.argv[2]), sys.argv[3])
