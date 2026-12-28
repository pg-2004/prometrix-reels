"""The full TCT "Pichhle saal ki mithai" reel: picture and sound, ready for the CAST timeline (tl.py).
The picture carries only what CAST can't draw: the three tip cards on the clinic wall and the end card.
Logo, subtitles, disclosure and the Prometrix P are CAST items.
  python build.py layout          -> prints the sections
  python build.py pic             -> out/pic_full.mp4 (1080x1920, 30 fps, no sound)
  python build.py still <t> ...   -> qc/full_<t>.png
  python build.py audio           -> out/cast/v_<key>.wav per section + bed.wav (music + pops)"""
import json, math, subprocess, sys, wave
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from cast_paths import FFMPEG
import gfx as ph

HERE = Path(__file__).parent; OUT = HERE / "out"; CAST = OUT / "cast"
W, H, FPS = 1080, 1920, 30
INK, TEAL, CORAL = ph.INK, ph.TEAL, ph.CORAL
PAPER = (244, 241, 234)
font, place, pop, ease_in = ph.font, ph.place, ph.pop, ph.ease_in
WORDS = json.loads((OUT / "words.json").read_text(encoding="utf-8"))

SWEETS_SLOW = 1.0625                 # the 8 s push-in played at 8.5 s, so the voice line has room
SWEETS_N = 255                       # 8.5 s at 30 fps
VO_AT = 0.25                         # the sweets voice-over starts here
CLINIC = ["intro", "t1", "t2", "t3", "close"]
PIC = {"intro": 144, "t1": 144, "t2": 192, "t3": 168, "close": 144}   # clip length, 24 fps frames
XF = 3                                # 30 fps frames of crossfade between two clinic clips
END_LEN = 5.0


def trims(key):
    w = WORDS[key]
    head = max(0, int((w[0][1] - 0.3) * 6) * 4)
    tail = min(PIC[key], math.ceil((w[-1][2] + 0.5) * 6) * 4)
    return head, tail


def layout():
    secs = [dict(key="sweets", src=OUT / "sweets.mp4", head=0, tail=0, at=0, n=SWEETS_N)]; f = SWEETS_N
    for i, k in enumerate(CLINIC):
        h, t = trims(k)
        if i: f -= XF
        n = (t - h) * 5 // 4
        secs.append(dict(key=k, src=OUT / f"{k}.mp4", head=h, tail=t, at=f, n=n)); f += n
    secs.append(dict(key="end", src=None, head=0, tail=0, at=f, n=int(END_LEN * FPS))); f += int(END_LEN * FPS)
    for s in secs: s["t0"] = s["at"] / FPS; s["off"] = s["head"] / 24
    return secs, f


SECS, TOTAL = layout()
BY = {s["key"]: s for s in SECS}


def at(key, local):
    if key == "sweets": return VO_AT + local
    s = BY[key]; return s["t0"] + local - s["off"]
def word(key, i): return at(key, WORDS[key][i][1])
def word_end(key, i): return at(key, WORDS[key][i][2])
def sec_end(key): s = BY[key]; return s["t0"] + s["n"] / FPS


# ---- drawn things (600 px tiles) ----
def _tile(): return Image.new("RGBA", (600, 600), (0, 0, 0, 0))


def icon_glass():
    im = _tile(); d = ImageDraw.Draw(im); lw = 12
    d.polygon([(190, 250), (410, 250), (385, 520), (215, 520)], fill=(208, 234, 240))           # water
    d.line([(165, 110), (435, 110), (395, 525), (205, 525), (165, 110)], fill=INK, width=lw, joint="curve")
    d.line([(190, 250), (410, 250)], fill=TEAL, width=8)
    d.line([(225, 300), (240, 470)], fill=(255, 255, 255), width=14)                             # shine
    d.polygon([(500, 170), (468, 240), (532, 240)], fill=TEAL); d.ellipse((466, 212, 534, 280), fill=TEAL)   # drop
    return im


