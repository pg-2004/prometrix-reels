"""Full picture of the Axiona DHA reel (Ishan timing), 30 fps, 1080x1920. The opening (0 - SKY) is mid.py's frame().
  SKY  - RAIL     cD Dubai skyline (played at 0.9x), cross-fading in from the logo
  RAIL - CM       step-rail graphic: title, 4 steps appear grey (with "Without it…"), then light gold as Ishan names them
  CM   - HOME     cE case manager (muted: Omni put words in her mouth)
  HOME - WALK     cF nurse at home from 0.9 s in; a notification banner drops in on the phone's buzz
  WALK - CARD     cG nurse in the Gulf corridor
  CARD - END      end-card background: navy, the logo (CTA text and button are CAST text items, so the number stays editable)
  python full.py still <t>...      python full.py render <name>"""
import math, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import mid
from mid import FF, FPS, W, H, OUT, QC, BG, ease, paste, clip_frames, LOGO_S, GLOW, STAR

SKY, RAIL, CM, HOME, WALK, CARD, END = 14.90, 20.50, 32.40, 36.30, 39.00, 43.00, 48.50
SKY_X = 0.35          # the logo cross-fades into the skyline over this long
SKY_RATE = 0.9        # skyline clip speed
HOME_OFF = 0.9        # cF starts this far in (the buzz at 1.2 s lands at HOME + 0.3)
BUZZ = HOME + 0.30
SERIF = "d:/My Agent/CAST/src/assets/fonts/CastSerif-Regular.ttf"
SANS = mid.FONT
GOLD = np.array([219, 162, 51], np.float32); WHITE = np.array([255, 255, 255], np.float32)
NAVY_TXT = (3, 22, 52)

# ── step rail ────────────────────────────────────────────────────────────────
STEPS = [("Eligibility", 25.90), ("Documents", 27.35), ("DataFlow verification", 28.58), ("Exam booking", 30.88)]
APPEAR = [21.00, 21.35, 21.70, 22.05]     # grey steps arrive with "Without it, you can't work…"
GOAL_APPEAR, GOAL_ON = 22.45, 31.75
RX, Y0, DY = 190, 760, 215                # rail x, first dot y, spacing
GOAL_Y = Y0 + 4 * DY - 10


def text_sprite(txt, font, size, color=(255, 255, 255), shadow=0.0):
    f = ImageFont.truetype(font, size); x0, y0, x1, y1 = f.getbbox(txt); pad = 30
    w, h = x1 - x0 + 2 * pad, y1 - y0 + 2 * pad
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).text((pad - x0, pad - y0), txt, font=f, fill=255)
    a = np.asarray(m, np.float32) / 255
    rgba = np.zeros((h, w, 4), np.float32); rgba[..., :3] = np.array(color, np.float32); rgba[..., 3] = a
    if shadow:
        s = np.asarray(m.filter(ImageFilter.GaussianBlur(8)), np.float32) / 255 * shadow
        al = a + s * (1 - a); rgba[..., :3] = np.array(color, np.float32) * (a / np.maximum(al, 1e-4))[..., None]; rgba[..., 3] = al
    return rgba


def circle(r, color, ring=0):
    n = 2 * r + 8; yy, xx = np.mgrid[0:n, 0:n].astype(np.float32) - n / 2; d = np.sqrt(xx ** 2 + yy ** 2)
    a = np.clip(r - d + 0.5, 0, 1)
    if ring: a = a * np.clip(d - (r - ring) + 0.5, 0, 1)
    rgba = np.zeros((n, n, 4), np.float32); rgba[..., :3] = np.array(color, np.float32); rgba[..., 3] = a; return rgba


def check_sprite(size, color=(255, 255, 255), width=9):
    im = Image.new("L", (size * 4, size * 4), 0); d = ImageDraw.Draw(im); s = size * 4
    d.line([(s * 0.22, s * 0.52), (s * 0.42, s * 0.72), (s * 0.78, s * 0.30)], fill=255, width=width * 4, joint="curve")
    a = np.asarray(im.resize((size, size), Image.LANCZOS), np.float32) / 255
    rgba = np.zeros((size, size, 4), np.float32); rgba[..., :3] = np.array(color, np.float32); rgba[..., 3] = a; return rgba


def rounded(w, h, r, color, alpha=1.0):
    m = Image.new("L", (w * 2, h * 2), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w * 2 - 1, h * 2 - 1), radius=r * 2, fill=255)
    a = np.asarray(m.resize((w, h), Image.LANCZOS), np.float32) / 255 * alpha
    rgba = np.zeros((h, w, 4), np.float32); rgba[..., :3] = np.array(color, np.float32); rgba[..., 3] = a; return rgba


