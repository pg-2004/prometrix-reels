"""Shots built frame by frame (no AI) for the Achievers Studio "Cooker Ki Seeti" reel.
  python make_local.py logo                  -> logo.png             website wordmark (mic + ACHIEVERS.STUDIO), transparent
  python make_local.py preview               -> out/qc/prev_*.png    key frames to check before rendering
  python make_local.py hook                  -> out/hook_ui.mp4      the Omni bedroom clip + recorder app on the phone + push/snap zoom
  python make_local.py poweron               -> out/poweron.mp4      the studio photo relit: dark -> two wall lamps -> softboxes
  python make_local.py viewfinder <rec_at>   -> out/viewfinder_<rec_at>.mp4   camera monitor view; REC starts at rec_at s
Shot-local timings are in the T_* tables; tl.py places the shots on the reel."""
import json, subprocess, sys, wave
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).parent; OUT = HERE / "out"; QC = OUT / "qc"; QC.mkdir(parents=True, exist_ok=True)
FF = "d:/My Agent/CAST/backend/venv/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v7.1.exe"
FPS, W, H = 30, 1080, 1920
ANTON = str(HERE / "fonts" / "Anton-Regular.ttf"); INTER = str(HERE / "fonts" / "Inter.ttf")
BLUE, BLUE_DK, YELLOW = (12, 63, 166), (6, 43, 115), (255, 201, 40)
RNG = np.random.default_rng(7)


def font(path, size, wght=None):
    f = ImageFont.truetype(path, size)
    if wght:
        try: f.set_variation_by_axes([14 if "Inter" in path else wght, wght] if "Inter" in path else [wght])
        except Exception: pass
    return f


def writer(path, fps=FPS):
    return subprocess.Popen([FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(fps), "-i", "-",
                             "-c:v", "libx264", "-crf", "14", "-preset", "slow", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(path)],
                            stdin=subprocess.PIPE)


def ease(u): u = min(max(u, 0.0), 1.0); return u * u * (3 - 2 * u)


def to_lin(a): a = a / 255.0; return np.where(a <= 0.04045, a / 12.92, ((a + 0.055) / 1.055) ** 2.4)


def to_srgb(a):
    a = np.clip(a, 0, 1); return np.where(a <= 0.0031308, a * 12.92, 1.055 * np.power(a, 1 / 2.4) - 0.055) * 255


def grain(img, sigma):
    """Sensor-like grain: luminance noise, a touch stronger in the shadows (as a real camera at night)."""
    n = RNG.normal(0, sigma, img.shape[:2])[..., None]
    return np.clip(img + n, 0, 255)


# ---- logo (the website's nav wordmark) ------------------------------------------------------------------
def mic_icon(size, color):
    S = 8; s = size * S; im = Image.new("L", (s, s), 0); d = ImageDraw.Draw(im); lw = int(s * 0.085)
    cx = s / 2
    d.rounded_rectangle((cx - s * 0.14, s * 0.06, cx + s * 0.14, s * 0.60), radius=int(s * 0.14), outline=255, width=lw)
    d.arc((cx - s * 0.30, s * 0.22, cx + s * 0.30, s * 0.80), 0, 180, fill=255, width=lw)
    d.line((cx, s * 0.80, cx, s * 0.95), fill=255, width=lw)
    im = im.resize((size, size), Image.LANCZOS)
    out = Image.new("RGBA", (size, size), color + (0,)); out.putalpha(im); return out


def make_logo():
    """Mic + ACHIEVERS (white) + .STUDIO (yellow), Anton, with a soft shadow so it reads on any shot."""
    fs = 150; f = font(ANTON, fs)
    a, b = "ACHIEVERS", ".STUDIO"
    wa = f.getlength(a); wb = f.getlength(b); icon = int(fs * 1.0); gap = int(fs * 0.18)
    pad = 40; Wl = int(pad * 2 + icon + gap + wa + wb); Hl = int(pad * 2 + fs * 1.25)
    txt = Image.new("RGBA", (Wl, Hl), (0, 0, 0, 0)); d = ImageDraw.Draw(txt)
    y = pad + int(fs * 0.02)
    txt.alpha_composite(mic_icon(icon, YELLOW), (pad, pad + int(fs * 0.12)))
    x = pad + icon + gap
    d.text((x, y), a, font=f, fill=(255, 255, 255, 255)); d.text((x + wa, y), b, font=f, fill=YELLOW + (255,))
    sh = txt.split()[3].filter(ImageFilter.GaussianBlur(10)).point(lambda v: int(v * 0.55))
    shadow = Image.new("RGBA", txt.size, (0, 0, 0, 0)); shadow.putalpha(sh)
    logo = Image.new("RGBA", txt.size, (0, 0, 0, 0)); logo.alpha_composite(shadow, (0, 4)); logo.alpha_composite(txt)
    logo.save(HERE / "logo.png"); print("logo.png", logo.size); return logo


