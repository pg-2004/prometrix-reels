"""TCT "Ek daant ki kahani": picture and sound for the CAST timeline (tl.py).
The picture is the Omni stage clips back to back (camera locked, each clip ends on the next one's first frame) with the drawn
labels and pointer lines. Logo chip, subtitles, disclosure and the Prometrix P are CAST items.
  SAMPLE=1 python build.py pic|audio|still <t>   -> the opening sample (c1 + c2)"""
import json, os, subprocess, sys, wave
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from cast_paths import FFMPEG
import gfx as ph

HERE = Path(__file__).parent; OUT = HERE / "out"; CAST = OUT / "cast"; QC = HERE / "qc"
W, H, FPS = 1080, 1920, 30
TEAL, CORAL = ph.TEAL, ph.CORAL
WHITE = (255, 255, 255); MINT = (150, 225, 215)
font, place, pop, ease_in = ph.font, ph.place, ph.pop, ph.ease_in
WORDS = json.loads((OUT / "words.json").read_text(encoding="utf-8"))
SAMPLE = os.environ.get("SAMPLE") == "1"

CLIPS = ["c1", "c2"] if SAMPLE else ["c1", "c2", "c3"]
SEC_N = 150                                   # 5.0 s of each 5 s clip (24 fps -> 30 fps)
LINE_AT = {"l1": 0.6, "l2": 5.3}             # narrator line starts (reel time)
if not SAMPLE:
    LINE_AT["l3"] = 10.3
HOLD_N = 0 if SAMPLE else max(0, round((LINE_AT.get("l3", 0) + WORDS["l3"][-1][2] + 0.45) * FPS) - 3 * SEC_N)   # hold the red nerve
CLEAN_AT = len(CLIPS) * SEC_N + HOLD_N        # frame where the tooth goes back to clean
XF4 = 18                                      # cross-fade frames into the clean tooth
if not SAMPLE:
    LINE_AT["l4"] = CLEAN_AT / FPS + 0.55
CLEAN_N = 0 if SAMPLE else round((LINE_AT["l4"] + WORDS["l4"][-1][2] + 1.0) * FPS) - CLEAN_AT
END_AT = CLEAN_AT + CLEAN_N
END_N = 0 if SAMPLE else 150
TOTAL = END_AT + END_N


def word(line, i): return LINE_AT[line] + WORDS[line][i][1]


# ---- labels: a small tag + a line of text, with a pointer line drawn to a point on the tooth ----
def label_img(tag, text):
    ft, fx = font("arialbd.ttf", 34), font("georgiai.ttf", 54)
    tw = int(ft.getlength(tag)) + 48; xw = int(fx.getlength(text))
    im = Image.new("RGBA", (max(tw, xw) + 10, 150), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, tw, 56), 28, fill=TEAL + (255,)); d.text((tw / 2, 29), tag, font=ft, fill=WHITE, anchor="mm")
    d.text((4, 82), text, font=fx, fill=WHITE, anchor="lt")
    return im


LABELS = [  # (image, top-left x,y of the label, pointer start, pointer end (on the tooth), on, text_on, off)
    dict(img=label_img("OUTER LAYER", "no pain"), xy=(70, 300), a=(200, 460), b=(402, 586),
         on=word("l1", 4) - 0.1, off=5.0 - 0.35),
    dict(img=label_img("MIDDLE LAYER", "cold & sweet sting"), xy=(70, 300), a=(200, 460), b=(440, 690),
         on=word("l2", 2) - 0.1, off=(LINE_AT["l3"] + WORDS["l3"][2][1] - 0.5) if not SAMPLE else TOTAL / FPS + 1),
]
if not SAMPLE:
    LABELS.append(dict(img=label_img("NERVE", "pain"), xy=(70, 300), a=(200, 460), b=(478, 772),
                       on=word("l3", 2) - 0.1, off=CLEAN_AT / FPS - 0.3))


def overlay(t):
    c = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    for lb in LABELS:
        if not (lb["on"] <= t < lb["off"] + 0.3): continue
        out = 1 - ease_in(t, lb["off"], 0.3)
        g = ease_in(t, lb["on"], 0.35)                                   # the pointer draws itself from the label to the tooth
        (x0, y0), (x1, y1) = lb["a"], lb["b"]; xe, ye = x0 + (x1 - x0) * g, y0 + (y1 - y0) * g
        al = int(255 * out)
        d.line((x0, y0, xe, ye), fill=WHITE + (al,), width=4)
        if g >= 1:
            r = 14 * pop(t, lb["on"] + 0.35, 0.25)
            d.ellipse((x1 - r, y1 - r, x1 + r, y1 + r), outline=WHITE + (al,), width=4); d.ellipse((x1 - 5, y1 - 5, x1 + 5, y1 + 5), fill=WHITE + (al,))
        a = ease_in(t, lb["on"] + 0.15, 0.25) * out
        if a > 0:
            im = lb["img"]
            if a < 1: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
            c.alpha_composite(im, lb["xy"])
    return c