TITLE = text_sprite("Your DHA licence", SERIF, 124, shadow=0.0)
SUB = text_sprite("Needed to work as a doctor", SANS, 52, (200, 212, 230))
SUB2 = text_sprite("or nurse in Dubai", SANS, 52, (200, 212, 230))
LABELS = [text_sprite(t, SANS, 70) for t, _ in STEPS]
NUMS = [text_sprite(str(i + 1), SANS, 46, NAVY_TXT) for i in range(4)]
NUMS_G = [text_sprite(str(i + 1), SANS, 46, (150, 165, 190)) for i in range(4)]
DOT_OFF = circle(40, (150, 165, 190), ring=4); DOT_ON = circle(40, tuple(GOLD.astype(int)))
GOAL_BOX_OFF = rounded(700, 160, 38, (255, 255, 255), 0.10); GOAL_BOX_ON = rounded(700, 160, 38, tuple(GOLD.astype(int)))
GOAL_TXT = text_sprite("DHA licence", SANS, 74, NAVY_TXT); GOAL_TXT_OFF = text_sprite("DHA licence", SANS, 74, (150, 165, 190))
TICK_BG = circle(30, (21, 127, 76)); TICK = check_sprite(44)


def rail(t):
    img = BG.copy()
    # slow light drifting across the navy
    k = (t - RAIL) / (CM - RAIL)
    yy = np.linspace(0, 1, H, dtype=np.float32)[:, None]; xx = np.linspace(0, 1, W, dtype=np.float32)[None, :]
    glow = np.exp(-(((xx - (0.2 + 0.6 * k)) / 0.35) ** 2 + ((yy - 0.45) / 0.5) ** 2)) * 0.10
    img = img + glow[..., None] * np.array([90, 120, 170], np.float32)
    a = ease((t - RAIL) / 0.45)
    paste(img, TITLE, 540, 400 - 30 * (1 - a), alpha=a)
    a2 = ease((t - (RAIL + 0.55)) / 0.4)
    paste(img, SUB, 540, 530, alpha=a2); paste(img, SUB2, 540, 598, alpha=a2)
    # rail line: grey track, gold fill to the last lit step
    grey_to = Y0 + DY * 3 * ease((t - APPEAR[0]) / (APPEAR[3] - APPEAR[0] + 0.3)) if t >= APPEAR[0] else Y0
    if t >= APPEAR[0]: img[int(Y0):int(max(Y0 + 1, grey_to)), RX - 3:RX + 3] = img[int(Y0):int(max(Y0 + 1, grey_to)), RX - 3:RX + 3] * 0.6 + np.array([150, 165, 190]) * 0.4
    lit = [i for i, (_, on) in enumerate(STEPS) if t >= on]
    if lit:
        i = lit[-1]; prog = ease((t - STEPS[i][1]) / 0.35); top = Y0 + DY * max(0, i - 1)
        bottom = Y0 + DY * (i - 1) + DY * prog if i > 0 else Y0
        if bottom > Y0: img[int(Y0):int(bottom), RX - 4:RX + 4] = GOLD
        if i > 0: img[int(Y0):int(Y0 + DY * (i - 1)) + 1, RX - 4:RX + 4] = GOLD
    if t >= GOAL_APPEAR:      # dashed link to the goal
        for y in range(int(Y0 + 3 * DY + 40), int(GOAL_Y - 70), 22):
            img[y:y + 10, RX - 3:RX + 3] = GOLD if t >= GOAL_ON else img[y:y + 10, RX - 3:RX + 3] * 0.6 + np.array([150, 165, 190]) * 0.4
    for i, ((txt, on), app) in enumerate(zip(STEPS, APPEAR)):
        if t < app: continue
        y = Y0 + i * DY; q = ease((t - app) / 0.3)
        if t >= on:
            p = ease((t - on) / 0.25); sc = 1.0 + 0.35 * math.sin(min(1, (t - on) / 0.3) * math.pi)
            paste(img, DOT_OFF, RX, y, alpha=1 - p); paste(img, DOT_ON, RX, y, scale=sc, alpha=p)
            paste(img, NUMS[i], RX, y + 1, alpha=p); paste(img, NUMS_G[i], RX, y + 1, alpha=1 - p)
            paste(img, GLOW, RX, y, scale=0.6, alpha=0.7 * math.sin(min(1, (t - on) / 0.6) * math.pi))
            la = 0.45 + 0.55 * p
        else:
            paste(img, DOT_OFF, RX, y, alpha=q); paste(img, NUMS_G[i], RX, y + 1, alpha=q); la = 0.45 * q
        lw = LABELS[i].shape[1]
        paste(img, LABELS[i], RX + 80 + lw / 2 - 30 + 40 * (1 - q), y, alpha=la)
    if t >= GOAL_APPEAR:
        q = ease((t - GOAL_APPEAR) / 0.35); gx, gy = 540, GOAL_Y + 40
        if t >= GOAL_ON:
            p = ease((t - GOAL_ON) / 0.3); sc = 1 + 0.06 * math.sin(min(1, (t - GOAL_ON) / 0.35) * math.pi)
            paste(img, GOAL_BOX_OFF, gx, gy, alpha=1 - p); paste(img, GOAL_BOX_ON, gx, gy, scale=sc, alpha=p)
            paste(img, GOAL_TXT_OFF, gx - 30, gy, alpha=1 - p); paste(img, GOAL_TXT, gx - 30, gy, scale=sc, alpha=p)
            tp = ease((t - GOAL_ON - 0.2) / 0.3)
            paste(img, TICK_BG, gx + 262, gy, scale=0.6 + 0.4 * tp, alpha=tp); paste(img, TICK, gx + 262, gy + 2, scale=0.6 + 0.4 * tp, alpha=tp)
            paste(img, GLOW, gx, gy, scale=1.4, alpha=0.5 * math.sin(min(1, (t - GOAL_ON) / 0.9) * math.pi))
        else:
            paste(img, GOAL_BOX_OFF, gx, gy, alpha=q); paste(img, GOAL_TXT_OFF, gx - 30, gy, alpha=q)
    return img


