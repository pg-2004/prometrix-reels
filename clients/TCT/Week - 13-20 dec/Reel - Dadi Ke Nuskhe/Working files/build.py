"""The full TCT "Nuskhe: Kaam ya Nuksaan?" reel, picture and sound, ready for the CAST timeline (tl.py).
The picture carries only what CAST can't draw: the hook's drawn icons, the nuskha cards and verdict stamps on the clinic
wall, the welcome address and the end card. The TCT logo, the subtitles and the disclosure are CAST overlay/text items.
  python build.py layout          -> prints the sections
  python build.py pic             -> out/pic_full.mp4 (1080x1920, 30 fps, no sound)
  python build.py still <t> ...   -> qc/full_<t>.png (one frame of the picture)
  python build.py audio           -> out/cast/*.wav: one voice file per section, plus bed.wav (music + pops)"""
import json, math, subprocess, sys, wave
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from cast_paths import FFMPEG
import pic_hook as ph

HERE = Path(__file__).parent; OUT = HERE / "out"; CAST = OUT / "cast"
W, H, FPS = 1080, 1920, 30
INK, TEAL, GREEN, RED = ph.INK, ph.TEAL, ph.GREEN, ph.RED
AMBER = (196, 122, 18); PAPER = (244, 241, 234); GREY = (138, 134, 124)
font = ph.font
WORDS = json.loads((OUT / "words.json").read_text(encoding="utf-8"))

# ---- sections: (key, source, head, tail) in 24 fps source frames; lengths are multiples of 4 so they land on 30 fps frames
TARA = ["intro", "rose_a", "rose_b", "clove_a", "clove_b", "salt_a", "salt_b", "close"]
XF = 3            # 30 fps frames of crossfade between two Tara clips (hides the small pose change at a join)
END_LEN = 5.0


def trims(key):
    w = WORDS[f"tara_{key}"]; pic = {"intro": 192, "rose_a": 216, "rose_b": 144, "clove_a": 240, "clove_b": 168,
                                       "salt_a": 240, "salt_b": 168, "close": 144}[key]
    head = max(0, int((w[0][1] - 0.3) * 6) * 4)
    tail = min(pic, math.ceil((w[-1][2] + 0.5) * 6) * 4)
    return head, tail


def layout():
    secs, f = [], 0                                   # f: start in 30 fps frames
    secs.append(dict(key="hook", src=OUT / "hook.mp4", head=0, tail=240, at=0)); f = 300
    for i, k in enumerate(TARA):
        h, t = trims(k)
        if i: f -= XF
        secs.append(dict(key=f"tara_{k}", src=OUT / f"tara_{k}.mp4", head=h, tail=t, at=f)); f += (t - h) * 5 // 4
    secs.append(dict(key="welcome", src=OUT / "welcome.mp4", head=0, tail=168, at=f)); f += 210
    secs.append(dict(key="end", src=None, head=0, tail=0, at=f)); f += int(END_LEN * FPS)
    for s in secs:
        s["n"] = (s["tail"] - s["head"]) * 5 // 4 if s["src"] else int(END_LEN * FPS)
        s["t0"] = s["at"] / FPS; s["off"] = s["head"] / 24     # reel time of the section start; source time at that start
    return secs, f


SECS, TOTAL = layout()
BY = {s["key"]: s for s in SECS}


def at(key, local):
    """reel time of a moment given in the section's own source time (e.g. a word time in the clip)"""
    s = BY[key]; return s["t0"] + local - s["off"]


def word(key, i): return at(f"tara_{key}", WORDS[f"tara_{key}"][i][1])