def icon_plate():
    im = _tile(); d = ImageDraw.Draw(im)
    d.ellipse((70, 120, 530, 520), fill=(255, 255, 255), outline=INK, width=12)
    d.ellipse((140, 185, 460, 455), outline=(205, 200, 190), width=8)
    d.ellipse((175, 250, 265, 340), fill=(232, 228, 214), outline=INK, width=7)                   # roti / rice
    d.ellipse((300, 220, 410, 330), fill=(240, 170, 60), outline=INK, width=7)                    # a laddoo, on the plate
    for x, y in ((330, 250), (370, 265), (345, 295), (385, 300)): d.ellipse((x - 6, y - 6, x + 6, y + 6), fill=(214, 140, 40))
    d.ellipse((250, 350, 360, 420), fill=(214, 150, 70), outline=INK, width=7)                    # dal
    d.rounded_rectangle((520, 150, 548, 470), 14, fill=(190, 190, 185), outline=INK, width=6)     # spoon
    return im


def icon_brush():
    im = _tile(); d = ImageDraw.Draw(im)
    hd = Image.new("RGBA", (600, 600), (0, 0, 0, 0)); g = ImageDraw.Draw(hd)
    g.rounded_rectangle((40, 300, 400, 352), 26, fill=TEAL, outline=INK, width=10)                 # handle
    g.rounded_rectangle((380, 290, 560, 340), 14, fill=(255, 255, 255), outline=INK, width=9)      # head
    for x in range(396, 552, 20): g.line((x, 290, x, 215), fill=INK, width=8)                     # bristles
    g.rounded_rectangle((388, 160, 556, 216), 28, fill=(255, 255, 255), outline=INK, width=8)     # paste
    g.line((412, 188, 532, 188), fill=CORAL, width=12)
    hd = hd.rotate(28, resample=Image.BICUBIC, center=(300, 300))
    im.alpha_composite(hd, (0, 40))
    return im


def pill(text, col=TEAL):
    f_ = font("arialbd.ttf", 34); tw = int(f_.getlength(text)); im = Image.new("RGBA", (tw + 64, 66), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, tw + 63, 65), 33, fill=col); d.text(((tw + 64) / 2, 34), text, font=f_, fill=(255, 255, 255), anchor="mm")
    return im