# ── notification banner ─────────────────────────────────────────────────────
def banner():
    w, h = 940, 230; b = rounded(w, h, 44, (250, 251, 253), 0.97)
    icon = np.asarray(Image.open(mid.HERE / "brand" / "badge.png").convert("RGBA").resize((130, 60), Image.LANCZOS), np.float32)
    icon[..., 3] /= 255
    out = b.copy()
    def put(sp, cx, cy):
        hh, ww = sp.shape[:2]; x0, y0 = int(cx - ww / 2), int(cy - hh / 2)
        xa, ya, xb, yb = max(0, x0), max(0, y0), min(w, x0 + ww), min(h, y0 + hh)
        sp = sp[ya - y0:yb - y0, xa - x0:xb - x0]; a = sp[..., 3:4]
        out[ya:yb, xa:xb, :3] = out[ya:yb, xa:xb, :3] * (1 - a) + sp[..., :3] * a
        out[ya:yb, xa:xb, 3:4] = np.maximum(out[ya:yb, xa:xb, 3:4], a)
    put(icon, 105, 62)
    app = text_sprite("Axiona Health · now", SANS, 30, (110, 122, 134)); put(app, 190 + app.shape[1] / 2 - 30, 62)
    l1 = text_sprite("Case update", SANS, 40, (20, 24, 30)); put(l1, 40 + l1.shape[1] / 2 - 30, 128)
    l2 = text_sprite("Your documents are submitted", SANS, 36, (60, 66, 74)); put(l2, 40 + l2.shape[1] / 2 - 30, 178)
    tb = circle(26, (21, 127, 76)); put(tb, w - 70, 150); tk = check_sprite(38); put(tk, w - 70, 152)
    # soft drop shadow
    sh = np.zeros((h + 80, w + 80, 4), np.float32); a = np.asarray(Image.fromarray((out[..., 3] * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1)), np.float32) / 255
    sm = Image.fromarray((np.pad(a, 40) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(18)); sh[..., 3] = np.asarray(sm, np.float32) / 255 * 0.45
    sh[40:40 + h, 40:40 + w] = sh[40:40 + h, 40:40 + w] * (1 - out[..., 3:4]) + out * out[..., 3:4]
    sh[40:40 + h, 40:40 + w, 3] = np.maximum(sh[40:40 + h, 40:40 + w, 3], out[..., 3])
    return sh


BANNER = banner()


# ── end card ─────────────────────────────────────────────────────────────────
def card(t):
    img = BG.copy()
    q = ease((t - CARD) / 0.6); s = 0.94 + 0.06 * q
    L = LOGO_S; lw, lh = L.shape[1], L.shape[0]
    sp = np.dstack([L[..., :3], L[..., 3]])
    paste(img, sp, 540, 720, scale=s * 0.92, alpha=q)
    tw = t - CARD - 0.5
    if 0 <= tw <= 1.2:
        g = math.sin(min(1, tw / 1.2) * math.pi)
        paste(img, GLOW, 540 - lw * s * 0.92 / 2 + STAR[0] * s * 0.92, 720 - lh * s * 0.92 / 2 + STAR[1] * s * 0.92, 0.5 + 0.6 * g, 0.85 * g)
    return img


# ── assembling ───────────────────────────────────────────────────────────────
def load():
    cA, cB = mid.load(SKY)
    cD = clip_frames("cD", 151); cE = clip_frames("cE", 151); cF = clip_frames("cF", 121); cG = clip_frames("cG", 151)
    return cA, cB, cD, cE, cF, cG


_yy = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]
SHADE = np.clip((_yy - 0.66) / 0.30, 0, 1) ** 1.4 * 0.62          # soft dark film gradient behind the bottom subtitles


