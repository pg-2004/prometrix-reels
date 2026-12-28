"""Builds the Konkan "Solar Khabar" picture locally: the presenter take (Omni) at 30 fps with the news graphics baked in
(top tag, picture box, headline bar, subtitle band, scrolling ticker) and her voice + whooshes as sound.
The words that may change (headlines, subtitles, fine print) are CAST texts, added by tl.py; the logo pill is a CAST overlay.
  python pic.py take                  -> out/take_full.mp4 (the cut presenter take, 30 fps, with sound)
  python pic.py still <t> [t...]      -> qc/still_<t>.jpg
  python pic.py render <end> <name>   -> out/<name>.mp4 (1080x1920, 30 fps, AAC)"""
import subprocess, sys, wave
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from cast_paths import FFMPEG as FF, BACKEND
HERE = Path(__file__).parent; OUT = HERE / "out"; QC = HERE / "qc"; OUT.mkdir(exist_ok=True); QC.mkdir(exist_ok=True)
FONTS = str(BACKEND.parent / "src/assets/fonts") + "/"
SANS = FONTS + "Poppins-SemiBold.ttf"; HEAVY = FONTS + "Biryani-Black.ttf"
W, H, FPS = 1080, 1920, 30
GREEN, CLAY, SAND, INK, NAVY = (14, 59, 46), (192, 82, 47), (245, 240, 228), (21, 32, 28), (9, 26, 20)

# The take, cut from two Omni sources (speech spans in source time, from silencedetect):
#   ext2 = clip1 + 2 extends, 29.03 s: L1 0.66-3.70, L2 4.29-7.06, L3 7.54-9.80, B1 10.28-13.24, B2 13.80-16.51,
#          service 17.29-19.85, subsidy 20.42-24.54, EMI 25.19-27.51 (she says "EMI" twice: 25.92-26.42 is cut out)
#   clipC (fresh clip from fAnchor2), 6.04 s: "Toh der kis baat ki?" 0.70-1.80, "Aaj hi apni chhat pe solar lagwaiye!" 2.46-4.67
# (source, in, out, zoom). Every cut changes the framing, so it reads as a camera change.
SEGS = [("ext2", 0.40, 20.30, 1.0), ("ext2", 20.30, 25.92, 1.12), ("ext2", 26.42, 27.80, 1.0), ("clipC", 0.45, 5.00, 1.12)]
TAKE_END = round(sum(b - a for _, a, b, _ in SEGS), 3)          # 31.45
END_IN = TAKE_END; REEL_END = round(END_IN + 3.6, 2)             # end card
BTN_AT = END_IN + 0.7
TAKE = OUT / "take_full.mp4"; OFF = 0.0
# Picture box: (reel start, image or card). Each one pops in with a whoosh.
BOX = [(0.15, "pBill"), (3.55, "pAppl"), (6.85, "pRoof"), (9.75, "pBen1"), (13.30, "pHeater"), (16.75, "pClean"),
       (19.95, "c50"), (24.70, "c999"), (26.95, "cCall")]
BOX_XY, BOX_W, BOX_H = (588, 238), 452, 339            # 4:3, top right, clear of her head and her raised hand
BAR_IN = 0.20                                            # the headline bar wipes in
TICKER = ("Clean power from your own roof   •   GEDA-empanelled vendor for rooftop solar   •   Govt subsidy: Konkan handles the "
          "paperwork   •   EMI from ₹999/month*   •   Service even for systems we didn't install   •   Call +91 77092 63457   •   "
          "Some scenes made with AI   •   ")
TICK_SPEED = 150                                         # px per second

# layout (px): headline bar, subtitle band, ticker
BAR_Y0, BAR_Y1 = 1398, 1512
BAND_Y1 = 1792
TICK_Y0, TICK_Y1 = 1792, 1866
WM_TAB = 146                                             # the ticker stops short of the corner where the watermark sits


def font(f, size): return ImageFont.truetype(f, size)


def rounded(size, r, fill):
    m = Image.new("L", size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, size[0] - 1, size[1] - 1], r, fill=255)
    im = Image.new("RGBA", size, fill + (255,)); im.putalpha(m); return im


CARDS = {"c50": ("50%", "subsidy* for homes"), "c999": ("₹999", "a month* · EMI"), "cCall": ("+91 77092 63457", "call for a solar quote")}


