"""Opening sample of the TCT "Patients ke sawaal" reel: the hook (paper) + question 1 up to Tara's first answer line.
The picture carries only what CAST can't draw (hook icons, Tara's badge, the question card on the clinic wall);
the TCT logo, subtitles and the "animated character" label are CAST items (tl.py).
  python sample.py pic             -> out/pic_sample.mp4 (1080x1920, 30 fps, no sound)
  python sample.py still <t> ...   -> qc/s_<t>.png
  python sample.py audio <smiley>  -> out/cast/v_hook_<smiley>.wav, v_q1a_<smiley>.wav, bed_sample.wav  (smiley: bholu | kiran)"""
import json, subprocess, sys, wave
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from cast_paths import FFMPEG
import pic_hook as ph

HERE = Path(__file__).parent; OUT = HERE / "out"; CAST = OUT / "cast"; QC = HERE / "qc"
W, H, FPS = 1080, 1920, 30
INK, TEAL, RED, CORAL = ph.INK, ph.TEAL, ph.RED, ph.CORAL
font = ph.font
WORDS = json.loads((OUT / "words.json").read_text(encoding="utf-8"))

# sections: head/tail in 24 fps source frames (multiples of 4 so they land on 30 fps frames)
SECS = [dict(key="hook", src=OUT / "hook.mp4", head=0, tail=192), dict(key="q1a", src=OUT / "q1a.mp4", head=4, tail=160)]
f = 0
for s in SECS:
    s["n"] = (s["tail"] - s["head"]) * 5 // 4; s["at"] = f; s["t0"] = f / FPS; s["off"] = s["head"] / 24; f += s["n"]
TOTAL = f; BY = {s["key"]: s for s in SECS}


def at(key, local): s = BY[key]; return s["t0"] + local - s["off"]
def word(key, i): return at(key, WORDS[key][i][1])


# ---- drawn icons (600 px tiles, scaled down) ----
def icon_tooth(q=True, drop=False):
    im = Image.new("RGBA", (600, 600), (0, 0, 0, 0)); d = ImageDraw.Draw(im); lw = 12
    for pts in ([(172, 290), (290, 290), (268, 440), (208, 448)], [(310, 290), (428, 290), (392, 448), (332, 440)]):
        d.polygon(pts, fill=(255, 255, 255), outline=INK, width=lw)
    d.ellipse((205, 418, 272, 470), fill=(255, 255, 255), outline=INK, width=lw); d.ellipse((328, 418, 395, 470), fill=(255, 255, 255), outline=INK, width=lw)
    d.rounded_rectangle((145, 90, 455, 355), 110, fill=(255, 255, 255), outline=INK, width=lw)
    d.rectangle((190, 330, 410, 352), fill=(255, 255, 255))                       # hide the crown's bottom line between the roots
    d.arc((255, 150, 345, 215), 200, 340, fill=INK, width=9)                       # the dip on top
    d.ellipse((205, 175, 245, 205), fill=(230, 240, 245))                          # shine
    if drop:
        d.polygon([(500, 330), (468, 400), (532, 400)], fill=RED); d.ellipse((466, 372, 534, 440), fill=RED)
    if q: ph.qmark(d, 485, 150)
    return im


