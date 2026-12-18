"""The full TCT "Patients ke sawaal, Dr. Tara ke jawaab" reel: picture and sound, ready for the CAST timeline (tl_full.py).
The picture carries only what CAST can't draw: the hook icons and Tara's badge (from sample.py), the question cards and
stamps on the clinic wall, the welcome address and the end card. Logo, subtitles, label and disclosure are CAST items.
  python build.py layout          -> prints the sections
  python build.py pic             -> out/pic_full.mp4 (1080x1920, 30 fps, no sound)
  python build.py still <t> ...   -> qc/full_<t>.png
  python build.py audio           -> out/cast/v_<key>.wav per section + bed.wav (music + pops)"""
import json, math, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from cast_paths import FFMPEG
import pic_hook as ph
import sample as S

HERE = Path(__file__).parent; OUT = HERE / "out"; CAST = OUT / "cast"
W, H, FPS = 1080, 1920, 30
INK, TEAL, RED = ph.INK, ph.TEAL, ph.RED
PAPER = (244, 241, 234)
font = ph.font
WORDS = json.loads((OUT / "words.json").read_text(encoding="utf-8"))

CLINIC = ["q1a", "q1b", "q2a", "q2b", "q3a", "q3b", "close"]
PIC = {"q1a": 240, "q1b": 168, "q2a": 240, "q2b": 168, "q3a": 240, "q3b": 168, "close": 144}   # clip length, 24 fps frames
XF = 3            # 30 fps frames of crossfade between two clinic clips
END_LEN = 5.0
SMILEY = "bholu"
ASKER = {"q1a": ("smiley", 4.4), "q2a": ("teddy", 3.6), "q3a": ("smiley", 4.1)}   # mascot voice up to the cut (s), then Tara


def trims(key):
    w = WORDS[key]
    head = max(0, int((w[0][1] - 0.3) * 6) * 4)
    tail = min(PIC[key], math.ceil((w[-1][2] + 0.5) * 6) * 4)
    return head, tail


def layout():
    secs = [dict(key="hook", src=OUT / "hook.mp4", head=0, tail=192, at=0)]; f = 240
    for i, k in enumerate(CLINIC):
        h, t = trims(k)
        if i: f -= XF
        secs.append(dict(key=k, src=OUT / f"{k}.mp4", head=h, tail=t, at=f)); f += (t - h) * 5 // 4
    secs.append(dict(key="welcome", src=OUT / "welcome_prev.mp4", head=0, tail=168, at=f)); f += 210
    secs.append(dict(key="end", src=None, head=0, tail=0, at=f)); f += int(END_LEN * FPS)
    for s in secs:
        s["n"] = (s["tail"] - s["head"]) * 5 // 4 if s["src"] else int(END_LEN * FPS)
        s["t0"] = s["at"] / FPS; s["off"] = s["head"] / 24
    return secs, f


SECS, TOTAL = layout()
BY = {s["key"]: s for s in SECS}


def at(key, local): s = BY[key]; return s["t0"] + local - s["off"]
def word(key, i): return at(key, WORDS[key][i][1])
def word_end(key, i): return at(key, WORDS[key][i][2])
def sec_end(key): s = BY[key]; return s["t0"] + s["n"] / FPS