def glow(t):
    """a soft red pulse on the pulp while the nerve label is up (on 'dard')"""
    if SAMPLE or not (word("l3", 2) <= t < CLEAN_AT / FPS): return None
    k = 0.5 + 0.5 * np.sin(2 * np.pi * 1.1 * (t - word("l3", 2)))
    a = ease_in(t, word("l3", 2), 0.5) * (1 - ease_in(t, CLEAN_AT / FPS - 0.4, 0.4)) * (0.25 + 0.35 * k)
    g = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(g).ellipse((380, 640, 700, 900), fill=(255, 40, 40, int(255 * a)))
    from PIL import ImageFilter
    return g.filter(ImageFilter.GaussianBlur(45))


def clean_text(t):
    c = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    a = ease_in(t, word("l4", 1) - 0.1, 0.4)
    if a > 0:
        d.text((540, 330), "Dard ka intezaar", font=font("times.ttf", 92), fill=WHITE + (int(255 * a),), anchor="ms")
        d.text((540, 440), "mat kijiye.", font=font("timesi.ttf", 92), fill=WHITE + (int(255 * a),), anchor="ms")
    return c


def end_frame(t, bg):
    te = t - END_AT / FPS; c = bg.copy(); d = ImageDraw.Draw(c)
    a = ease_in(te, 0.3, 0.4)
    if a > 0:
        d.text((540, 960), "Ek check-up,", font=font("times.ttf", 96), fill=WHITE + (int(255 * a),), anchor="ms")
        d.text((540, 1070), "dard se pehle.", font=font("timesi.ttf", 96), fill=WHITE + (int(255 * a),), anchor="ms")
    a = ease_in(te, 0.6, 0.35)
    if a > 0:
        f = font("arialbd.ttf", 44); txt = "Book your dental check-up"; tw = d.textlength(txt, font=f); y = 1160 + 14 * (1 - a)
        d.rounded_rectangle([540 - tw / 2 - 60, y, 540 + tw / 2 + 60, y + 104], radius=52, fill=TEAL + (int(255 * a),))
        d.text((540, y + 53), txt, font=f, fill=(255, 255, 255, int(255 * a)), anchor="mm")
    a = ease_in(te, 0.9, 0.35)
    if a > 0:
        d.text((540, 1380), "Dental & Eye Care", font=font("times.ttf", 58), fill=WHITE + (int(255 * a),), anchor="ms")
        d.text((540, 1445), "New Rajinder Nagar · New Delhi", font=font("timesi.ttf", 46), fill=MINT + (int(255 * a),), anchor="ms")
    return c