def shade(img, k=1.0):
    return img * (1 - SHADE * k) + np.array([4, 10, 22], np.float32) * (SHADE * k)


def pick(arr, sec):
    return arr[min(len(arr) - 1, max(0, int(sec * FPS)))].astype(np.float32)


def frame(t, C):
    cA, cB, cD, cE, cF, cG = C
    if t < SKY - SKY_X: return mid.frame(t, cA, cB).astype(np.float32)
    if t < RAIL:
        img = pick(cD, (t - (SKY - SKY_X)) * SKY_RATE)
        if t < SKY: k = ease((t - (SKY - SKY_X)) / SKY_X); img = mid.frame(t, cA, cB).astype(np.float32) * (1 - k) + img * k
        img = shade(img, ease((t - 17.0) / 0.4))
        if t > RAIL - 0.3: k = ease((t - (RAIL - 0.3)) / 0.3); img = img * (1 - k) + rail(t) * k
        return img
    if t < CM: return rail(t)
    if t < HOME: return shade(pick(cE, t - CM))
    if t < WALK:
        img = pick(cF, t - HOME + HOME_OFF)
        if t >= BUZZ:
            q = ease((t - BUZZ) / 0.35); paste(img, BANNER, 540, 420 - 160 * (1 - q), alpha=min(1, q * 1.4))
        return img
    if t < CARD: return shade(pick(cG, t - WALK))
    img = card(t)
    if t < CARD + 0.4: k = ease((t - CARD) / 0.4); img = shade(pick(cG, t - WALK)) * (1 - k) + img * k
    return img


def render(name):
    C = load(); N = int(round(END * FPS))
    ff = subprocess.Popen([FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-framerate", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "slow", "-crf", "14", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
                           str(OUT / f"{name}_v.mp4")], stdin=subprocess.PIPE)
    for i in range(N): ff.stdin.write(np.clip(frame(i / FPS, C), 0, 255).astype(np.uint8).tobytes())
    ff.stdin.close(); ff.wait()
    B, OFF = mid.B_AT, mid.B_OFF
    ms = lambda x: int(round(x * 1000))
    fc = (f"[1:a]atrim=0:{B},afade=t=out:st={B - 0.08}:d=0.08[a];"
          f"[2:a]atrim={OFF}:{mid.WASH + 0.6 - B + OFF},asetpts=PTS-STARTPTS,afade=t=in:d=0.06,afade=t=out:st={mid.WASH - B}:d=0.6,adelay={ms(B)}|{ms(B)}[b];"
          f"[3:a]atempo={SKY_RATE},atrim=0:{RAIL - SKY + SKY_X},afade=t=in:d=0.4,afade=t=out:st={RAIL - SKY - 0.3}:d=0.6,adelay={ms(SKY - SKY_X)}|{ms(SKY - SKY_X)}[d];"
          f"[4:a]atrim={HOME_OFF}:{HOME_OFF + WALK - HOME},asetpts=PTS-STARTPTS,afade=t=in:d=0.05,afade=t=out:st={WALK - HOME - 0.1}:d=0.1,adelay={ms(HOME)}|{ms(HOME)}[f];"
          f"[5:a]atrim=0:{CARD - WALK + 0.4},afade=t=in:d=0.05,afade=t=out:st={CARD - WALK}:d=0.4,adelay={ms(WALK)}|{ms(WALK)}[g];"
          f"[a][b][d][f][g]amix=inputs=5:normalize=0,apad=whole_dur={END}[m]")
    subprocess.run([FF, "-v", "error", "-y", "-i", str(OUT / f"{name}_v.mp4"), "-i", str(OUT / "cA.mp4"), "-i", str(OUT / "cB.mp4"),
                    "-i", str(OUT / "cD.mp4"), "-i", str(OUT / "cF.mp4"), "-i", str(OUT / "cG.mp4"), "-filter_complex", fc,
                    "-map", "0:v", "-map", "[m]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", str(END), str(OUT / f"{name}.mp4")], check=True)
    print("wrote", OUT / f"{name}.mp4", N, "frames")


if __name__ == "__main__":
    if sys.argv[1] == "still":
        C = load()
        for x in sys.argv[2:]:
            t = float(x); Image.fromarray(np.clip(frame(t, C), 0, 255).astype(np.uint8)).save(QC / f"full_{t:05.2f}.jpg", quality=88)
        print("stills", sys.argv[2:])
    else: render(sys.argv[2])
