"""Shots built exactly, frame by frame (no AI), for the Dr Pradhan "The First Visit" reel (copied from Who Holds The Controls).
  python make_local.py turn     -> out/turn.mp4     his real seated photo (doc_seated.png, a crop of site IMG_2785), slow push-in to his face, navy shade at the bottom for subtitles
  python make_local.py dots     -> out/dots.mp4     the long cut drawn then gone, then five small openings beside a thumb
  python make_local.py endcard  -> out/endcard.mp4  his real console photo (doc_console.png), slow push-in, navy shading for the text
  python make_local.py black    -> black.png
Timings in DOTS_* are seconds from the shot's start; the voice line starts at DOTS_VO."""
import subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = Path(__file__).parent; OUT = HERE / "out"; OUT.mkdir(exist_ok=True)
FF = "C:/Users/ryash/OneDrive/Documents/GitHub/CAST/backend/venv/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v9.0.2.exe"
FPS, W, H = 30, 1080, 1920
NAVY = (18, 44, 64)
SITE = HERE.parents[2] / "Week - 6-13 dec" / "Reel - Who Holds The Controls" / "Working files" / "source" / "site"

# ---- dots ---------------------------------------------------------------------------------------------
DOTS_LEN = 5.4
DOTS_VO = 0.35                                   # 'बड़ा चीरा नहीं… बस कुछ छोटे-छोटे रास्ते।' starts here
LINE_DRAW = (DOTS_VO + 0.15, DOTS_VO + 0.85)     # the long cut draws on 'बड़ा चीरा'
LINE_FADE = (DOTS_VO + 1.0, DOTS_VO + 1.6)       # and fades on 'नहीं…'
DOT_TIMES = [DOTS_VO + 2.3 + 0.26 * k for k in range(5)]   # the openings press in on 'छोटे-छोटे रास्ते'
# plate coords (thumb_plate.png, 1024x1536): the thumb tip is near (425, 1040), the thumb about 65 px (~20 mm) wide
DOTS = [(110, 700, 15), (225, 662, 15), (340, 645, 19), (455, 662, 15), (570, 700, 15)]   # x, y, radius: ~8-12 mm
CUT = ((340, 380), (340, 960))                   # a long midline cut, about 17 cm at the thumb's scale
X0 = 40                                          # 9:16 crop of the 1024-wide plate: x 40..904