def icon_eye(q=True):
    im = Image.new("RGBA", (600, 600), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.chord((70, 160, 530, 560), 200, 340, fill=(255, 255, 255), outline=INK, width=12)   # upper lid
    d.chord((70, 40, 530, 440), 20, 160, fill=(255, 255, 255), outline=INK, width=12)     # lower lid
    d.rectangle((95, 238, 505, 362), fill=(255, 255, 255))
    d.line((92, 300, 160, 250), fill=INK, width=12); d.line((92, 300, 160, 350), fill=INK, width=12)
    d.line((508, 300, 440, 250), fill=INK, width=12); d.line((508, 300, 440, 350), fill=INK, width=12)
    d.ellipse((215, 215, 385, 385), fill=TEAL, outline=INK, width=8); d.ellipse((262, 262, 338, 338), fill=INK)
    d.ellipse((300, 245, 335, 280), fill=(255, 255, 255))
    for x0, y0, x1, y1 in ((180, 205, 160, 160), (240, 185, 230, 135), (300, 180, 300, 128), (360, 185, 370, 135), (420, 205, 440, 160)):
        d.line((x0, y0, x1, y1), fill=INK, width=10)
    if q: ph.qmark(d, 485, 120)
    return im


def pill(text, col=TEAL):
    f_ = font("arialbd.ttf", 34); tw = int(f_.getlength(text)); im = Image.new("RGBA", (tw + 64, 66), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, tw + 63, 65), 33, fill=col); d.text(((tw + 64) / 2, 34), text, font=f_, fill=(255, 255, 255), anchor="mm")
    return im


