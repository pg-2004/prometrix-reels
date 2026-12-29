"""TCT "Inki aankhon se dekhiye": picture and sound for the CAST timeline (tl.py).
The picture is one locked Omni shot of a living room; every vision effect (cataract, later glaucoma and retina) is done here in
code on that same footage, so it is exact and repeatable. Logo chip, subtitles, the Prometrix P and the disclosure are CAST items.
  SAMPLE=1 python build.py pic|audio|still <t>   -> the opening sample (clear room + cataract)"""
import json, os, subprocess, sys, wave
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from cast_paths import FFMPEG
import gfx as ph

HERE = Path(__file__).parent; OUT = HERE / "out"; CAST = OUT / "cast"; QC = HERE / "qc"
W, H, FPS = 1080, 1920, 30
TEAL = ph.TEAL; WHITE = (255, 255, 255)
font, ease_in = ph.font, ph.ease_in
WORDS = json.loads((OUT / "words.json").read_text(encoding="utf-8"))
SAMPLE = os.environ.get("SAMPLE") == "1"     # the opening sample was Vanishree; the full reel is Dr. Neeraj's own cloned voice
VOICE = "vanishree" if SAMPLE else "neeraj"
TAKE = {"l1": 2, "l2": 2} if SAMPLE else {"l1": 2, "l2": 1, "l3": 1, "l4": 1, "l5": 2}

CLIPS = ["r1"]                                # one locked 10 s shot; its first and last frames match, so it loops cleanly
if SAMPLE:
    LINE_AT = {"l1": 0.5, "l2": 4.4}; CAT_ON = 3.9
else:
    LINE_AT = {"l1": 0.5}
    CAT_ON = LINE_AT["l1"] + WORDS["l1"][-1][2] + 0.35
    LINE_AT["l2"] = CAT_ON + 0.6
    GLA_ON = LINE_AT["l2"] + WORDS["l2"][-1][2] + 0.7            # cataract clears, the edges start to close in
    LINE_AT["l3"] = GLA_ON + 0.6
    RET_ON = LINE_AT["l3"] + WORDS["l3"][-1][2] + 0.8            # the tunnel opens, patches and a central blur come
    LINE_AT["l4"] = RET_ON + 0.7
    CLR_ON = LINE_AT["l4"] + WORDS["l4"][-1][2] + 0.8            # clear again
    LINE_AT["l5"] = CLR_ON + 0.7
CAT_RAMP = 1.4
if SAMPLE:
    TOTAL = 300; END_AT = TOTAL; END_N = 0
else:
    END_AT = round((LINE_AT["l5"] + WORDS["l5"][-1][2] + 0.9) * FPS); END_N = 150; TOTAL = END_AT + END_N


def word(line, i): return LINE_AT[line] + WORDS[line][i][1]


def smooth(x): x = min(1.0, max(0.0, x)); return x * x * (3 - 2 * x)


