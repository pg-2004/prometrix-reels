"""TCT "Happy New Year 2027": picture and sound for the CAST timeline (tl.py).
  python build.py pic        -> out/cast/pic.mp4   (Omni clip 24 -> 30 fps, 1080x1920, + the drawn "Happy New Year / 2027" pop-in)
  python build.py audio      -> out/cast/voice.wav (Teddy for Blinky's lines, Bholu for Smiley's, joined in the pauses)
                                out/cast/bed.wav   (light festive plucks + a soft chime on the 2027 pop, ducked under the voices)
  python build.py still <t>  -> qc/still_<t>.png
Subtitles, the TCT logo, the end lines and the AI label are CAST items (tl.py), editable in the CAST editor.
Set CAST_BACKEND=d:/My Agent/CAST/backend on the owner's machine."""
import math, subprocess, sys, wave
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from cast_paths import FFMPEG

HERE = Path(__file__).parent; OUT = HERE / "out"; CAST = OUT / "cast"; QC = HERE / "qc"
CAST.mkdir(parents=True, exist_ok=True); QC.mkdir(exist_ok=True)
W, H, FPS, N = 1080, 1920, 30, 300          # 10.0 s
INK = (26, 26, 24); TEAL = (46, 125, 128)
SR = 48000

# voice spans in the Omni clip (s): Blinky 1.0-2.2, Smiley 3.5-5.9, Blinky 6.5-8.0; join points in the silences
CUT1, CUT2 = 2.9, 6.2
VOICE = {"teddy": OUT / "vo/teddy_1.mp3", "bholu": OUT / "vo/bholu_1.mp3"}   # bholu_2 said "muskura bhi rahiye": rejected
VOICE_DB = -13.0                              # speech RMS (dBFS) before the limiter
POP_T = 1.0                                   # "Happy New Year" + 2027 pop in as Blinky starts the line


def font(name, size):
    return ImageFont.truetype("C:/Windows/Fonts/" + name, size)


def ease_out_back(x, k=1.9):
    x = min(max(x, 0.0), 1.0); x -= 1
    return 1 + (k + 1) * x ** 3 + k * x ** 2


def title_layers():
    """The two graphic lines as RGBA sprites (drawn once)."""
    f1, f2 = font("times.ttf", 84), font("timesbd.ttf", 300)
    def sprite(txt, f, col, pad=30, shadow=True):
        bb = f.getbbox(txt); w, h = bb[2] - bb[0] + 2 * pad, bb[3] - bb[1] + 2 * pad
        im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        if shadow:
            sh = Image.new("RGBA", (w, h), (0, 0, 0, 0))
            ImageDraw.Draw(sh).text((pad - bb[0] + 5, pad - bb[1] + 9), txt, font=f, fill=(0, 0, 0, 70))
            im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(7)))
        ImageDraw.Draw(im).text((pad - bb[0], pad - bb[1]), txt, font=f, fill=col + (255,))
        return im
    return sprite("Happy New Year", f1, INK, shadow=False), sprite("2027", f2, TEAL)


HNY, YR = title_layers()
HNY_CY, YR_CY = 274, 442                      # centres (px) in the empty paper above the bunting


def place(frame, spr, cx, cy, scale, alpha):
    if alpha <= 0 or scale <= 0.01: return
    w, h = max(1, int(spr.width * scale)), max(1, int(spr.height * scale))
    s = spr.resize((w, h), Image.LANCZOS)
    if alpha < 1:
        a = s.getchannel("A").point(lambda v: int(v * alpha)); s.putalpha(a)
    frame.alpha_composite(s, (int(cx - w / 2), int(cy - h / 2)))


def overlay(frame, t):
    # "Happy New Year" slides down a little and fades in; 2027 pops (ease-out-back) 0.15 s later
    a = (t - POP_T) / 0.35
    if a > 0:
        k = min(a, 1.0); place(frame, HNY, W / 2, HNY_CY - 24 * (1 - k), 1.0, k)
    b = (t - POP_T - 0.15) / 0.5
    if b > 0:
        place(frame, YR, W / 2, YR_CY, 0.2 + 0.8 * ease_out_back(b), min(1.0, b * 3))


def frames():
    cmd = [FFMPEG, "-v", "error", "-i", str(OUT / "hny.mp4"), "-vf", f"fps={FPS},scale={W}:{H}:flags=lanczos",
           "-frames:v", str(N), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE)
    for i in range(N):
        buf = p.stdout.read(W * H * 3)
        if len(buf) < W * H * 3: raise SystemExit(f"clip ran out at frame {i}")
        yield i, Image.frombuffer("RGB", (W, H), buf).convert("RGBA")
    p.stdout.close(); p.wait()


def pic():
    enc = subprocess.Popen([FFMPEG, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                            "-c:v", "libx264", "-crf", "14", "-preset", "slow", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
                            str(CAST / "pic.mp4")], stdin=subprocess.PIPE)
    for i, fr in frames():
        overlay(fr, i / FPS); enc.stdin.write(fr.convert("RGB").tobytes())
    enc.stdin.close(); enc.wait(); print("pic.mp4", N, "frames")


def still(t):
    i = round(float(t) * FPS)
    for k, fr in frames():
        if k == i:
            overlay(fr, k / FPS); fr.convert("RGB").save(QC / f"still_{t}.png"); print("still", t); return


