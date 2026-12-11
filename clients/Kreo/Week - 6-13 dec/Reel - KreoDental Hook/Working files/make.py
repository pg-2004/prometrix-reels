"""KreoDental hook 1 "Gloves on.": everything drawn in code (no paid generation).
  python make.py montage   -> out/montage.mp4  four stills cut on George's words, each with a slow push-in (24 fps)
  python make.py wave      -> out/wave.mp4     paper card, turquoise bars driven by the "What if..." take (24 fps)
  python make.py cards     -> brand/endcard.png, brand/button.png, brand/logo_corner.png
  python make.py bed       -> out/bed.wav      ticking tension under the problem, warm chord from "What if", chime on the end card
Times are reel seconds and must match tl.py (T)."""
import subprocess, sys, wave
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).parent; OUT = HERE / "out"; BR = HERE / "brand"
FF = "d:/My Agent/CAST/backend/venv/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v7.1.exe"
FONTS = Path("d:/My Agent/CAST/src/assets/fonts")
W, H = 1080, 1920
PAPER = (246, 247, 245); NAVY = (15, 43, 61); TURQ = (77, 198, 226); INK = (13, 31, 38)
SR = 44100

# Reel timing (seconds). Shots: s1 0-3.5, s2 3.5-7.167, montage 7.167-11.833, wave 11.833-14.833, end 14.833-19.333
T = {"s2": 3.5, "mont": 7.1667, "wave": 11.8333, "end": 14.8333, "stop": 19.3333,
     "l1": 0.30, "l2": 3.80, "l3": 7.30, "l4": 12.10, "l5": 15.10}
MONT = [("m1", 37), ("m2", 25), ("m3", 29), ("m4", 24)]          # 24 fps frames: 112 used (4.667 s) + 3 spare, cuts just before each word
WAVE_FRAMES = 75                                                    # 3.0 s at 24 fps used + 3 spare


def ff_pipe(frames, path, fps=24):
    p = subprocess.Popen([FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(fps), "-i", "-",
                          "-c:v", "libx264", "-crf", "14", "-preset", "slow", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(path)],
                         stdin=subprocess.PIPE)
    n = 0
    for f in frames: p.stdin.write(np.asarray(f.convert("RGB")).tobytes()); n += 1
    p.stdin.close(); p.wait(); print(path.name, n, "frames")