def decode(key):
    vf = f"fps={FPS},scale={W}:{H}:flags=lanczos,format=rgb24"
    p = subprocess.Popen([FFMPEG, "-v", "error", "-i", str(OUT / f"{key}.mp4"), "-vf", vf, "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
    fr = []
    while True:
        b = p.stdout.read(W * H * 3)
        if len(b) < W * H * 3: break
        fr.append(np.frombuffer(b, np.uint8).reshape(H, W, 3))
    p.wait()
    while len(fr) < SEC_N: fr.append(fr[-1])
    return fr[:SEC_N]


def frame_at(fr_all, g):
    return Image.fromarray(fr_all[g // SEC_N][g % SEC_N]).convert("RGBA")


def pic():
    from PIL import ImageEnhance, ImageFilter
    name = "pic_sample.mp4" if SAMPLE else "pic_full.mp4"
    enc = subprocess.Popen([FFMPEG, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                            "-c:v", "libx264", "-preset", "medium", "-crf", "14", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(OUT / name)],
                           stdin=subprocess.PIPE)
    g = 0; last = None; clean = None
    def put(im):
        nonlocal g
        enc.stdin.write(im.convert("RGB").tobytes()); g += 1
    for k in CLIPS:
        fr = decode(k)
        if k == "c1": clean = Image.fromarray(fr[0]).convert("RGBA")
        for f in fr:
            im = Image.fromarray(f).convert("RGBA"); gl = glow(g / FPS)
            if gl: im.alpha_composite(gl)
            im.alpha_composite(overlay(g / FPS)); put(im); last = Image.fromarray(f).convert("RGBA")
    for _ in range(HOLD_N):
        im = last.copy(); gl = glow(g / FPS)
        if gl: im.alpha_composite(gl)
        im.alpha_composite(overlay(g / FPS)); put(im)
    for i in range(CLEAN_N):
        z = 1 + 0.06 * (i / max(1, CLEAN_N - 1))                                   # slow push-in on the clean tooth
        cw, ch = int(W / z), int(H / z); y0 = (H - ch) // 2 - int(40 * (z - 1) / 0.06); cl = clean.crop(((W - cw) // 2, y0, (W + cw) // 2, y0 + ch)).resize((W, H), Image.LANCZOS)
        im = Image.blend(last, cl, min(1, (i + 1) / XF4)) if i < XF4 else cl
        im = im.copy(); im.alpha_composite(clean_text(g / FPS)); put(im)
    if END_N:
        bg = ImageEnhance.Brightness(clean.filter(ImageFilter.GaussianBlur(28))).enhance(0.45)
        for i in range(END_N): put(end_frame(g / FPS, bg))
    enc.stdin.close(); enc.wait(); print("pic", g, "frames", g / FPS, "s  (clean at", CLEAN_AT / FPS, "end at", END_AT / FPS, ")")


def still(t):
    k = CLIPS[int(t * FPS) // SEC_N]; lt = (int(t * FPS) % SEC_N) / FPS
    raw = subprocess.run([FFMPEG, "-v", "error", "-ss", f"{lt:.3f}", "-i", str(OUT / f"{k}.mp4"), "-frames:v", "1", "-vf", f"scale={W}:{H}",
                          "-f", "rawvideo", "-pix_fmt", "rgba", "-"], capture_output=True, check=True).stdout
    im = Image.frombytes("RGBA", (W, H), raw); im.alpha_composite(overlay(t)); im.convert("RGB").save(QC / f"s_{t}.png")


# ---- sound: the narrator lines + a calm pad (not the clinic plucks) with a soft tick when a label lands ----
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
        x = load(OUT / "vo" / f"vanishree_{k}_1.mp3"); x = x * 10 ** ((-15 - lufs(x)) / 20); write(CAST / f"v_{k}.wav", x); print(k, round(len(x) / SR, 2))
    n = int(TOTAL / FPS * SR); t = np.arange(n) / SR; bed = np.zeros(n)
    chords = [(146.83, 220.0, 293.66, 349.23), (130.81, 196.0, 261.63, 329.63)]            # Dm(add) -> C, slow
    for i, ch in enumerate(chords * 8):
        t0 = i * 5.0; seg = (t >= t0) & (t < t0 + 6.0); u = t[seg] - t0
        env = np.minimum(1, u / 1.5) * np.minimum(1, (6.0 - u) / 1.5)
        for f in ch: bed[seg] += env * (np.sin(2 * np.pi * f * u) + 0.3 * np.sin(2 * np.pi * 2 * f * u)) * 0.02
    bed += 0.012 * np.sin(2 * np.pi * 73.4 * t) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.8 * t))     # a soft low pulse
    bed *= np.minimum(1, np.minimum(t / 0.8, (n / SR - t) / 1.0))
    bed = bed * 10 ** ((-30 - lufs(bed)) / 20)
    for lb in LABELS:
        i = int((lb["on"] + 0.35) * SR); u = np.arange(int(0.4 * SR)) / SR
        tick = (np.sin(2 * np.pi * 1320 * u) + 0.5 * np.sin(2 * np.pi * 1980 * u)) * np.exp(-u * 14) * 0.05
        k = min(n, i + len(tick)); bed[i:k] += tick[:k - i]
    if END_N:                                                                     # two soft pops on the end card
        for dt in (0.3, 0.6):
            i = int((END_AT / FPS + dt) * SR); u = np.arange(int(0.18 * SR)) / SR
            y = np.sin(2 * np.pi * (700 + 500 * np.exp(-u * 40)) * u) * np.exp(-u * 22) * 0.05; bed[i:i + len(y)] += y[:max(0, n - i)]
    write(CAST / ("bed_sample.wav" if SAMPLE else "bed.wav"), bed); print("bed", round(n / SR, 2))


if __name__ == "__main__":
    c = sys.argv[1]
    if c == "pic": pic()
    elif c == "audio": audio()
    elif c == "still":
        for t in sys.argv[2:]: still(float(t))