def card_src(key):
    big, small = CARDS[key]; im = Image.new("RGB", (1024, 768), SAND); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 1024, 26], fill=GREEN)
    size = 300 if len(big) <= 4 else 118
    d.text((512, 360 if len(big) <= 4 else 330), big, font=font(HEAVY, size), fill=CLAY, anchor="mm")
    d.text((512, 610 if len(big) <= 4 else 500), small, font=font(SANS, 84), fill=GREEN, anchor="mm")
    return im


def box_img(key):
    if key in CARDS: im = card_src(key)
    else: im = Image.open(HERE / f"{key}.png").convert("RGB")
    w, h = im.size; ch = int(w * 3 / 4)
    im = im.crop((0, (h - ch) // 2, w, (h - ch) // 2 + ch)).resize((BOX_W - 16, BOX_H - 16), Image.LANCZOS)
    frame = rounded((BOX_W, BOX_H), 18, (255, 255, 255))
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, im.size[0] - 1, im.size[1] - 1], 12, fill=255)
    frame.paste(im, (8, 8), m); return frame


BOXES = {k: box_img(k) for _, k in BOX}
SHADOW = Image.new("RGBA", (BOX_W + 60, BOX_H + 60), (0, 0, 0, 0))
ImageDraw.Draw(SHADOW).rounded_rectangle([30, 36, BOX_W + 30, BOX_H + 36], 18, fill=(0, 0, 0, 110))
SHADOW = SHADOW.filter(ImageFilter.GaussianBlur(14))


def static_layer():
    """Bottom block (headline bar is animated separately), subtitle band and ticker frame."""
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    # subtitle band under the bar: deep green-black, slightly see-through at the top edge
    d.rectangle([0, BAR_Y1, W, BAND_Y1], fill=NAVY + (236,))
    # ticker: sand strip with a clay label
    d.rectangle([0, TICK_Y0, W, TICK_Y1], fill=SAND + (255,))
    d.rectangle([0, TICK_Y1, W, H], fill=NAVY + (255,))
    d.rectangle([W - WM_TAB, TICK_Y0, W, H], fill=SAND + (255,))   # a sand tab in the corner for the Prometrix P watermark
    return L


STATIC = static_layer()
TAG = None


def tag_img():
    f = font(HEAVY, 34); txt = "SOLAR KHABAR"; tw = int(f.getlength(txt))
    im = Image.new("RGBA", (tw + 64, 74), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, tw + 63, 73], 12, fill=CLAY + (255,))
    d.ellipse([18, 29, 34, 45], fill=SAND + (255,))
    d.text((44, 37), txt, font=f, fill=SAND, anchor="lm"); return im