# ---- drawn things ----
def stamp(lines, col, w_max=360, rot=-6):
    f = font("georgiab.ttf", 60); lh = 70
    tw = max(int(f.getlength(l)) for l in lines); bw, bh = tw + 70, lh * len(lines) + 40
    im = Image.new("RGBA", (bw + 40, bh + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((20, 20, 20 + bw, 20 + bh), 18, fill=(250, 247, 240, 245), outline=col + (255,), width=8)   # paper backing: reads over the sofa
    for k, l in enumerate(lines): d.text((20 + bw / 2, 20 + 20 + lh * k + lh / 2), l, font=f, fill=col + (255,), anchor="mm")
    im = im.rotate(rot, resample=Image.BICUBIC, expand=True)
    if im.width > w_max: im = im.resize((w_max, int(im.height * w_max / im.width)), Image.LANCZOS)
    return im


def icon_eye_clean():
    """the sample's eye without the white box at the corners (it shows on the clinic wall)"""
    im = Image.new("RGBA", (600, 600), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    u = np.linspace(0, 1, 80); xs = 85 + 430 * u
    pts = [(x, 300 - 135 * math.sin(math.pi * k)) for x, k in zip(xs, u)] + [(x, 300 + 105 * math.sin(math.pi * k)) for x, k in zip(xs[::-1], u[::-1])]
    d.polygon(pts, fill=(255, 255, 255)); d.line(pts + [pts[0]], fill=INK, width=12, joint="curve")
    d.ellipse((215, 215, 385, 385), fill=TEAL, outline=INK, width=8); d.ellipse((262, 262, 338, 338), fill=INK)
    d.ellipse((300, 245, 335, 280), fill=(255, 255, 255))
    for x0, y0, x1, y1 in ((170, 218, 150, 172), (235, 182, 225, 132), (300, 168, 300, 116), (365, 182, 375, 132), (430, 218, 450, 172)):
        d.line((x0, y0, x1, y1), fill=INK, width=10)
    return im


CX = 0.82                                                                   # the clinic wall's empty right side
CARDS = [  # a: section that asks, b: section where the card leaves; stamp lands on (section, word)
    dict(a="q1a", b="q1b", pill=S.pill("SAWAAL 1"), icon=S.icon_tooth(False, True), text=S.qtext(["Masoodon", "se khoon?"]),
         stamp=stamp(["DENTIST KO", "DIKHAIYE"], TEAL), stamp_at=("q1b", 11), text_on=3),
    dict(a="q2a", b="q2b", pill=S.pill("SAWAAL 2"), icon=icon_eye_clean(), text=S.qtext(["Bachchon ki", "aankhein?"]),
         stamp=stamp(["3–5 SAAL"], TEAL), stamp_at=("q2a", 8), text_on=0),
    dict(a="q3a", b="q3b", pill=S.pill("SAWAAL 3"), icon=S.icon_tooth(False), text=S.qtext(["Check-up", "kitni baar?"]),
         stamp=stamp(["DENTIST", "BATAYENGE"], TEAL), stamp_at=("q3b", 5), text_on=2),
]
for c in CARDS:
    c["icon"] = c["icon"].resize((270, 270), Image.LANCZOS)
    if c["text"].width > 345: c["text"] = c["text"].resize((345, int(c["text"].height * 345 / c["text"].width)), Image.LANCZOS)   # keep clear of the right edge
SPRITES = {k: Image.open(HERE / "brand" / f"{k}_cut.png").convert("RGBA") for k in ("blinky", "smiley")}
place = ph.place


def card_times(c):
    t_on = word(c["a"], 0) - 0.1
    t_off = sec_end(c["b"]) - 0.45
    return t_on, t_off


def clinic_layer(t, c):
    for cd in CARDS:
        t_on, t_off = card_times(cd)
        if not (t_on <= t < t_off + 0.35): continue
        out = 1 - ph.ease_in(t, t_off, 0.3)
        place(c, cd["pill"], CX, 0.085, ph.pop(t, t_on), ph.ease_in(t, t_on, 0.12) * out)
        place(c, cd["icon"], CX, 0.17, ph.pop(t, t_on + 0.15) * (0.9 + 0.1 * out), ph.ease_in(t, t_on + 0.15, 0.12) * out)
        tt = word(cd["a"], cd["text_on"]) - 0.05
        place(c, cd["text"], CX, 0.27, 1.0, ph.ease_in(t, tt, 0.25) * out)
        ts = word(*cd["stamp_at"])
        if t >= ts:
            sc = 1.0 if t >= ts + 0.16 else (1.6 - 0.6 * ph.ease_in(t, ts, 0.16))   # a stamp lands: big -> its size
            place(c, cd["stamp"], CX, 0.365, sc, ph.ease_in(t, ts, 0.08) * out)


def welcome_layer(t, c):
    tw = t - BY["welcome"]["t0"]; a = ph.ease_in(tw, 0.4, 0.4)
    if a <= 0: return
    d = ImageDraw.Draw(c)
    d.text((540, 610), "Dental & Eye Care", font=font("times.ttf", 88), fill=INK + (int(255 * a),), anchor="ms")
    d.text((540, 690), "New Rajinder Nagar · New Delhi", font=font("timesi.ttf", 50), fill=INK + (int(255 * a),), anchor="ms")


def end_frame(t):
    """the end card on plain paper; the logo and the disclosure are CAST items over it"""
    te = t - BY["end"]["t0"]; c = Image.new("RGBA", (W, H), PAPER + (255,)); d = ImageDraw.Draw(c)
    a = ph.ease_in(te, 0.3, 0.4)
    if a > 0:
        d.text((540, 905), "Patients ke sawaal,", font=font("times.ttf", 86), fill=INK + (int(255 * a),), anchor="ms")
        d.text((540, 1005), "Dr. Tara ke jawaab.", font=font("timesi.ttf", 86), fill=INK + (int(255 * a),), anchor="ms")
    a = ph.ease_in(te, 0.6, 0.35)
    if a > 0:
        f = font("arialbd.ttf", 40); txt = "Save this for your next check-up"; tw = d.textlength(txt, font=f); y = 1090 + 14 * (1 - a)
        d.rounded_rectangle([540 - tw / 2 - 50, y, 540 + tw / 2 + 50, y + 96], radius=48, fill=INK + (int(255 * a),))
        d.text((540, y + 49), txt, font=f, fill=PAPER + (int(255 * a),), anchor="mm")
    for k, (name, x) in enumerate((("blinky", 0.36), ("smiley", 0.64))):
        img = SPRITES[name].resize((170, int(SPRITES[name].height * 170 / SPRITES[name].width)), Image.LANCZOS)
        place(c, img, x, 0.69, ph.pop(te, 0.9 + 0.12 * k), ph.ease_in(te, 0.9 + 0.12 * k, 0.12))
    return c


def overlay(t):
    if t < BY["q1a"]["t0"]: return S.overlay(t)          # the hook: same drawings and timing as the sample
    c = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    if t < BY["welcome"]["t0"]: clinic_layer(t, c)
    else: welcome_layer(t, c)
    return c


# ---- picture ----
def decode(s):
    vf = f"trim=start_frame={s['head']}:end_frame={s['tail']},setpts=PTS-STARTPTS,fps={FPS},scale={W}:{H}:flags=lanczos,format=rgb24"
    p = subprocess.Popen([FFMPEG, "-v", "error", "-i", str(s["src"]), "-vf", vf, "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
    frames = []
    while True:
        b = p.stdout.read(W * H * 3)
        if len(b) < W * H * 3: break
        frames.append(np.frombuffer(b, np.uint8).reshape(H, W, 3))
    p.wait()
    while len(frames) < s["n"]: frames.append(frames[-1])
    return frames[: s["n"]]


def pic():
    enc = subprocess.Popen([FFMPEG, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                            "-c:v", "libx264", "-preset", "medium", "-crf", "14", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
                            str(OUT / "pic_full.mp4")], stdin=subprocess.PIPE)
    base, written = {}, 0
    for idx, s in enumerate(SECS):
        fr = decode(s) if s["src"] else None
        xf = s["key"] in CLINIC[1:]
        for i in range(s["n"]):
            g = s["at"] + i
            if fr is None: base[g] = "end"; continue
            img = fr[i]
            if xf and isinstance(base.get(g), np.ndarray):           # overlaps the clinic clip before: crossfade
                k = (i + 1) / (XF + 1); img = (base[g].astype(np.float32) * (1 - k) + img.astype(np.float32) * k).astype(np.uint8)
            base[g] = img
        upto = SECS[idx + 1]["at"] if idx + 1 < len(SECS) else TOTAL
        for g in range(written, upto): _write(enc, base, g)
        written = upto
    enc.stdin.close(); enc.wait(); print("pic", TOTAL, "frames", TOTAL / FPS, "s")


def _write(enc, base, g):
    t = g / FPS
    if isinstance(base[g], str): im = end_frame(t)
    else: im = Image.fromarray(base[g]).convert("RGBA"); im.alpha_composite(overlay(t))
    enc.stdin.write(im.convert("RGB").tobytes()); base[g] = None


def still(t):
    s = [s for s in SECS if s["t0"] <= t][-1]
    if s["src"] is None: im = end_frame(t)
    else:
        src_t = s["off"] + (t - s["t0"])
        raw = subprocess.run([FFMPEG, "-v", "error", "-ss", f"{src_t:.3f}", "-i", str(s["src"]), "-frames:v", "1", "-vf", f"scale={W}:{H}",
                              "-f", "rawvideo", "-pix_fmt", "rgba", "-"], capture_output=True, check=True).stdout
        im = Image.frombytes("RGBA", (W, H), raw); im.alpha_composite(overlay(t))
    im.convert("RGB").save(HERE / "qc" / f"full_{t}.png")


# ---- sound ----
SR = 48000
load, lufs, write, join = S.load, S.lufs, S.write, S.join
VOICE_LUFS = -15.0


def audio():
    CAST.mkdir(parents=True, exist_ok=True); vo = OUT / "vo"; out = {}
    for k in CLINIC:
        s = BY[k]; n = int(PIC[k] / 24 * SR) + SR
        tara = load(vo / f"{k}_kanika_1.mp3")
        if k in ASKER:
            who, cut = ASKER[k]; mascot = load(vo / f"{k}_{SMILEY if who == 'smiley' else who}_1.mp3")
            x = join(mascot, tara, cut, n)
        else:
            x = np.pad(tara, (0, max(0, n - len(tara))))[:n]
        x = x[int(s["off"] * SR): int(s["tail"] / 24 * SR)]
        r = np.arange(len(x)); x = x * np.minimum(1, (len(x) - r) / (0.05 * SR))     # no click at the cut-off
        out[f"v_{k}"] = x
    for k, x in out.items():
        x = x * 10 ** ((VOICE_LUFS - lufs(x)) / 20); write(CAST / f"{k}.wav", x); print(k, round(len(x) / SR, 3))
    # bed: the sample's soft plucks under the whole reel, quieter under the clinic, plus pops / stamp thuds
    n = int(TOTAL / FPS * SR); bed = np.zeros(n); semi = lambda s_: 261.63 * 2 ** (s_ / 12); beat = 60 / 98
    def put(arr, t0, y):
        i = int(t0 * SR); k = min(n, i + len(y))
        if 0 <= i < n: arr[i:k] += y[:k - i]
    def pluck(fq, dur, amp):
        t = np.arange(int(dur * SR)) / SR
        return (np.sin(2 * np.pi * fq * t) + 0.3 * np.sin(2 * np.pi * 4 * fq * t) * np.exp(-t * 30)) * np.exp(-t * 5.5) * amp
    prog = [(5, 9, 12, 16), (9, 12, 16, 21), (2, 5, 9, 14), (-2, 2, 5, 10)]; t0, c = 0.1, 0
    while t0 < n / SR:
        ch = prog[c % 4]
        for k in range(8): put(bed, t0 + k * beat / 2, pluck(semi(ch[(0, 2, 1, 3, 2, 1, 3, 2)[k]] + 12), 0.9, 0.018 if k % 2 == 0 else 0.012))
        put(bed, t0, pluck(semi(ch[0] - 12), 1.4, 0.04)); t0 += 4 * beat; c += 1
    sfx = np.zeros(n)
    def pop(t0, fq, amp=0.06):
        t = np.arange(int(0.18 * SR)) / SR; put(sfx, t0, np.sin(2 * np.pi * (fq + 500 * np.exp(-t * 40)) * t) * np.exp(-t * 22) * amp)
    def thud(t0, amp=0.12):
        t = np.arange(int(0.25 * SR)) / SR; rng = np.random.default_rng(int(t0 * 100))
        put(sfx, t0, (np.sin(2 * np.pi * (90 + 60 * np.exp(-t * 30)) * t) + 0.25 * rng.standard_normal(len(t)) * np.exp(-t * 60)) * np.exp(-t * 18) * amp)
    pop(S.word("hook", 0), 620); pop(S.word("hook", 2), 760); pop(S.word("hook", 16), 680)
    for cd in CARDS:
        t_on, _ = card_times(cd); pop(t_on, 700); pop(t_on + 0.15, 780); thud(word(*cd["stamp_at"]) + 0.12)
    te = BY["end"]["t0"]; pop(te + 0.3, 620); pop(te + 0.6, 760); pop(te + 0.9, 680); pop(te + 1.02, 740)
    a, b = int(BY["q1a"]["t0"] * SR), int(BY["welcome"]["t0"] * SR); r = np.arange(n)
    bed *= 1 - 0.45 * np.clip(np.minimum((r - a) / (0.5 * SR), (b - r) / (0.5 * SR)), 0, 1)
    bed *= np.minimum(1, np.minimum(r / (0.02 * SR), (n - r) / (1.2 * SR)))
    bed = bed * 10 ** ((-31 - lufs(bed)) / 20) + sfx
    write(CAST / "bed.wav", bed); print("bed", round(n / SR, 3))


if __name__ == "__main__":
    c = sys.argv[1]
    if c == "layout":
        for s in SECS: print(f"{s['key']:8s} t0 {s['t0']:7.3f}  len {s['n'] / FPS:6.3f}  head {s['head']:3d} tail {s['tail']:3d}")
        print("TOTAL", TOTAL, TOTAL / FPS)
    elif c == "pic": pic()
    elif c == "still":
        for t in sys.argv[2:]: still(float(t))
    elif c == "audio": audio()