# ---------------- sound ----------------
def load(p):
    raw = subprocess.run([FFMPEG, "-v", "error", "-i", str(p), "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float64) / 32768


def save(p, a):
    a = np.clip(a, -1, 1); st = np.repeat((a * 32767).astype(np.int16)[:, None], 2, axis=1)
    with wave.open(str(p), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes())


def voice():
    te, bh = load(VOICE["teddy"]), load(VOICE["bholu"]); n = N * SR // FPS
    te, bh = np.pad(te, (0, max(0, n - len(te))))[:n], np.pad(bh, (0, max(0, n - len(bh))))[:n]
    t = np.arange(n) / SR; f = 0.02
    def ramp(x0): return np.clip((t - x0) / f + 0.5, 0, 1)
    m_b = ramp(CUT1) * (1 - ramp(CUT2))          # Bholu between the two cuts, Teddy outside
    v = te * (1 - m_b) + bh * m_b
    v *= 10 ** (VOICE_DB / 20) / (np.sqrt(np.mean(v[np.abs(v) > 0.02] ** 2)) + 1e-9)   # speech RMS target
    return limit(v, 10 ** (-2.6 / 20))   # headroom for the bed on top


def limit(a, ceil):
    """Peak limiter: 5 ms look-ahead gain envelope (instant attack, 80 ms release) so no sample passes ceil."""
    need = np.minimum(1.0, ceil / (np.abs(a) + 1e-9))
    la = int(0.005 * SR)
    # running minimum over the look-ahead window
    from numpy.lib.stride_tricks import sliding_window_view
    padded = np.pad(need, (0, la), constant_values=1.0); g = sliding_window_view(padded, la + 1).min(axis=1)
    rel = np.exp(-1 / (0.08 * SR)); out = np.empty_like(g); cur = 1.0
    for i, x in enumerate(g):
        cur = x if x < cur else x + (cur - x) * rel; out[i] = cur
    return a * np.minimum(out, need)


def pluck(freq, dur, amp):
    t = np.arange(int(dur * SR)) / SR
    env = np.exp(-t * 5.5) * np.minimum(1, t / 0.004)
    s = sum(a * np.sin(2 * np.pi * freq * k * t) for k, a in ((1, 1.0), (2, 0.35), (3, 0.12), (4, 0.05)))
    return amp * env * s


def bell(freq, dur, amp):
    t = np.arange(int(dur * SR)) / SR
    env = np.exp(-t * 2.2) * np.minimum(1, t / 0.002)
    return amp * env * (np.sin(2 * np.pi * freq * t) + 0.4 * np.sin(2 * np.pi * freq * 2.76 * t) + 0.2 * np.sin(2 * np.pi * freq * 5.4 * t))


def bed(v):
    n = len(v); out = np.zeros(n + SR * 2)
    def add(sig, at):
        i = int(at * SR); out[i:i + len(sig)] += sig[: len(out) - i]
    bpm = 116; beat = 60 / bpm; e = beat / 2
    prog = [(261.63, [261.63, 329.63, 392.0, 523.25]),     # C
            (196.0, [246.94, 293.66, 392.0, 493.88]),      # G
            (220.0, [261.63, 329.63, 440.0, 523.25]),      # Am
            (174.61, [261.63, 349.23, 440.0, 523.25])]     # F
    pat = [0, 2, 1, 3, 2, 1, 3, 2]
    t0, bar = 0.05, 0
    while t0 < 10.0:
        root, ch = prog[bar % 4]
        add(pluck(root / 2, 1.6, 0.30), t0); add(pluck(root / 2, 1.2, 0.18), t0 + 4 * e)
        for k, ix in enumerate(pat):
            add(pluck(ch[ix], 0.7, 0.16 if k % 2 == 0 else 0.11), t0 + k * e)
        t0 += 8 * e; bar += 1
    add(bell(1046.5, 2.0, 0.22), POP_T + 0.15); add(bell(1568.0, 2.0, 0.14), POP_T + 0.27)   # chime on the 2027 pop
    for k in range(5):                                                                        # soft sparkle as it lands
        add(bell(2093.0 * (1 + 0.12 * k), 0.6, 0.05), POP_T + 0.4 + k * 0.06)
    out = out[:n]
    # duck under the voices (smoothed envelope), fade out the last 0.9 s
    env = np.convolve(np.abs(v), np.ones(int(0.05 * SR)) / int(0.05 * SR), "same")
    duck = np.where(env > 0.01, 10 ** (-7 / 20), 1.0)
    duck = np.convolve(duck, np.ones(int(0.15 * SR)) / int(0.15 * SR), "same")
    t = np.arange(n) / SR
    out *= duck * np.clip((10.0 - t) / 0.9, 0, 1)
    out *= 10 ** (-27 / 20) / (np.sqrt(np.mean(out ** 2)) + 1e-9)           # bed ~ -27 dBFS RMS, well under the voice
    return out


def audio():
    v = voice(); b = bed(v)
    save(CAST / "voice.wav", v); save(CAST / "bed.wav", b); save(QC / "mix_preview.wav", v + b)
    print("voice.wav / bed.wav", len(v) / SR, "s; peak", round(20 * np.log10(np.max(np.abs(v + b))), 2), "dBFS")


if __name__ == "__main__":
    c = sys.argv[1]
    if c == "pic": pic()
    elif c == "audio": audio()
    elif c == "still": still(sys.argv[2])