LOGO = {"x": 0.50, "y": 0.060, "w": 0.50}       # CAST overlay box: centre x/y, width share. The same box is baked into poweron.


def logo_layer(alpha):
    lg = Image.open(HERE / "logo.png").convert("RGBA"); w = int(LOGO["w"] * W); h = int(lg.height * w / lg.width)
    lg = lg.resize((w, h), Image.LANCZOS)
    if alpha < 1: lg.putalpha(lg.split()[3].point(lambda v: int(v * alpha)))
    return lg, (int(LOGO["x"] * W - w / 2), int(LOGO["y"] * H - h / 2))


# ---- power-on --------------------------------------------------------------------------------------------
PLATE = HERE / "studio_plate.png"                 # 1024x1536
CROP_X0 = 80                                      # 9:16 crop x 80..944
LAMPS = [(380, 207), (636, 207)]                  # wall spot lamps (plate px)
T_ON = {"lamp": [7 / 30, 17 / 30], "soft": 100 / 30, "logo": 53 / 30, "len": 5.4}   # whole frames   # shot-local seconds (shot starts at the switch click)
AMBIENT = 0.009


def lamp_masks(shape):
    h, w = shape; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); ms = []
    for lx, ly in LAMPS:
        cone = np.exp(-(((xx - lx) / 70) ** 2 + ((yy - (ly + 95)) / 115) ** 2))          # the pool of light on the wall + top frame
        fix = np.exp(-(((xx - lx) / 14) ** 2 + ((yy - ly) / 22) ** 2))                     # the fixture itself
        ms.append(np.clip(cone * 0.9 + fix, 0, 1))
    return ms


def gain_at(t, masks):
    """Per-pixel exposure (linear) at shot time t."""
    g = np.full(masks[0].shape, AMBIENT, np.float32)
    for m, ton in zip(masks, T_ON["lamp"]):
        u = (t - ton) * FPS
        if u >= 0:
            k = min(1.0, (u + 1) / 3)                                                       # ~3 frames to full
            g += k * (0.012 + 0.95 * m)
    s = (t - T_ON["soft"]) * FPS
    if s >= 0:
        k = min(1.0, (s + 1) / 4)                                                            # softboxes come up in ~4 frames
        over = 1 + 0.28 * np.exp(-max(0.0, s - 3) / 5)                                       # the camera's exposure overshoots, then settles
        g = (1 - k) * g + k * over
    return g


def render_poweron(preview_times=None):
    plate = np.asarray(Image.open(PLATE).convert("RGB")).astype(np.float32); lin = to_lin(plate)
    masks = lamp_masks(lin.shape[:2]); tint = np.array([0.92, 0.96, 1.12], np.float32)
    lg_full = None
    times = preview_times if preview_times is not None else [i / FPS for i in range(int(T_ON["len"] * FPS))]
    p = None if preview_times is not None else writer(OUT / "poweron.mp4")
    for t in times:
        g = gain_at(t, masks)
        dark = 1 - min(1.0, max(0.0, (t - T_ON["soft"]) * FPS / 4))                          # night tint fades as the softboxes come on
        col = 1 + (tint - 1) * dark
        img = to_srgb(lin * g[..., None] * col)
        z = 1.0 + 0.065 * ease(t / T_ON["len"])                                              # slow push in, towards the wall
        cw, ch = 864 / z, 1536 / z; cx = CROP_X0 + 432; cy = 700
        box = (cx - cw / 2, min(max(cy - ch * 0.455, 0), 1536 - ch)); box = (box[0], box[1], box[0] + cw, box[1] + ch)
        fr = Image.fromarray(img.astype(np.uint8)).resize((W, H), Image.LANCZOS, box=box)
        a = np.asarray(fr).astype(np.float32); a = grain(a, 2.2 + 2.0 * dark)
        fr = Image.fromarray(a.astype(np.uint8)).convert("RGBA")
        la = ease((t - T_ON["logo"]) / 0.45)
        if la > 0:
            lg, pos = logo_layer(la); fr.alpha_composite(lg, (pos[0], pos[1] + int(14 * (1 - la))))
        fr = fr.convert("RGB")
        if p: p.stdin.write(fr.tobytes())
        else: fr.save(QC / f"prev_poweron_{t:.2f}.png"); print("prev", t)
    if p: p.stdin.close(); p.wait(); print("wrote poweron.mp4", len(times))