# ---- drawn things ----
def stamp(lines, col, w_max=380, rot=-6):
    f = font("georgiab.ttf", 64); lh = 74
    tw = max(int(f.getlength(l)) for l in lines); bw, bh = tw + 70, lh * len(lines) + 44
    im = Image.new("RGBA", (bw + 40, bh + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((20, 20, 20 + bw, 20 + bh), 18, outline=col + (255,), width=8)
    for k, l in enumerate(lines): d.text((20 + bw / 2, 20 + 22 + lh * k + lh / 2), l, font=f, fill=col + (255,), anchor="mm")
    im = im.rotate(rot, resample=Image.BICUBIC, expand=True)
    if im.width > w_max: im = im.resize((w_max, int(im.height * w_max / im.width)), Image.LANCZOS)
    return im


def label(top, sub):
    f1, f2 = font("georgiab.ttf", 46), font("georgiai.ttf", 38)
    im = Image.new("RGBA", (400, 130), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((200, 40), top, font=f1, fill=INK + (255,), anchor="mm"); d.text((200, 98), sub, font=f2, fill=INK + (255,), anchor="mm")
    return im


def chip(text, col, mark):
    im = ph.word_img(text, col, mark); return im.resize((int(im.width * 0.5), int(im.height * 0.5)), Image.LANCZOS)


ICON = {"rose": ph.icon_rosewater(False), "clove": ph.icon_clove(False), "salt": ph.icon_salt(False)}
ICON = {k: v.resize((270, 270), Image.LANCZOS) for k, v in ICON.items()}
CX = 0.82                                                                   # the clinic wall's empty right side
NUSKHE = {  # card: icon, label, stamp; shown from the label word of part a to the end of part b
    "rose": dict(a="rose_a", b="rose_b", on=3, stamp_on=20, label=label("Gulab jal", "aankhon mein"),
                 stamp=stamp(["SAMBHAL KE"], AMBER)),
    "clove": dict(a="clove_a", b="clove_b", on=3, stamp_on=9, label=label("Laung ka tel", "daant dard mein"),
                  stamp=stamp(["THODA KAAM", "KARTA HAI"], GREEN)),
    "salt": dict(a="salt_a", b="salt_b", on=0, stamp_on=12, label=label("Namak / koyla", "daant pe ragadna"),
                 stamp=stamp(["NUKSAAN"], RED)),
}
INTRO_CHIPS = [(chip("KAAM", GREEN, "tick"), 3, 0.155), (chip("BEASAR", AMBER, "cross"), 10, 0.225),
               (chip("NUKSAAN", RED, "cross"), 13, 0.295)]
SPRITES = {k: Image.open(HERE / "brand" / f"{k}_cut.png").convert("RGBA") for k in ("blinky", "smiley")}


def place(c, img, cx, cy, scale=1.0, alpha=1.0): ph.place(c, img, cx, cy, scale, alpha)


def fade(t, t0, t1, d=0.25):
    """1 inside [t0, t1], easing in at t0 and out at t1"""
    return max(0.0, min(1.0, (t - t0) / d, (t1 - t) / d))


def tara_layer(t, c):
    s0, s1 = BY["tara_intro"], BY["tara_rose_a"]
    for img, i, y in INTRO_CHIPS:
        t_on = word("intro", i); a = ph.ease_in(t, t_on, 0.12) * (1 - ph.ease_in(t, s1["t0"] - 0.35, 0.3))
        if a > 0: place(c, img, CX, y, ph.pop(t, t_on), a)
    for k, n in NUSKHE.items():
        t_on = word(n["a"], n["on"]) - 0.15; b = BY[f"tara_{n['b']}"]; t_off = b["t0"] + b["n"] / FPS - 0.3
        if not (t_on <= t < t_off + 0.4): continue
        out = 1 - ph.ease_in(t, t_off, 0.3)
        place(c, ICON[k], CX, 0.135, ph.pop(t, t_on) * (0.9 + 0.1 * out), ph.ease_in(t, t_on, 0.12) * out)
        place(c, n["label"], CX, 0.235, 1.0, ph.ease_in(t, t_on + 0.2, 0.25) * out)
        ts = word(n["a"], n["stamp_on"])
        sc = 1.0 if t >= ts + 0.16 else (1.6 - 0.6 * ph.ease_in(t, ts, 0.16))     # a stamp lands: big -> its size
        place(c, n["stamp"], CX, 0.31, sc, ph.ease_in(t, ts, 0.08) * out)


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
        d.text((540, 905), "Nuskhe:", font=font("times.ttf", 92), fill=INK + (int(255 * a),), anchor="ms")
        d.text((540, 1010), "kaam ya nuksaan?", font=font("timesi.ttf", 92), fill=INK + (int(255 * a),), anchor="ms")
    a = ph.ease_in(te, 0.6, 0.35)
    if a > 0:
        f = font("arialbd.ttf", 40); txt = "Save this before you try a nuskha"; tw = d.textlength(txt, font=f); y = 1090 + 14 * (1 - a)
        d.rounded_rectangle([540 - tw / 2 - 50, y, 540 + tw / 2 + 50, y + 96], radius=48, fill=INK + (int(255 * a),))
        d.text((540, y + 49), txt, font=f, fill=PAPER + (int(255 * a),), anchor="mm")
    for k, (name, x) in enumerate((("blinky", 0.36), ("smiley", 0.64))):
        img = SPRITES[name].resize((170, int(SPRITES[name].height * 170 / SPRITES[name].width)), Image.LANCZOS)
        place(c, img, x, 0.69, ph.pop(te, 0.9 + 0.12 * k), ph.ease_in(te, 0.9 + 0.12 * k, 0.12))
    return c


def overlay(t):
    c = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    if t < BY["tara_intro"]["t0"]: return ph.frame(t)
    if t < BY["welcome"]["t0"]: tara_layer(t, c)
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
        for i in range(s["n"]):
            g = s["at"] + i
            if fr is None: base[g] = "end"; continue
            img = fr[i]
            if isinstance(base.get(g), np.ndarray):                  # overlaps the clip before: crossfade
                k = (i + 1) / (XF + 1); img = (base[g].astype(np.float32) * (1 - k) + img.astype(np.float32) * k).astype(np.uint8)
            base[g] = img
        upto = SECS[idx + 1]["at"] if idx + 1 < len(SECS) else TOTAL   # frames before the next section can't change now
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


def load(f):
    raw = subprocess.run([FFMPEG, "-v", "error", "-i", str(f), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()


def lufs(x):
    p = subprocess.run([FFMPEG, "-hide_banner", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", "ebur128", "-f", "null", "-"],
                       input=x.astype(np.float32).tobytes(), capture_output=True)
    line = [l for l in p.stderr.decode(errors="ignore").splitlines() if l.strip().startswith("I:")][-1]
    return float(line.split()[1])


def write(path, x):
    st = np.clip(np.stack([x, x], 1), -1, 1)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st * 32767).astype(np.int16).tobytes())


def splice(base, take, a, b):
    """base with [a, b] s replaced by the same span of take (same timing), level-matched, 15 ms crossfades"""
    i, j = int(a * SR), int(b * SR); take = np.pad(take, (0, max(0, len(base) - len(take))))[: len(base)]
    rms = lambda x: np.sqrt((x ** 2).mean() + 1e-12); seg = take[i:j] * (rms(base[i:j]) / rms(take[i:j]))
    x = int(0.015 * SR); f = np.linspace(0, 1, x); out = base.copy(); out[i:j] = seg
    out[i:i + x] = base[i:i + x] * (1 - f) + seg[:x] * f; out[j - x:j] = seg[-x:] * (1 - f) + base[j - x:j] * f
    return out


def lag(a, b):
    """how far b's voice sits after a's (s), from their loudness envelopes"""
    env = lambda x: np.sqrt(np.convolve(x ** 2, np.ones(480) / 480, "same")[::480])
    ea, eb = env(a), env(b); n = min(len(ea), len(eb)); ea, eb = ea[:n] - ea[:n].mean(), eb[:n] - eb[:n].mean()
    c = np.correlate(eb, ea, "full"); return (np.argmax(c) - (n - 1)) * 0.01


VOICE_LUFS = -15.0


def audio():
    CAST.mkdir(parents=True, exist_ok=True); out = {}
    # hook: Omni's voices with Blinky as Teddy (the sample's splice), no bed
    v = load(OUT / "hook.wav"); v = np.pad(v, (0, max(0, 10 * SR - len(v))))[: 10 * SR]
    b = load(OUT / "vo" / "blinky_hook_1.mp3"); full = np.zeros_like(v); full[int(0.9 * SR):int(0.9 * SR) + len(b)] = b[: len(v) - int(0.9 * SR)]
    out["v_hook"] = splice(v, full, 0.9, 0.9 + len(b) / SR)
    for k in TARA:
        s = BY[f"tara_{k}"]; omni = load(s["src"]); take = load(OUT / "vo" / f"tara_{k}_kanika_1.mp3")
        print(f"tara_{k}: kanika lag {lag(omni, take):+.2f} s")
        out[f"v_tara_{k}"] = take[int(s["off"] * SR): int(s["tail"] / 24 * SR)]
    w = load(OUT / "welcome.mp4"); te = load(OUT / "vo" / "welcome_teddy_1.mp3"); ww = WORDS["welcome"]
    print(f"welcome: teddy lag {lag(w, te):+.2f} s")
    out["v_welcome"] = splice(w, te, ww[0][1] - 0.2, ww[-1][2] + 0.25)[: 7 * SR]
    for k, x in out.items():
        x = x * 10 ** ((VOICE_LUFS - lufs(x)) / 20); write(CAST / f"{k}.wav", x); print(k, round(len(x) / SR, 3))
    # bed: soft plucks (F major) under the whole reel, quieter while Tara talks, plus a pop on each drawn item
    n = int(TOTAL / FPS * SR); bed = np.zeros(n); semi = lambda s: 261.63 * 2 ** (s / 12); beat = 60 / 98
    def put(t0, y):
        i = int(t0 * SR); k = min(n, i + len(y))
        if 0 <= i < n: bed[i:k] += y[:k - i]
    def pluck(f, dur, amp):
        t = np.arange(int(dur * SR)) / SR
        return (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * 4 * f * t) * np.exp(-t * 30)) * np.exp(-t * 5.5) * amp
    prog = [(5, 9, 12, 16), (9, 12, 16, 21), (2, 5, 9, 14), (-2, 2, 5, 10)]; t0, c = 0.1, 0
    while t0 < n / SR:
        ch = prog[c % 4]
        for k in range(8): put(t0 + k * beat / 2, pluck(semi(ch[(0, 2, 1, 3, 2, 1, 3, 2)[k]] + 12), 0.9, 0.018 if k % 2 == 0 else 0.012))
        put(t0, pluck(semi(ch[0] - 12), 1.4, 0.04)); t0 += 4 * beat; c += 1
    sfx = np.zeros(n)
    def pop(t0, f, amp=0.06):
        t = np.arange(int(0.18 * SR)) / SR; y = np.sin(2 * np.pi * (f + 500 * np.exp(-t * 40)) * t) * np.exp(-t * 22) * amp
        i = int(t0 * SR); k = min(n, i + len(y)); sfx[i:k] += y[:k - i]
    def thud(t0, amp=0.12):
        t = np.arange(int(0.25 * SR)) / SR; rng = np.random.default_rng(int(t0 * 100))
        y = (np.sin(2 * np.pi * (90 + 60 * np.exp(-t * 30)) * t) + 0.25 * rng.standard_normal(len(t)) * np.exp(-t * 60)) * np.exp(-t * 18) * amp
        i = int(t0 * SR); k = min(n, i + len(y)); sfx[i:k] += y[:k - i]
    for t, f in ((1.06, 620), (1.88, 700), (2.48, 780), (5.44, 660), (7.72, 820), (8.72, 600), (8.88, 520)): pop(t, f)
    for (_, i, _), f in zip(INTRO_CHIPS, (700, 600, 520)): pop(word("intro", i), f)
    for k, nk in NUSKHE.items():
        pop(word(nk["a"], nk["on"]) - 0.15, 680); thud(word(nk["a"], nk["stamp_on"]) + 0.12)
    te = BY["end"]["t0"]; pop(te + 0.3, 620); pop(te + 0.6, 760); pop(te + 0.9, 680); pop(te + 1.02, 740)
    # music a little lower under Tara
    a, b = int(BY["tara_intro"]["t0"] * SR), int(BY["welcome"]["t0"] * SR); r = np.arange(n)
    duck = 1 - 0.45 * np.clip(np.minimum((r - a) / (0.5 * SR), (b - r) / (0.5 * SR)), 0, 1)
    bed = bed * duck
    bed *= np.minimum(1, np.minimum(r / (0.02 * SR), (n - r) / (1.2 * SR)))
    bed = bed * 10 ** ((-31 - lufs(bed)) / 20) + sfx
    write(CAST / "bed.wav", bed); print("bed", round(n / SR, 3), "lufs", round(lufs(bed), 1))
    (CAST / "layout.json").write_text(json.dumps({s["key"]: dict(t0=round(s["t0"], 4), n=s["n"], off=round(s["off"], 4))
                                                  for s in SECS} | {"TOTAL": TOTAL}, indent=1))


if __name__ == "__main__":
    ph.BAKE = False
    c = sys.argv[1]
    if c == "layout":
        for s in SECS: print(f"{s['key']:14s} t0 {s['t0']:7.3f}  len {s['n'] / FPS:6.3f}  head {s['head']:3d} tail {s['tail']:3d}")
        print("TOTAL", TOTAL, TOTAL / FPS)
    elif c == "pic": pic()
    elif c == "still":
        for t in sys.argv[2:]: still(float(t))
    elif c == "audio": audio()