def qtext(lines):
    f_ = font("georgiab.ttf", 58); lh = 70; tw = max(int(f_.getlength(l)) for l in lines)
    im = Image.new("RGBA", (tw + 20, lh * len(lines) + 10), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for k, l in enumerate(lines): d.text(((tw + 20) / 2, 5 + lh * k + lh / 2), l, font=f_, fill=INK, anchor="mm")
    return im


HOOK_ICONS = [(icon_tooth().resize((330, 330), Image.LANCZOS), (0.31, 0.27), 0), (icon_eye().resize((330, 330), Image.LANCZOS), (0.69, 0.27), 2)]
TARA = ph.tara_badge().resize((330, 330), Image.LANCZOS)
CX = 0.82                                                                    # the clinic wall's empty right side
Q1 = dict(pill=pill("SAWAAL 1"), icon=icon_tooth(False, True).resize((270, 270), Image.LANCZOS),
          text=qtext(["Masoodon", "se khoon?"]))


def overlay(t):
    c = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    if t < BY["q1a"]["t0"]:
        out = 1 - ph.ease_in(t, word("hook", 10) - 0.1, 0.25)                 # icons leave on "Chalo"
        for k, (img, (x, y), wi) in enumerate(HOOK_ICONS):
            t0 = word("hook", wi); bob = 0.004 * np.sin(2 * np.pi * 0.7 * (t - t0) + k)
            ph.place(c, img, x, y + (bob if t > t0 + 0.3 else 0), ph.pop(t, t0), ph.ease_in(t, t0, 0.12) * out)
        tt = word("hook", 16)                                                 # "Doctor"
        ph.place(c, TARA, 0.5, 0.29, ph.pop(t, tt), ph.ease_in(t, tt, 0.12))
    else:
        t0 = word("q1a", 0) - 0.1
        ph.place(c, Q1["pill"], CX, 0.085, ph.pop(t, t0), ph.ease_in(t, t0, 0.12))
        ph.place(c, Q1["icon"], CX, 0.17, ph.pop(t, t0 + 0.15), ph.ease_in(t, t0 + 0.15, 0.12))
        ph.place(c, Q1["text"], CX, 0.27, 1.0, ph.ease_in(t, word("q1a", 3) - 0.05, 0.25))   # on "masoodon"
    return c


def decode(s):
    vf = f"trim=start_frame={s['head']}:end_frame={s['tail']},setpts=PTS-STARTPTS,fps={FPS},scale={W}:{H}:flags=lanczos,format=rgb24"
    p = subprocess.Popen([FFMPEG, "-v", "error", "-i", str(s["src"]), "-vf", vf, "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
    fr = []
    while True:
        b = p.stdout.read(W * H * 3)
        if len(b) < W * H * 3: break
        fr.append(np.frombuffer(b, np.uint8).reshape(H, W, 3))
    p.wait()
    while len(fr) < s["n"]: fr.append(fr[-1])
    return fr[: s["n"]]


def pic():
    enc = subprocess.Popen([FFMPEG, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                            "-c:v", "libx264", "-preset", "medium", "-crf", "14", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
                            str(OUT / "pic_sample.mp4")], stdin=subprocess.PIPE)
    for s in SECS:
        for i, fr in enumerate(decode(s)):
            im = Image.fromarray(fr).convert("RGBA"); im.alpha_composite(overlay((s["at"] + i) / FPS)); enc.stdin.write(im.convert("RGB").tobytes())
    enc.stdin.close(); enc.wait(); print("pic", TOTAL, "frames", round(TOTAL / FPS, 3), "s")


def still(t):
    s = [s for s in SECS if s["t0"] <= t][-1]; src_t = s["off"] + t - s["t0"]
    raw = subprocess.run([FFMPEG, "-v", "error", "-ss", f"{src_t:.3f}", "-i", str(s["src"]), "-frames:v", "1", "-vf", f"scale={W}:{H}",
                          "-f", "rawvideo", "-pix_fmt", "rgba", "-"], capture_output=True, check=True).stdout
    im = Image.frombytes("RGBA", (W, H), raw); im.alpha_composite(overlay(t)); im.convert("RGB").save(QC / f"s_{t}.png")


# ---- sound ----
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


def join(a, b, cut, n):
    """a up to `cut` s, then b, 20 ms crossfade; both are the same clip's speech in two voices (same timing)"""
    a = np.pad(a, (0, max(0, n - len(a))))[:n]; b = np.pad(b, (0, max(0, n - len(b))))[:n]
    i = int(cut * SR); x = int(0.02 * SR); f_ = np.linspace(0, 1, x); out = np.concatenate([a[:i], b[i:]])
    out[i - x // 2:i + x // 2] = a[i - x // 2:i + x // 2] * (1 - f_) + b[i - x // 2:i + x // 2] * f_
    return out


VOICE_LUFS = -15.0


def audio(smiley):
    CAST.mkdir(parents=True, exist_ok=True); vo = OUT / "vo"
    h = BY["hook"]; n = int(h["tail"] / 24 * SR)
    v = {"hook": join(load(vo / "hook_teddy_1.mp3"), load(vo / f"hook_{smiley}_1.mp3"), 3.95, n)}       # Blinky | Smiley
    q = BY["q1a"]; n = int(q["tail"] / 24 * SR)
    x = join(load(vo / f"q1a_{smiley}_1.mp3"), load(vo / "q1a_kanika_1.mp3"), 4.4, n)                    # Smiley | Tara
    v["q1a"] = x[int(q["off"] * SR):]
    for k, x in v.items():
        x = x * 10 ** ((VOICE_LUFS - lufs(x)) / 20); write(CAST / f"v_{k}_{smiley}.wav", x); print(k, smiley, round(len(x) / SR, 3))
    # bed: soft plucks (F major) + a pop on each drawn item
    n = int(TOTAL / FPS * SR); bed = np.zeros(n); semi = lambda s: 261.63 * 2 ** (s / 12); beat = 60 / 98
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
    pop(word("hook", 0), 620); pop(word("hook", 2), 760); pop(word("hook", 16), 680)
    t0 = word("q1a", 0) - 0.1; pop(t0, 700); pop(t0 + 0.15, 780)
    r = np.arange(n); bed *= np.minimum(1, np.minimum(r / (0.02 * SR), (n - r) / (0.8 * SR)))
    bed = bed * 10 ** ((-31 - lufs(bed)) / 20) + sfx
    write(CAST / "bed_sample.wav", bed); print("bed", round(n / SR, 3))


if __name__ == "__main__":
    c = sys.argv[1]
    if c == "pic": pic()
    elif c == "still":
        for t in sys.argv[2:]: still(float(t))
    elif c == "audio": audio(sys.argv[2])
    elif c == "layout":
        for s in SECS: print(s["key"], round(s["t0"], 3), s["n"], round(s["off"], 3))
        print("TOTAL", TOTAL, TOTAL / FPS)