TAG = tag_img()
TICK_F = font(SANS, 34)
LABEL = "KHABAR"
LABEL_W = int(font(HEAVY, 30).getlength(LABEL)) + 44
TICK_W = int(TICK_F.getlength(TICKER))
TICK_STRIP = Image.new("RGBA", (TICK_W * 2, TICK_Y1 - TICK_Y0), (0, 0, 0, 0))
for k in range(2): ImageDraw.Draw(TICK_STRIP).text((k * TICK_W, (TICK_Y1 - TICK_Y0) // 2 + 1), TICKER, font=TICK_F, fill=GREEN, anchor="lm")


def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3


def overlay(t):
    L = STATIC.copy(); d = ImageDraw.Draw(L)
    # headline bar: palm green with a clay tab, wipes in from the left
    p = ease((t - BAR_IN) / 0.35); xw = int(W * p)
    if xw > 0:
        d.rectangle([0, BAR_Y0, xw, BAR_Y1], fill=GREEN + (255,)); d.rectangle([0, BAR_Y0, min(xw, 26), BAR_Y1], fill=CLAY + (255,))
        d.rectangle([0, BAR_Y0, xw, BAR_Y0 + 5], fill=CLAY + (255,))
    # ticker text, then its label on top
    sx = int((t * TICK_SPEED) % TICK_W)                  # how far the strip has scrolled
    L.alpha_composite(TICK_STRIP, (LABEL_W + 14, TICK_Y0), (sx, 0, sx + W - LABEL_W - 14 - WM_TAB, TICK_Y1 - TICK_Y0))
    d.rectangle([0, TICK_Y0, LABEL_W, TICK_Y1], fill=CLAY + (255,))
    d.text((LABEL_W // 2, (TICK_Y0 + TICK_Y1) // 2 + 1), LABEL, font=font(HEAVY, 30), fill=SAND, anchor="mm")
    # top tag
    L.alpha_composite(TAG, (40, 52))
    # picture box: the current image pops in (scale 0.9 -> 1, fade) for 0.25 s
    cur = [b for b in BOX if b[0] <= t]
    if cur:
        t0, key = cur[-1]; q = ease((t - t0) / 0.25); sc = 0.9 + 0.1 * q
        bw, bh = int(BOX_W * sc), int(BOX_H * sc); bx = BOX_XY[0] + (BOX_W - bw) // 2; by = BOX_XY[1] + (BOX_H - bh) // 2
        sh = SHADOW.resize((int(SHADOW.width * sc), int(SHADOW.height * sc))); sh.putalpha(sh.getchannel("A").point(lambda a: int(a * q)))
        L.alpha_composite(sh, (bx - int(30 * sc), by - int(30 * sc)))
        bi = BOXES[key].resize((bw, bh), Image.LANCZOS); bi.putalpha(bi.getchannel("A").point(lambda a: int(a * q)))
        L.alpha_composite(bi, (bx, by))
    return L


LOGO = Image.open(HERE / "brand" / "konkan_full_logo.png").convert("RGBA")


def endcard_bg():
    im = Image.new("RGBA", (W, H), SAND + (255,)); d = ImageDraw.Draw(im)
    lw = 860; lg = LOGO.resize((lw, int(LOGO.height * lw / LOGO.width)), Image.LANCZOS); im.alpha_composite(lg, ((W - lw) // 2, 150))
    ph = Image.open(HERE / "pRoof.png").convert("RGB"); pw, phh = 880, 560
    s = max(pw / ph.width, phh / ph.height); ph = ph.resize((int(ph.width * s), int(ph.height * s)), Image.LANCZOS)
    ph = ph.crop(((ph.width - pw) // 2, (ph.height - phh) // 2, (ph.width - pw) // 2 + pw, (ph.height - phh) // 2 + phh))
    m = Image.new("L", (pw, phh), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, pw - 1, phh - 1], 28, fill=255)
    im.alpha_composite(SHADOW.resize((pw + 60, phh + 60)), ((W - pw) // 2 - 30, 430 - 24))
    im.paste(ph, ((W - pw) // 2, 430), m)
    d.rectangle([0, H - 26, W, H], fill=GREEN + (255,)); return im


ENDBG = endcard_bg()
BTN = rounded((900, 190), 95, GREEN)


def endcard(t):
    im = ENDBG.copy(); q = ease((t - BTN_AT) / 0.3)
    if q > 0:
        sc = 0.85 + 0.15 * q; b = BTN.resize((int(900 * sc), int(190 * sc))); b.putalpha(b.getchannel("A").point(lambda a: int(a * q)))
        im.alpha_composite(b, ((W - b.width) // 2, int(0.83 * H) - b.height // 2))
    k = ease((t - END_IN) / 0.25)                       # quick fade up from the last studio frame
    return im, k


def frames(end):
    """Yields 1080x1920 RGB arrays of the take from reel time 0, 30 fps (end frame cloned if the take runs out)."""
    n = int(round(end * FPS))
    p = subprocess.Popen([FF, "-v", "error", "-ss", f"{OFF:.3f}", "-i", str(TAKE), "-vf",
                          f"tpad=stop_mode=clone:stop_duration=6,fps={FPS},scale={W}:{H}:flags=lanczos", "-frames:v", str(n),
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    for i in range(n):
        buf = p.stdout.read(W * H * 3)
        yield i / FPS, Image.frombytes("RGB", (W, H), buf)
    p.stdout.close(); p.wait()


def compose(t, im):
    im = im.convert("RGBA"); im.alpha_composite(overlay(t))
    if t >= END_IN:
        ec, k = endcard(t); im = Image.blend(im, ec, k) if k < 1 else ec
    return im.convert("RGB")


def frame_at(t):
    raw = subprocess.run([FF, "-v", "error", "-ss", f"{OFF + min(t, TAKE_END - 0.05):.3f}", "-i", str(TAKE), "-frames:v", "1",
                          "-vf", f"scale={W}:{H}:flags=lanczos", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    return compose(t, Image.frombytes("RGB", (W, H), raw))


def build_take():
    """Cuts SEGS into one 1080x1920 30 fps clip with sound (punch-ins as centred crops, anchored 30% from the top)."""
    src = {"ext2": OUT / "ext2.mp4", "clipC": OUT / "clipC.mp4"}; ins, fc, cat = [], [], ""
    for i, (k, a, b, z) in enumerate(SEGS):
        ins += ["-i", str(src[k])]; cw, ch = round(720 / z / 2) * 2, round(1280 / z / 2) * 2
        cx, cy = (720 - cw) // 2, int(0.30 * 1280 - 0.30 * ch)
        fc.append(f"[{i}:v]trim={a}:{b},setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration=0.3,crop={cw}:{ch}:{cx}:{cy},"
                  f"scale={W}:{H}:flags=lanczos,fps={FPS},trim=0:{b - a:.3f},setpts=PTS-STARTPTS,setsar=1[v{i}]")
        fc.append(f"[{i}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000,afade=t=in:d=0.015,afade=t=out:st={b - a - 0.015:.3f}:d=0.015[a{i}]")
        cat += f"[v{i}][a{i}]"
    fc.append(f"{cat}concat=n={len(SEGS)}:v=1:a=1[v][a]")
    subprocess.run([FF, "-v", "error", "-y", *ins, "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]",
                    "-c:v", "libx264", "-preset", "slow", "-crf", "12", "-pix_fmt", "yuv420p", "-c:a", "pcm_s16le", str(OUT / "take_full.mov")], check=True)
    subprocess.run([FF, "-v", "error", "-y", "-i", str(OUT / "take_full.mov"), "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", str(TAKE)], check=True)
    print("take", TAKE)


def whoosh_wav(end, path):
    """Soft swoosh at each picture-box change: band-passed noise with a quick swell."""
    sr = 48000; n = int(end * sr); a = np.zeros(n, np.float32); rng = np.random.default_rng(7)
    for t0 in [b[0] for b in BOX] + [END_IN]:
        L = int(0.35 * sr); s0 = int(max(0, t0 - 0.08) * sr); x = rng.standard_normal(L).astype(np.float32)
        k = np.ones(24) / 24; x = np.convolve(x, k, "same") - np.convolve(x, np.ones(200) / 200, "same")
        env = np.sin(np.linspace(0, np.pi, L)) ** 2; seg = x * env * 0.10
        a[s0:s0 + L] += seg[:max(0, min(L, n - s0))]
    if BTN_AT < end:                                     # a soft two-note ding as the button lands
        s0 = int(BTN_AT * sr); tt = np.arange(int(0.9 * sr)) / sr
        ding = 0.12 * np.exp(-tt * 5) * (np.sin(2 * np.pi * 1318.5 * tt) + 0.6 * np.sin(2 * np.pi * 1975.5 * tt) * (tt > 0.09))
        a[s0:s0 + len(ding)] += ding[:max(0, n - s0)]
    pcm = (np.clip(a, -1, 1) * 32767).astype(np.int16)
    with wave.open(str(path), "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(pcm.tobytes())


def render(end, name):
    n = int(round(end * FPS))
    ff = subprocess.Popen([FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-framerate", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "slow", "-crf", "15", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
                           str(OUT / f"{name}_v.mp4")], stdin=subprocess.PIPE)
    for t, im in frames(end):
        ff.stdin.write(compose(t, im).tobytes())
    ff.stdin.close(); ff.wait()
    whoosh_wav(end, OUT / f"{name}_whoosh.wav")
    # her voice: the take's sound from OFF, levelled; whooshes under it
    fc = (f"[1:a]atrim={OFF}:{OFF + end},asetpts=PTS-STARTPTS,highpass=f=70,loudnorm=I=-15:TP=-2:LRA=9,aresample=48000,"
          f"apad=whole_dur={end}[v];[2:a]volume=1.0[w];[v][w]amix=inputs=2:normalize=0,atrim=0:{end}[m]")
    subprocess.run([FF, "-v", "error", "-y", "-i", str(OUT / f"{name}_v.mp4"), "-i", str(TAKE), "-i", str(OUT / f"{name}_whoosh.wav"),
                    "-filter_complex", fc, "-map", "0:v", "-map", "[m]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                    str(OUT / f"{name}.mp4")], check=True)
    print("wrote", OUT / f"{name}.mp4", n, "frames")


if __name__ == "__main__":
    if sys.argv[1] == "take": build_take()
    elif sys.argv[1] == "still":
        for t in map(float, sys.argv[2:]): frame_at(t).save(QC / f"still_{t:05.2f}.jpg", quality=90)
    else: render(float(sys.argv[2]), sys.argv[3])