# ---- the cataract look: soft blur, faded and yellowed colours, a milky haze, and glare blooming round every light ----
def cataract(fr, k, glare_boost=0.0):
    if k <= 0: return fr
    im = Image.fromarray(fr)
    b = np.asarray(im.filter(ImageFilter.GaussianBlur(1.5 + 8 * k)), np.float32)
    lum = (0.299 * b[..., 0] + 0.587 * b[..., 1] + 0.114 * b[..., 2])[..., None]
    x = b * (1 - 0.55 * k) + lum * 0.55 * k                                 # colours fade
    x = x * np.array([1.0, 1 - 0.07 * k, 1 - 0.30 * k], np.float32)         # yellow-brown cast of the clouded lens
    x = x * (1 - 0.24 * k) + np.array([212, 196, 150], np.float32) * 0.24 * k  # milky haze, less contrast
    small = np.asarray(im.resize((W // 4, H // 4), Image.BILINEAR), np.float32)
    sl = 0.299 * small[..., 0] + 0.587 * small[..., 1] + 0.114 * small[..., 2]
    hot = np.clip((sl - 170) / 70, 0, 1)                                    # the lamp, the TV, the window
    bloom = np.asarray(Image.fromarray((hot * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(22)).resize((W, H), Image.BILINEAR), np.float32) / 255
    g = (1.0 + glare_boost) * k
    x = x + bloom[..., None] * np.array([255, 232, 180], np.float32) * g
    return np.clip(x, 0, 255).astype(np.uint8)


def cat_k(t):
    k = smooth((t - CAT_ON) / CAT_RAMP)
    return k if SAMPLE else k * (1 - smooth((t - GLA_ON) / 0.7))


# ---- glaucoma: the side vision slowly goes dark and soft, leaving a shrinking clear centre (no pain, no warning) ----
_yy, _xx = np.mgrid[0:H, 0:W].astype(np.float32)
_D = np.sqrt(((_xx - W * 0.5) / (H * 0.5)) ** 2 + ((_yy - H * 0.47) / (H * 0.5)) ** 2)   # distance from the centre of gaze


def gla_k(t):
    if SAMPLE: return 0.0
    return smooth((t - GLA_ON) / (LINE_AT["l3"] + WORDS["l3"][-1][2] - GLA_ON)) * (1 - smooth((t - RET_ON) / 0.7))


def glaucoma(fr, k):
    if k <= 0: return fr
    r = 1.25 - 0.85 * k                                          # radius of the clear centre shrinks from beyond the corners to ~0.4
    m = np.clip((_D - r) / 0.32, 0, 1); m = (m * m * (3 - 2 * m))[..., None]
    im = Image.fromarray(fr); soft = np.asarray(im.filter(ImageFilter.GaussianBlur(10)), np.float32)
    x = fr.astype(np.float32) * (1 - m) + soft * m
    x = x * (1 - 0.93 * m)
    return np.clip(x, 0, 255).astype(np.uint8)


# ---- diabetic retina damage: dark, uneven patches floating in the view and a blur in the middle ----
def _blots():
    rng = np.random.default_rng(11); m = Image.new("L", (W // 4, H // 4), 0); d = ImageDraw.Draw(m)
    spots = [(0.46, 0.40, 0.10), (0.62, 0.50, 0.07), (0.34, 0.55, 0.08), (0.56, 0.31, 0.06), (0.27, 0.36, 0.055),
             (0.70, 0.66, 0.065), (0.45, 0.66, 0.06), (0.78, 0.40, 0.05), (0.20, 0.62, 0.05), (0.54, 0.80, 0.055),
             (0.30, 0.78, 0.045), (0.82, 0.28, 0.04), (0.15, 0.45, 0.04), (0.66, 0.20, 0.045)]
    for cx, cy, r in spots:
        for _ in range(5):                                       # each patch is a few overlapping blobs, so it is irregular
            ox, oy = rng.normal(0, r * 0.45, 2); R = r * rng.uniform(0.6, 1.0) * W / 4 * 1.5
            x0, y0 = (cx + ox) * W / 4, (cy + oy * 0.56) * H / 4
            d.ellipse((x0 - R, y0 - R * 0.85, x0 + R, y0 + R * 0.85), fill=int(255 * rng.uniform(0.85, 1.0)))
    m = m.filter(ImageFilter.GaussianBlur(4)).resize((W, H), Image.BILINEAR)
    return np.asarray(m, np.float32)[..., None] / 255
BLOTS = None if SAMPLE else _blots()
_C = np.clip(1 - _D / 0.7, 0, 1)[..., None] ** 0.7                      # where the central blur is strongest


def ret_k(t):
    if SAMPLE: return 0.0
    return smooth((t - RET_ON) / 1.2) * (1 - smooth((t - CLR_ON) / 0.7))


def retina(fr, k):
    if k <= 0: return fr
    im = Image.fromarray(fr); soft = np.asarray(im.filter(ImageFilter.GaussianBlur(13)), np.float32)
    x = fr.astype(np.float32); c = _C * k
    x = x * (1 - c) + soft * c
    lum = (0.299 * x[..., 0] + 0.587 * x[..., 1] + 0.114 * x[..., 2])[..., None]; x = x * (1 - 0.3 * k) + lum * 0.3 * k
    x = x * (1 - 0.92 * BLOTS * k) + np.array([38, 18, 12], np.float32) * 0.92 * BLOTS * k
    return np.clip(x, 0, 255).astype(np.uint8)


def glare_boost(t):
    """a little more glare while she says 'roshni chubhti hai'"""
    a, b = word("l2", 7) - 0.1, LINE_AT["l2"] + WORDS["l2"][9][2] + 0.4
    return 0.45 * smooth((t - a) / 0.4) * (1 - smooth((t - b) / 0.6))


# ---- the label: a small teal tag in the top-right corner, with a small "Illustration" note under it ----
def tag_img(tag, note=None):
    ft, fn = font("arialbd.ttf", 34), font("georgiai.ttf", 30)
    tw = int(ft.getlength(tag)) + 52
    im = Image.new("RGBA", (tw + 8, 120), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, tw, 58), 29, fill=TEAL + (255,)); d.text((tw / 2, 30), tag, font=ft, fill=WHITE, anchor="mm")
    if note:
        d.text((tw - 6, 74), note, font=fn, fill=(26, 26, 24, 240), anchor="ra", stroke_width=3, stroke_fill=(255, 255, 255, 200))
    return im


LABELS = [
    dict(img=tag_img("SAAF NAZAR"), on=word("l1", 2) - 0.1, off=CAT_ON),
    dict(img=tag_img("CATARACT · MOTIYABIND", "Illustration"), on=word("l2", 0) - 0.1, off=TOTAL / FPS + 1 if SAMPLE else GLA_ON),
]
if not SAMPLE:
    LABELS += [
        dict(img=tag_img("GLAUCOMA · KAALA MOTIA", "Illustration"), on=word("l3", 0) - 0.1, off=RET_ON),
        dict(img=tag_img("DIABETES · RETINA", "Illustration"), on=word("l4", 3) - 0.1, off=CLR_ON),
        dict(img=tag_img("SAAF NAZAR"), on=CLR_ON + 0.5, off=END_AT / FPS),
    ]
TAG_RIGHT, TAG_Y = 1040, 118


def labels(t):
    c = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    for lb in LABELS:
        if not (lb["on"] <= t < lb["off"] + 0.25): continue
        a = ease_in(t, lb["on"], 0.3) * (1 - ease_in(t, lb["off"], 0.25))
        if a <= 0: continue
        im = lb["img"]; dy = int(12 * (1 - ease_in(t, lb["on"], 0.3)))
        if a < 1: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
        c.alpha_composite(im, (TAG_RIGHT - im.width + 8, TAG_Y + dy))
    return c


# a soft dark fade at the bottom so the white subtitles read on the light sofa (not a box)
_g = np.clip((np.arange(H) - H * 0.74) / (H * 0.26), 0, 1) ** 1.3 * 0.55
SHADE = Image.fromarray(np.dstack([np.zeros((H, W, 3), np.uint8), np.repeat((_g * 255).astype(np.uint8)[:, None], W, 1)]))


def decode(key):
    vf = f"fps={FPS},scale={W}:{H}:flags=lanczos,format=rgb24"
    p = subprocess.Popen([FFMPEG, "-v", "error", "-i", str(OUT / f"{key}.mp4"), "-vf", vf, "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
    fr = []
    while True:
        b = p.stdout.read(W * H * 3)
        if len(b) < W * H * 3: break
        fr.append(np.frombuffer(b, np.uint8).reshape(H, W, 3))
    p.wait(); return fr


def render(fr, t):
    x = cataract(fr, cat_k(t), glare_boost(t))
    if not SAMPLE: x = retina(glaucoma(x, gla_k(t)), ret_k(t))
    im = Image.fromarray(x).convert("RGBA")
    im.alpha_composite(SHADE); im.alpha_composite(labels(t)); return im


def pic():
    name = "pic_sample.mp4" if SAMPLE else "pic_full.mp4"
    enc = subprocess.Popen([FFMPEG, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                            "-c:v", "libx264", "-preset", "medium", "-crf", "14", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(OUT / name)],
                           stdin=subprocess.PIPE)
    fr = [f for k in CLIPS for f in decode(k)]
    for g in range(END_AT): enc.stdin.write(render(fr[g % len(fr)], g / FPS).convert("RGB").tobytes())
    if END_N:
        from PIL import ImageEnhance
        bg = ImageEnhance.Brightness(Image.fromarray(fr[END_AT % len(fr)]).filter(ImageFilter.GaussianBlur(28))).enhance(0.42).convert("RGBA")
        for g in range(END_AT, TOTAL): enc.stdin.write(end_frame(g / FPS, bg).convert("RGB").tobytes())
    enc.stdin.close(); enc.wait(); print("pic", TOTAL, "frames", TOTAL / FPS, "s")


MINT = (150, 225, 215)


def end_frame(t, bg):
    te = t - END_AT / FPS; c = bg.copy(); d = ImageDraw.Draw(c)
    a = ease_in(te, 0.3, 0.4)
    if a > 0:
        d.text((540, 960), "Aankhon ki jaanch,", font=font("times.ttf", 96), fill=WHITE + (int(255 * a),), anchor="ms")
        d.text((540, 1070), "samay par.", font=font("timesi.ttf", 96), fill=WHITE + (int(255 * a),), anchor="ms")
    a = ease_in(te, 0.6, 0.35)
    if a > 0:
        f = font("arialbd.ttf", 44); txt = "Book your eye check-up"; tw = d.textlength(txt, font=f); y = 1160 + 14 * (1 - a)
        d.rounded_rectangle([540 - tw / 2 - 60, y, 540 + tw / 2 + 60, y + 104], radius=52, fill=TEAL + (int(255 * a),))
        d.text((540, y + 53), txt, font=f, fill=(255, 255, 255, int(255 * a)), anchor="mm")
    a = ease_in(te, 0.9, 0.35)
    if a > 0:
        d.text((540, 1380), "Dental & Eye Care", font=font("times.ttf", 58), fill=WHITE + (int(255 * a),), anchor="ms")
        d.text((540, 1445), "New Rajinder Nagar · New Delhi", font=font("timesi.ttf", 46), fill=MINT + (int(255 * a),), anchor="ms")
    return c


def still(t):
    if not SAMPLE and t * FPS >= END_AT:
        fr = decode("r1"); from PIL import ImageEnhance
        bg = ImageEnhance.Brightness(Image.fromarray(fr[END_AT % len(fr)]).filter(ImageFilter.GaussianBlur(28))).enhance(0.42).convert("RGBA")
        end_frame(t, bg).convert("RGB").save(QC / f"s_{t}.png"); return
    t_clip = (t * FPS % 300) / FPS
    raw = subprocess.run([FFMPEG, "-v", "error", "-ss", f"{t_clip:.3f}", "-i", str(OUT / "r1.mp4"), "-frames:v", "1", "-vf", f"scale={W}:{H}",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    render(np.frombuffer(raw, np.uint8).reshape(H, W, 3), t).convert("RGB").save(QC / f"s_{t}.png")


# ---- sound: the narrator lines, a calm pad, a soft tick when a label lands, and a low swell as the room clouds over ----
SR = 48000


def load(f):
    raw = subprocess.run([FFMPEG, "-v", "error", "-i", str(f), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()


def lufs(x):
    p = subprocess.run([FFMPEG, "-hide_banner", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", "ebur128", "-f", "null", "-"],
                       input=x.astype(np.float32).tobytes(), capture_output=True)
    return float([l for l in p.stderr.decode(errors="ignore").splitlines() if l.strip().startswith("I:")][-1].split()[1])


def write(path, x):
    st = np.clip(np.stack([x, x], 1), -1, 1)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st * 32767).astype(np.int16).tobytes())


def audio():
    CAST.mkdir(parents=True, exist_ok=True)
    for k in LINE_AT:
        x = load(OUT / "vo" / f"{VOICE}_{k}_{TAKE.get(k, 1)}.mp3"); x = x * 10 ** ((-15 - lufs(x)) / 20); write(CAST / f"v_{k}.wav", x); print(k, round(len(x) / SR, 2))
    n = int(TOTAL / FPS * SR); t = np.arange(n) / SR; bed = np.zeros(n)
    chords = [(146.83, 220.0, 293.66, 349.23), (130.81, 196.0, 261.63, 329.63)]            # Dm(add) -> C, slow
    for i, ch in enumerate(chords * 8):
        t0 = i * 5.0; seg = (t >= t0) & (t < t0 + 6.0); u = t[seg] - t0
        env = np.minimum(1, u / 1.5) * np.minimum(1, (6.0 - u) / 1.5)
        for f in ch: bed[seg] += env * (np.sin(2 * np.pi * f * u) + 0.3 * np.sin(2 * np.pi * 2 * f * u)) * 0.02
    bed += 0.012 * np.sin(2 * np.pi * 73.4 * t) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.8 * t))
    bed *= np.minimum(1, np.minimum(t / 0.8, (n / SR - t) / 1.0))
    bed = bed * 10 ** ((-30 - lufs(bed)) / 20)
    rng = np.random.default_rng(7)                                                 # a soft, muffled swell as the lens clouds
    sw = np.convolve(rng.standard_normal(n), np.ones(400) / 400, "same")
    for on in [CAT_ON] + ([] if SAMPLE else [GLA_ON, RET_ON]):
        e = np.clip((t - on) / CAT_RAMP, 0, 1) * np.exp(-np.clip(t - on - CAT_RAMP, 0, None) * 1.5) * (t >= on)
        bed += sw * e * 0.18
    if END_N:
        for dt in (0.3, 0.6):
            i = int((END_AT / FPS + dt) * SR); u = np.arange(int(0.18 * SR)) / SR
            y = np.sin(2 * np.pi * (700 + 500 * np.exp(-u * 40)) * u) * np.exp(-u * 22) * 0.05; bed[i:i + len(y)] += y[:max(0, n - i)]
    for lb in LABELS:
        i = int((lb["on"] + 0.3) * SR); u = np.arange(int(0.4 * SR)) / SR
        tick = (np.sin(2 * np.pi * 1320 * u) + 0.5 * np.sin(2 * np.pi * 1980 * u)) * np.exp(-u * 14) * 0.05
        k = min(n, i + len(tick)); bed[i:k] += tick[:k - i]
    write(CAST / ("bed_sample.wav" if SAMPLE else "bed.wav"), bed); print("bed", round(n / SR, 2))


# ---- faster full render: the source frames cached once on disk (memmap), then parts rendered in parallel and joined ----
CACHE = OUT / "r1_frames.u8"


def cache():
    fr = decode("r1"); m = np.lib.format.open_memmap(str(CACHE) + ".npy", mode="w+", dtype=np.uint8, shape=(len(fr), H, W, 3))
    for i, f in enumerate(fr): m[i] = f
    m.flush(); print("cached", len(fr))


def pic_part(a, b):
    fr = np.load(str(CACHE) + ".npy", mmap_mode="r"); n = len(fr); (OUT / "parts").mkdir(exist_ok=True)
    enc = subprocess.Popen([FFMPEG, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                            "-c:v", "libx264", "-preset", "medium", "-crf", "14", "-pix_fmt", "yuv420p", str(OUT / "parts" / f"p_{a:05d}.mp4")],
                           stdin=subprocess.PIPE)
    bg = None
    for g in range(a, b):
        if g < END_AT: im = render(np.array(fr[g % n]), g / FPS)
        else:
            if bg is None:
                from PIL import ImageEnhance
                bg = ImageEnhance.Brightness(Image.fromarray(np.array(fr[END_AT % n])).filter(ImageFilter.GaussianBlur(28))).enhance(0.42).convert("RGBA")
            im = end_frame(g / FPS, bg)
        enc.stdin.write(im.convert("RGB").tobytes())
    enc.stdin.close(); enc.wait(); print("part", a, b, flush=True)


def pic_par(k):
    edges = [round(TOTAL * i / k) for i in range(k + 1)]
    ps = [subprocess.Popen([sys.executable, __file__, "pic_part", str(edges[i]), str(edges[i + 1])]) for i in range(k)]
    assert all(p.wait() == 0 for p in ps)
    lst = OUT / "parts" / "list.txt"; lst.write_text("".join(f"file 'p_{edges[i]:05d}.mp4'\n" for i in range(k)))
    subprocess.run([FFMPEG, "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", "-movflags", "+faststart",
                    str(OUT / "pic_full.mp4")], check=True); print("pic_full", TOTAL)


if __name__ == "__main__":
    c = sys.argv[1]
    if c == "cache": cache()
    elif c == "pic_part": pic_part(int(sys.argv[2]), int(sys.argv[3]))
    elif c == "pic_par": pic_par(int(sys.argv[2]))
    elif c == "pic": pic()
    elif c == "audio": audio()
    elif c == "still":
        for t in sys.argv[2:]: still(float(t))