def ink_dot(r, seed):
    """A pressed ink dot: a soft, slightly irregular navy disc (drawn 4x and scaled down)."""
    rng = np.random.default_rng(seed); S = 4; size = int(r * 2 * S + 16)
    im = Image.new("L", (size, size), 0); d = ImageDraw.Draw(im); c = size / 2
    pts = []
    for k in range(48):
        a = 2 * np.pi * k / 48; rr = r * S * (1 + rng.normal(0, 0.035))
        pts.append((c + rr * np.cos(a), c + rr * np.sin(a)))
    d.polygon(pts, fill=235)
    im = im.filter(ImageFilter.GaussianBlur(S * 0.7)).resize((size // S, size // S), Image.LANCZOS)
    return im


def plate_frame(t, plate, masks):
    base = plate.copy()
    over = Image.new("RGBA", base.size, (0, 0, 0, 0)); d = ImageDraw.Draw(over)
    # the long cut
    a0, a1 = LINE_DRAW; f0, f1 = LINE_FADE
    grow = np.clip((t - a0) / (a1 - a0), 0, 1); alpha = 1 - np.clip((t - f0) / (f1 - f0), 0, 1)
    if grow > 0 and alpha > 0:
        (x0, y0), (x1, y1) = CUT; ye = y0 + (y1 - y0) * (1 - (1 - grow) ** 2)
        d.line((x0, y0, x1, ye), fill=(110, 108, 104, int(200 * alpha)), width=7)
    base = Image.alpha_composite(base.convert("RGBA"), over)
    # the openings
    for k, ((x, y, r), td) in enumerate(zip(DOTS, DOT_TIMES)):
        u = (t - td) * FPS
        if u < 0: continue
        sc = 1.0 + 0.3 * max(0.0, 1 - u / 4)                         # a quick press: 1.3x -> 1x over 4 frames
        op = min(1.0, (u + 1) / 2)
        m = masks[k]; m2 = m.resize((max(1, int(m.width * sc)), max(1, int(m.height * sc))), Image.LANCZOS)
        layer = Image.new("RGBA", m2.size, NAVY + (0,)); layer.putalpha(m2.point(lambda v: int(v * op)))
        base.alpha_composite(layer, (int(x - m2.width / 2), int(y - m2.height / 2)))
    return base.convert("RGB")


def render_dots():
    plate = Image.open(HERE / "thumb_plate.png").convert("RGBA")
    masks = [ink_dot(r, 11 + k) for k, (_, _, r) in enumerate(DOTS)]
    n = int(DOTS_LEN * FPS)
    p = subprocess.Popen([FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-crf", "14", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(OUT / "dots.mp4")],
                         stdin=subprocess.PIPE)
    for i in range(n):
        t = i / FPS; fr = plate_frame(t, plate, masks)
        z = 1.0 + 0.035 * (t / DOTS_LEN)                              # a very slow push towards the dots
        cw, ch = 864 / z, 1536 / z; cx = X0 + 432
        top = min(max(700 - ch * 0.455, 0), 1536 - ch)                 # the dots stay at the same height as the zoom tightens
        box = (cx - cw / 2, top, cx + cw / 2, top + ch)
        p.stdin.write(fr.resize((W, H), Image.LANCZOS, box=box).tobytes())
    p.stdin.close(); p.wait(); print("wrote", OUT / "dots.mp4", n, "frames")


# ---- end card -----------------------------------------------------------------------------------------
END_LEN = 9.5


def render_endcard():
    src = Image.open(HERE / "doc_console.png").convert("RGB")      # 1080x1920 9:16 crop of site blob-4da1283 (him at the console)
    sw, sh = src.size
    shade = np.zeros((H, W, 4), np.uint8); shade[..., :3] = NAVY
    y = np.linspace(0, 1, H)
    a = np.maximum(np.clip((0.30 - y) / 0.30, 0, 1) ** 1.3 * 0.92, np.clip((y - 0.62) / 0.30, 0, 1) ** 1.2 * 0.95)
    shade[..., 3] = (a[:, None] * 255).astype(np.uint8)
    shade = Image.fromarray(shade)
    n = int(END_LEN * FPS)
    p = subprocess.Popen([FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-crf", "14", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(OUT / "endcard.mp4")],
                         stdin=subprocess.PIPE)
    fx, fy = 0.36 * sw, 0.40 * sh                                                       # zoom towards his face
    for i in range(n):
        t = i / FPS; z = 1.0 + 0.06 * (t / END_LEN)
        cw, ch = sw / z, sh / z; x0 = min(max(fx - cw * 0.30, 0), sw - cw); y0 = min(max(fy - ch * 0.42, 0), sh - ch)
        fr = src.resize((W, H), Image.LANCZOS, box=(x0, y0, x0 + cw, y0 + ch)).convert("RGBA")
        p.stdin.write(Image.alpha_composite(fr, shade).convert("RGB").tobytes())
    p.stdin.close(); p.wait(); print("wrote", OUT / "endcard.mp4", n, "frames")


# ---- turn: he answers (real photo, no AI on his face) ------------------------------------------------
TURN_LEN = 6.4


def render_turn():
    src = Image.open(HERE / "doc_seated.png").convert("RGB")                          # 1080x1920 crop of site IMG_2785 (him, not the machine)
    sw, sh = src.size
    shade = np.zeros((H, W, 4), np.uint8); shade[..., :3] = NAVY
    y = np.linspace(0, 1, H)
    a = np.clip((y - 0.70) / 0.26, 0, 1) ** 1.3 * 0.85                                  # bottom band only, for the subtitles
    shade[..., 3] = (a[:, None] * 255).astype(np.uint8); shade = Image.fromarray(shade)
    n = int(TURN_LEN * FPS)
    p = subprocess.Popen([FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-crf", "14", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(OUT / "turn.mp4")],
                         stdin=subprocess.PIPE)
    fx, fy = 0.46 * sw, 0.27 * sh                                                       # his face
    for i in range(n):
        t = i / FPS; z = 1.0 + 0.08 * (t / TURN_LEN)
        cw, ch = sw / z, sh / z; x0 = min(max(fx - cw * 0.48, 0), sw - cw); y0 = min(max(fy - ch * 0.30, 0), sh - ch)
        fr = src.resize((W, H), Image.LANCZOS, box=(x0, y0, x0 + cw, y0 + ch)).convert("RGBA")
        p.stdin.write(Image.alpha_composite(fr, shade).convert("RGB").tobytes())
    p.stdin.close(); p.wait(); print("wrote", OUT / "turn.mp4", n, "frames")


if __name__ == "__main__":
    c = sys.argv[1]
    if c == "dots": render_dots()
    elif c == "endcard": render_endcard()
    elif c == "turn": render_turn()
    elif c == "black": Image.new("RGB", (W, H), (0, 0, 0)).save(HERE / "black.png"); print("black.png")