def qtext(lines, maxw=360):
    f_ = font("georgiab.ttf", 58); lh = 70; tw = max(int(f_.getlength(l)) for l in lines)
    im = Image.new("RGBA", (tw + 20, lh * len(lines) + 10), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for k, l in enumerate(lines): d.text(((tw + 20) / 2, 5 + lh * k + lh / 2), l, font=f_, fill=INK, anchor="mm")
    if im.width > maxw: im = im.resize((maxw, int(im.height * maxw / im.width)), Image.LANCZOS)
    return im


CX = 0.79                                                  # the clinic wall's empty right side
CARDS = [  # sec: section of the tip; text appears on word text_on
    dict(sec="t1", pill=pill("BAAT 1"), icon=icon_glass(), text=qtext(["Paani se", "kulla"]), text_on=5),
    dict(sec="t2", pill=pill("BAAT 2"), icon=icon_plate(), text=qtext(["Meetha sirf", "khaane ke", "saath"]), text_on=9),
    dict(sec="t3", pill=pill("BAAT 3"), icon=icon_brush(), text=qtext(["Din mein", "2 baar,", "2 minute"]), text_on=1),
]
for c in CARDS: c["icon"] = c["icon"].resize((320, 320), Image.LANCZOS)


def card_times(c):
    return word(c["sec"], 0) - 0.1, sec_end(c["sec"]) - 0.45


def clinic_layer(t, c):
    for cd in CARDS:
        t_on, t_off = card_times(cd)
        if not (t_on <= t < t_off + 0.35): continue
        out = 1 - ease_in(t, t_off, 0.3)
        place(c, cd["pill"], CX, 0.07, pop(t, t_on), ease_in(t, t_on, 0.12) * out)
        place(c, cd["icon"], CX, 0.165, pop(t, t_on + 0.15) * (0.9 + 0.1 * out), ease_in(t, t_on + 0.15, 0.12) * out)
        tt = word(cd["sec"], cd["text_on"]) - 0.05
        place(c, cd["text"], CX, 0.29, 1.0, ease_in(t, tt, 0.25) * out)


def end_frame(t):
    """the end card on plain paper; the logo and the disclosure are CAST items over it"""
    te = t - BY["end"]["t0"]; c = Image.new("RGBA", (W, H), PAPER + (255,)); d = ImageDraw.Draw(c)
    a = ease_in(te, 0.3, 0.4)
    if a > 0:
        d.text((540, 905), "Naye saal ka", font=font("times.ttf", 92), fill=INK + (int(255 * a),), anchor="ms")
        d.text((540, 1010), "pehla check-up.", font=font("timesi.ttf", 92), fill=INK + (int(255 * a),), anchor="ms")
    a = ease_in(te, 0.6, 0.35)
    if a > 0:
        f = font("arialbd.ttf", 44); txt = "Book your check-up"; tw = d.textlength(txt, font=f); y = 1100 + 14 * (1 - a)
        d.rounded_rectangle([540 - tw / 2 - 60, y, 540 + tw / 2 + 60, y + 104], radius=52, fill=TEAL + (int(255 * a),))
        d.text((540, y + 53), txt, font=f, fill=(255, 255, 255, int(255 * a)), anchor="mm")
    a = ease_in(te, 0.9, 0.35)
    if a > 0:
        d.text((540, 1320), "Dental & Eye Care", font=font("times.ttf", 58), fill=INK + (int(255 * a),), anchor="ms")
        d.text((540, 1385), "New Rajinder Nagar · New Delhi", font=font("timesi.ttf", 46), fill=INK + (int(255 * a),), anchor="ms")
    return c


def overlay(t):
    c = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    if BY["t1"]["t0"] <= t < BY["end"]["t0"]: clinic_layer(t, c)
    return c


# ---- picture ----
def decode(s):
    if s["key"] == "sweets":
        vf = f"setpts={SWEETS_SLOW}*PTS,fps={FPS},scale={W}:{H}:flags=lanczos,format=rgb24"
    else:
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
            if xf and isinstance(base.get(g), np.ndarray):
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
        src_t = (t - s["t0"]) / SWEETS_SLOW if s["key"] == "sweets" else s["off"] + (t - s["t0"])
        raw = subprocess.run([FFMPEG, "-v", "error", "-ss", f"{src_t:.3f}", "-i", str(s["src"]), "-frames:v", "1", "-vf", f"scale={W}:{H}",
                              "-f", "rawvideo", "-pix_fmt", "rgba", "-"], capture_output=True, check=True).stdout
        im = Image.frombytes("RGBA", (W, H), raw); im.alpha_composite(overlay(t))
    im.convert("RGB").save(HERE / "qc" / f"full_{t}.png")


# ---- sound ----
SR = 48000
VOICE_LUFS = -15.0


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
    CAST.mkdir(parents=True, exist_ok=True); vo = OUT / "vo"; out = {"v_sweets": load(vo / "kanika_sweets_1.mp3")}
    for k in CLINIC:
        s = BY[k]; n = int(PIC[k] / 24 * SR) + SR
        x = load(vo / f"{k}_kanika_1.mp3"); x = np.pad(x, (0, max(0, n - len(x))))[:n]
        x = x[int(s["off"] * SR): int(s["tail"] / 24 * SR)]
        r = np.arange(len(x)); x = x * np.minimum(1, (len(x) - r) / (0.05 * SR))
        out[f"v_{k}"] = x
    for k, x in out.items():
        x = x * 10 ** ((VOICE_LUFS - lufs(x)) / 20); write(CAST / f"{k}.wav", x); print(k, round(len(x) / SR, 3))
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
    def popsnd(t0, fq, amp=0.06):
        t = np.arange(int(0.18 * SR)) / SR; put(sfx, t0, np.sin(2 * np.pi * (fq + 500 * np.exp(-t * 40)) * t) * np.exp(-t * 22) * amp)
    for cd in CARDS:
        t_on, _ = card_times(cd); popsnd(t_on, 700); popsnd(t_on + 0.15, 780)
    te = BY["end"]["t0"]; popsnd(te + 0.3, 620); popsnd(te + 0.6, 760)
    a, b = int(BY["intro"]["t0"] * SR), int(BY["end"]["t0"] * SR); r = np.arange(n)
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