def fit916(im):
    """centre crop to 9:16"""
    w, h = im.size; cw = round(h * 9 / 16)
    if cw <= w: return im.crop(((w - cw) // 2, 0, (w - cw) // 2 + cw, h))
    ch = round(w * 16 / 9); return im.crop((0, (h - ch) // 2, w, (h - ch) // 2 + ch))


def montage():
    def frames():
        for key, n in MONT:
            src = fit916(Image.open(HERE / f"{key}.png").convert("RGB")); sw, sh = src.size
            for i in range(n):
                z = 1.0 + 0.07 * (i / max(1, n - 1)) ** 0.8          # slow push-in, eased
                cw, ch = sw / z, sh / z; x0, y0 = (sw - cw) / 2, (sh - ch) / 2
                yield src.resize((W, H), Image.LANCZOS, box=(x0, y0, x0 + cw, y0 + ch))
    ff_pipe(frames(), OUT / "montage.mp4")


def load_mono(path):
    raw = subprocess.run([FF, "-v", "error", "-i", str(path), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()


def wave_card():
    vo = load_mono(OUT / "vo" / "george_l4_1.mp3"); off = T["l4"] - T["wave"]
    nb = 31; rng = np.random.default_rng(7); shape = np.exp(-((np.arange(nb) - nb // 2) / (nb / 3.2)) ** 2)
    jitter = rng.uniform(0.55, 1.0, nb); lvl = 0.0
    def frames():
        nonlocal lvl
        for i in range(WAVE_FRAMES):
            t = i / 24 - off; a = int(max(0, t) * SR); seg = vo[a:a + SR // 24] if t >= 0 else np.zeros(1)
            target = min(1.0, float(np.sqrt((seg ** 2).mean())) * 12) if len(seg) else 0.0
            lvl = lvl + (target - lvl) * (0.6 if target > lvl else 0.25)
            im = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(im)
            bw, gap = 16, 12; total = nb * bw + (nb - 1) * gap; x = (W - total) // 2; cy = int(H * 0.40)
            for b in range(nb):
                idle = 0.06 + 0.03 * np.sin(i * 0.35 + b * 0.7)
                hh = (idle + lvl * shape[b] * (0.55 + 0.45 * np.sin(i * 0.9 + b * 1.7) ** 2) * jitter[b]) * 600
                hh = max(bw, hh)
                d.rounded_rectangle([x, cy - hh / 2, x + bw, cy + hh / 2], radius=bw // 2, fill=TURQ)
                x += bw + gap
            yield im
    ff_pipe(frames(), OUT / "wave.mp4")


def cards():
    logo = Image.open(BR / "KreoHealth_logo_redrawn.png").convert("RGBA")
    # end card background: paper with the logo big and centred (texts and button are editor items)
    bg = Image.new("RGBA", (W, H), PAPER + (255,)); lw = int(W * 0.70); lg = logo.resize((lw, round(logo.height * lw / logo.width)), Image.LANCZOS)
    bg.alpha_composite(lg, ((W - lw) // 2, int(H * 0.33) - lg.height // 2)); bg.convert("RGB").save(BR / "endcard.png")
    # CTA button: turquoise pill, navy Poppins text
    f = ImageFont.truetype(str(FONTS / "Poppins-SemiBold.ttf"), 54); text = "Ask for a 2-minute demo"
    tw = f.getbbox(text)[2]; bw, bh = tw + 2 * 64, 128; pad = 30
    btn = Image.new("RGBA", (bw + 2 * pad, bh + 2 * pad), (0, 0, 0, 0))
    sh = Image.new("RGBA", btn.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle([pad, pad + 8, pad + bw, pad + bh + 8], radius=bh // 2, fill=(15, 43, 61, 70))
    btn.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    d = ImageDraw.Draw(btn); d.rounded_rectangle([pad, pad, pad + bw, pad + bh], radius=bh // 2, fill=TURQ + (255,))
    d.text((pad + bw / 2, pad + bh / 2), text, font=f, fill=NAVY, anchor="mm"); btn.save(BR / "button.png"); print("button", btn.size)
    # corner logo with a soft white halo so the navy wordmark reads on any part of the footage
    m = 40; cl = Image.new("RGBA", (logo.width + 2 * m, logo.height + 2 * m), (0, 0, 0, 0))
    halo = Image.new("RGBA", cl.size, (255, 255, 255, 0)); a = Image.new("L", cl.size, 0); a.paste(logo.getchannel("A"), (m, m))
    halo.putalpha(a.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(14)).point(lambda v: int(v * 0.55)))
    cl.alpha_composite(halo); cl.alpha_composite(logo, (m, m)); cl.save(BR / "logo_corner.png"); print("logo_corner", cl.size)


def bed():
    n = int(T["stop"] * SR); t = np.arange(n) / SR; out = np.zeros(n)
    def add(sig, at, g=1.0):
        a = int(at * SR); b = min(n, a + len(sig)); out[a:b] += sig[:b - a] * g
    def env(m, a, r):
        e = np.ones(m); a, r = int(a * SR), int(r * SR); e[:a] = np.linspace(0, 1, a); e[m - r:] *= np.linspace(1, 0, r); return e
    # 1. tension: a soft low drone (A + E, slowly breathing) and a quiet wooden tick twice a second, getting a touch faster
    pe = T["wave"]; m = int(pe * SR); tt = t[:m]
    drone = (np.sin(2 * np.pi * 55 * tt) + 0.6 * np.sin(2 * np.pi * 82.4 * tt) + 0.25 * np.sin(2 * np.pi * 110 * tt)) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.25 * tt) ** 2)
    out[:m] += drone * env(m, 1.2, 0.35) * 0.05 * (1 + 0.6 * tt / pe)
    k = 0.15
    while k < pe - 0.1:
        L = int(0.05 * SR); x = np.arange(L) / SR
        tick = (np.sin(2 * np.pi * 1900 * x) * 0.6 + np.sin(2 * np.pi * 1200 * x)) * np.exp(-x * 140)
        add(tick, k, 0.10 if int(k * 2) % 2 == 0 else 0.07); k += 0.5 if k < T["mont"] else 0.375
    # 2. release from "What if": a warm D major add9 pad
    a0 = T["wave"]; m2 = int((T["stop"] - a0) * SR); x = np.arange(m2) / SR
    pad = sum(np.sin(2 * np.pi * f * x + ph) * g for f, ph, g in [(146.8, 0, 1), (220, .7, .7), (293.7, 1.3, .6), (370, 2.1, .45), (329.6, .4, .35)])
    pad *= (1 + 0.15 * np.sin(2 * np.pi * 0.5 * x)); add(pad * env(m2, 0.9, 1.6) * 0.045, a0)
    # 3. end card: a soft two-note chime as the logo lands
    for f0, dt in [(880, 0.0), (1318.5, 0.12)]:
        L = int(1.6 * SR); x = np.arange(L) / SR; add((np.sin(2 * np.pi * f0 * x) + 0.3 * np.sin(2 * np.pi * 2 * f0 * x)) * np.exp(-x * 3.2), T["end"] + 0.05 + dt, 0.07)
    out = np.clip(out, -1, 1); st = np.stack([out, out], 1)
    with wave.open(str(OUT / "bed.wav"), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st * 32767).astype(np.int16).tobytes())
    print("bed.wav", round(n / SR, 3), "s, peak", round(float(np.abs(out).max()), 3))


if __name__ == "__main__":
    {"montage": montage, "wave": wave_card, "cards": cards, "bed": bed}[sys.argv[1]]()