# ---- hook: recorder app on the phone -----------------------------------------------------------------------
HOOK = OUT / "hook.mp4"                        # 720x1280 @24
QUAD = [(183, 601), (314, 600), (343, 924), (193, 944)]   # screen corners in the clip (TL, TR, BR, BL), 720x1280 px
import mix as MX                                                     # the soundtrack owns the hook timing
T_HOOK = {"len": 5.95, "whistle": MX.T["whistle"], "voice_at": MX.T["voice_at"], "rec_from": 3.4}   # rec_from: the timer reads this at t=0
UIW, UIH = 540, 1170
JIT = np.random.default_rng(3).random(997)                           # the app is drawn at 2x a 270x585 'phone' and warped onto the quad


def homography(src, dst):
    A = []
    for (x, y), (u, v) in zip(src, dst):
        A += [[x, y, 1, 0, 0, 0, -u * x, -u * y, -u], [0, 0, 0, x, y, 1, -v * x, -v * y, -v]]
    _, _, vt = np.linalg.svd(np.array(A, float)); return (vt[-1] / vt[-1][-1]).reshape(3, 3)


def load_wav(path, sr=22050):
    raw = subprocess.run([FF, "-v", "error", "-i", str(path), "-ac", "1", "-ar", str(sr), "-f", "s16le", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768


def level_track(dur):
    """What the phone's mic hears, per 1/30 s: the creator (from voice_at) + the whistle."""
    sr = MX.SR; n = int(dur * sr); mix = np.zeros(n, np.float32)
    v = MX.creator_dry(); a = int(T_HOOK["voice_at"] * sr); v = v[:int((T_HOOK["whistle"] + 0.1 - T_HOOK["voice_at"]) * sr)]; mix[a:a + len(v)] += v[:max(0, n - a)]
    c = MX.whistle(dur); a = int((T_HOOK["whistle"] - MX.WH_LEAD) * sr)
    seg = c[:max(0, n - a)]; mix[a:a + len(seg)] += seg
    hop = sr // 30; lv = []
    for i in range(0, n, hop):
        r = np.sqrt(np.mean(mix[i:i + hop] ** 2) + 1e-12); lv.append(float(np.clip((20 * np.log10(r) + 48) / 44, 0.03, 1.0)))
    return lv


def draw_app(t, levels):
    S = 2; im = Image.new("RGB", (UIW, UIH), (12, 12, 14)); d = ImageDraw.Draw(im)
    fr = int(t * 30); clip = t >= T_HOOK["whistle"]
    f_s = font(INTER, 13 * S, 600); f_t = font(INTER, 15 * S, 600); f_big = font(INTER, 40 * S, 300); f_sm = font(INTER, 11 * S, 500)
    d.text((22 * S, 14 * S), "11:47", font=f_s, fill=(235, 235, 235))                        # status bar
    d.rounded_rectangle((228 * S, 17 * S, 250 * S, 27 * S), radius=3 * S, outline=(220, 220, 220), width=S)
    d.rectangle((230 * S, 19 * S, 243 * S, 25 * S), fill=(220, 220, 220))
    d.text((135 * S, 70 * S), "Recording 03", font=f_t, fill=(240, 240, 240), anchor="mm")
    blink = (fr // 15) % 2 == 0
    d.ellipse((102 * S, 96 * S, 110 * S, 104 * S), fill=(235, 64, 52) if blink else (120, 36, 30))
    d.text((115 * S, 100 * S), "REC", font=f_sm, fill=(235, 64, 52), anchor="lm")
    secs = T_HOOK["rec_from"] + t
    d.text((135 * S, 170 * S), f"{int(secs // 60):02d}:{secs % 60:05.2f}", font=f_big, fill=(250, 250, 250), anchor="mm")
    # live waveform: newest bar at the centre line, history scrolling left
    cy = 300 * S; bw = 2 * S; gap = 3 * S; n = 23
    for k in range(n):
        idx = fr - (n - 1 - k)
        lv = levels[idx] if 0 <= idx < len(levels) else 0.03
        if idx < int(T_HOOK["whistle"] * 30): lv *= 0.35 + 0.65 * JIT[idx % len(JIT)]       # speech flickers bar to bar
        else: lv *= 0.80 + 0.20 * JIT[(idx * 7) % len(JIT)]                                     # the whistle pins the meter, but no two bars are equal
        hh = max(1.5 * S, lv * 92 * S); x = 135 * S - (n - 1 - k) * (bw + gap)
        hot = clip and idx >= int(T_HOOK["whistle"] * 30)
        col = (240, 70, 58) if hot else (235, 235, 235)
        d.rounded_rectangle((x - bw / 2, cy - hh, x + bw / 2, cy + hh), radius=bw / 2, fill=col)
    d.line((135 * S + 4 * S, cy - 104 * S, 135 * S + 4 * S, cy + 104 * S), fill=(235, 64, 52), width=S)
    # input meter
    lv = levels[fr] if fr < len(levels) else 0.03
    d.rounded_rectangle((40 * S, 430 * S, 230 * S, 436 * S), radius=3 * S, fill=(50, 50, 54))
    mcol = (240, 70, 58) if lv > 0.9 else (90, 205, 120) if lv < 0.7 else (245, 190, 60)
    d.rounded_rectangle((40 * S, 430 * S, 40 * S + 190 * S * lv, 436 * S), radius=3 * S, fill=mcol)
    # controls: pause, stop
    d.ellipse((60 * S, 488 * S, 104 * S, 532 * S), outline=(90, 90, 96), width=2 * S)
    d.rectangle((76 * S, 501 * S, 80 * S, 519 * S), fill=(230, 230, 230)); d.rectangle((85 * S, 501 * S, 89 * S, 519 * S), fill=(230, 230, 230))
    d.ellipse((113 * S, 478 * S, 157 * S + 0, 522 * S + 0), outline=(235, 235, 235), width=3 * S)
    d.ellipse((113 * S - 2 * S, 476 * S, 161 * S, 524 * S), outline=(235, 235, 235), width=3 * S)
    d.rounded_rectangle((126 * S, 489 * S, 148 * S, 511 * S), radius=4 * S, fill=(235, 64, 52))
    return im


def render_hook(preview_times=None):
    raw = subprocess.run([FF, "-v", "error", "-i", str(HOOK), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    clip = np.frombuffer(raw, np.uint8).reshape(-1, 1280, 720, 3); nclip = len(clip)
    levels = level_track(T_HOOK["len"] + 0.5)
    sc = W / 720; quad = [(x * sc, y * sc) for x, y in QUAD]
    Hm = homography(quad, [(0, 0), (UIW, 0), (UIW, UIH), (0, UIH)])                      # frame px -> app px
    coeffs = Hm.flatten()[:8]
    # screen mask with rounded corners, drawn in app space and warped like the app
    mk = Image.new("L", (UIW, UIH), 0); ImageDraw.Draw(mk).rounded_rectangle((0, 0, UIW - 1, UIH - 1), radius=58, fill=255)
    mask = mk.transform((W, H), Image.PERSPECTIVE, coeffs, Image.BILINEAR).filter(ImageFilter.GaussianBlur(0.8))
    mask = np.asarray(mask).astype(np.float32)[..., None] / 255
    ph = np.mean(np.array(quad), axis=0)                                                    # phone centre in frame px
    times = preview_times if preview_times is not None else [i / FPS for i in range(int(round(T_HOOK["len"] * FPS)))]
    p = None if preview_times is not None else writer(OUT / "hook_ui.mp4")
    for t in times:
        k = min(nclip - 1, int(round(t * 24)))
        base = Image.fromarray(clip[k]).resize((W, H), Image.LANCZOS)
        b = np.asarray(base).astype(np.float32)
        app = draw_app(t, levels).transform((W, H), Image.PERSPECTIVE, coeffs, Image.BICUBIC)
        a = np.asarray(app.filter(ImageFilter.GaussianBlur(0.6))).astype(np.float32) * 0.93   # a screen is a little softer and dimmer than its pixels
        refl = np.clip(b - 14, 0, None) * 0.7                                                  # keep the glass's own reflections
        b = b * (1 - mask) + np.clip(a + refl, 0, 255) * mask
        # the screen's glow on the books and desk just around it
        glow = np.asarray(Image.fromarray((mask[..., 0] * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(40))).astype(np.float32)[..., None] / 255
        b = b + glow * (1 - mask) * np.array([10, 10, 12], np.float32)
        # camera: slow push to the phone, a snap zoom on the whistle with a little jolt
        z = 1.0 + 0.07 * ease(t / T_HOOK["whistle"])
        s = (t - T_HOOK["whistle"]) * FPS; jx = jy = 0.0
        if s >= 0:
            z = 1.07 + 0.11 * (1 - (1 - min(1.0, s / 3)) ** 3)
            jx = 7 * np.exp(-s / 5) * np.sin(s * 2.1); jy = 5 * np.exp(-s / 5) * np.cos(s * 2.7)
        fx, fy = ph[0] * 0.55 + W / 2 * 0.45, ph[1] * 0.6 + H / 2 * 0.4
        cw, ch = W / z, H / z; x0 = min(max(fx - cw / 2 + jx, 0), W - cw); y0 = min(max(fy - ch / 2 + jy, 0), H - ch)
        fr = Image.fromarray(np.clip(b, 0, 255).astype(np.uint8)).resize((W, H), Image.LANCZOS, box=(x0, y0, x0 + cw, y0 + ch))
        a = grain(np.asarray(fr).astype(np.float32), 2.0); fr = Image.fromarray(a.astype(np.uint8))
        if p: p.stdin.write(fr.tobytes())
        else: fr.save(QC / f"prev_hook_{t:.2f}.png"); print("prev", t)
    if p: p.stdin.close(); p.wait(); print("wrote hook_ui.mp4", len(times))


# ---- viewfinder ----------------------------------------------------------------------------------------------
def render_viewfinder(rec_at, length=2.9, preview_times=None):
    plate = Image.open(PLATE).convert("RGB")
    f_ui = font(INTER, 30, 600); f_tc = font(INTER, 40, 600); f_sm = font(INTER, 24, 600)
    times = preview_times if preview_times is not None else [i / FPS for i in range(int(round(length * FPS)))]
    p = None if preview_times is not None else writer(OUT / f"viewfinder_{rec_at:.2f}.mp4")
    for t in times:
        z = 1.40 + 0.05 * ease(t / length)                                                  # the camera's own framing: the two chairs
        cw, ch = 864 / z, 1536 / z; cx = CROP_X0 + 432; cy = min(905, 1536 - ch / 2)
        box = (cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2)
        fr = plate.resize((W, H), Image.LANCZOS, box=box)
        a = grain(np.asarray(fr).astype(np.float32), 2.0)
        fr = Image.fromarray(a.astype(np.uint8)).convert("RGBA")
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
        # frame lines + centre cross
        m = 70; L = 90; c = (255, 255, 255, 235); lw = 5
        for (x, y, sx, sy) in [(m, 400, 1, 1), (W - m, 400, -1, 1), (m, H - 400, 1, -1), (W - m, H - 400, -1, -1)]:
            d.line((x, y, x + sx * L, y), fill=c, width=lw); d.line((x, y, x, y + sy * L), fill=c, width=lw)
        d.line((W / 2 - 26, H / 2 + 0, W / 2 + 26, H / 2), fill=(255, 255, 255, 170), width=3)
        d.line((W / 2, H / 2 - 26, W / 2, H / 2 + 26), fill=(255, 255, 255, 170), width=3)
        # top info row
        rec = t >= rec_at
        top = 330
        if rec:
            if int((t - rec_at) * 2) % 2 == 0: d.ellipse((m, top - 17, m + 34, top + 17), fill=(235, 40, 40, 255))
            d.text((m + 48, top), "REC", font=f_ui, fill=(235, 40, 40, 255), anchor="lm")
        else:
            d.text((m, top), "STBY", font=f_ui, fill=(255, 255, 255, 235), anchor="lm")
        secs = max(0.0, t - rec_at); fr_no = int(round(secs * 25)) % 25
        tc = f"00:00:{int(secs):02d}:{fr_no:02d}"
        d.text((W / 2, top), tc, font=f_tc, fill=(255, 255, 255, 240), anchor="mm")
        d.text((W - m, top), "4K  25p", font=f_ui, fill=(255, 255, 255, 235), anchor="rm")
        sh = ov.split()[3].filter(ImageFilter.GaussianBlur(3)).point(lambda v: int(v * 0.5)); shadow = Image.new("RGBA", ov.size, (0, 0, 0, 0)); shadow.putalpha(sh)
        fr.alpha_composite(shadow); fr.alpha_composite(ov)
        fr = fr.convert("RGB")
        if p: p.stdin.write(fr.tobytes())
        else: fr.save(QC / f"prev_vf_{t:.2f}.png"); print("prev", t)
    if p: p.stdin.close(); p.wait(); print("wrote viewfinder", rec_at, len(times))


if __name__ == "__main__":
    c = sys.argv[1]
    if c == "logo": make_logo()
    elif c == "preview":
        render_poweron([0.1, 0.9, 2.4, 3.6, 5.3]); render_hook([1.0, 4.95, 5.4]); render_viewfinder(1.0, preview_times=[1.5])
    elif c == "hook": render_hook()
    elif c == "poweron": render_poweron()
    elif c == "viewfinder": render_viewfinder(float(sys.argv[2]), float(sys.argv[3]) if len(sys.argv) > 3 else 2.9)
