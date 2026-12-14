"""Picture of the Axiona "5 questions doctors ask us, answered fast" reel. 30 fps, 1080x1920, navy + gold motion graphics.
  0 - 2.0       hook: "5 questions doctors ask us." rises in, gold pill ANSWERED FAST, five progress dots appear
  each question (4.8 s): gold "n/5" pill, the question (white serif) slides up, the answer (gold) snaps in 0.8 s later
                with a tick; the question's progress dot turns gold; some questions add a small graphic
The logo badge (and later the end-card CTA, number and link) are CAST items (tl.py), so they stay editable.
  python q5.py still <t> [t...]     -> qc/s_<t>.jpg
  python q5.py render <end> <name>  -> out/<name>.mp4 (silent AAC track; the bed is a CAST audio item)"""
import math, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import kit
from kit import FF, FPS, W, H, OUT, QC, BG, ease, paste, GLOW

SANS = kit.FONT
SERIF = str(kit.Path(SANS).parent / "CastSerif-Regular.ttf")
GOLD = (219, 162, 51); NAVY_TXT = (3, 22, 52); DIM = (120, 138, 168); WHITE = (255, 255, 255)

OUT_DUR = 0.3
QS = [  # question, answer, extra graphic
    ("Can I start while I'm still working in India?", "Yes. Documents, verification and exam prep can all start from India.", None),
    ("Do I need an exam for every country?", "Each authority sets its own exam, and some profiles are exempt.", "chips"),
    ("How long does verification take?", "It depends on your documents and the authority. We track yours.", "bar"),
    ("Which title do I apply for?", "Your degree and years of experience decide, and the rules differ by authority.", "titles"),
    ("Can I move between emirates later?", "Often, yes. But a new authority can mean a new licence.", "move"),
]
# ── timing, from Ishan's picked takes (vo.json alignment) ──
import json
PICK = {"h": 3, "q1": 2, "a1": 2, "q2": 1, "a2": 1, "q3": 1, "a3": 1, "q4": 2, "a4": 2, "q5": 1, "a5": 2, "close": 2}          # take numbers; lines not recorded yet use a 4.5 s placeholder
VO = json.loads((kit.HERE / "vo.json").read_text(encoding="utf-8")) if (kit.HERE / "vo.json").exists() else {}


def take(key):
    """(file, spoken length, alignment) of the picked take"""
    n = PICK.get(key)
    if not n: return None, 4.5 if key.startswith("a") else 2.2, None
    e = next(e for e in VO[f"ishan_{key}"] if e["n"] == n); al = e["alignment"]
    return e["file"], al["character_end_times_seconds"][-1], al


def word_time(key, word):
    _, _, al = take(key); txt = "".join(al["characters"]); i = txt.lower().index(word.lower())
    return al["character_start_times_seconds"][i]


H_VO = 0.25                                       # hook line starts
HOOK_PILL_AT = H_VO + word_time("h", "answered") - 0.05
HOOK_END = H_VO + take("h")[1] + 0.35
GAP_QA, HOLD, LEAD = 0.35, 0.6, 0.25              # pause between question and answer, hold after the answer, lead-in
Q_AT, QV_AT, A_AT, Q_LEN = [], [], [], []
_t = HOOK_END
for _i in range(5):
    ql, al_ = take(f"q{_i + 1}")[1], take(f"a{_i + 1}")[1]
    Q_AT.append(_t); QV_AT.append(_t + LEAD); A_AT.append(_t + LEAD + ql + GAP_QA)
    Q_LEN.append(LEAD + ql + GAP_QA + al_ + HOLD); _t += Q_LEN[-1]
END_AT = _t                                       # logo + end card
CLOSE_VO = END_AT + 0.6                           # Ishan's closing line
FULL_END = round((CLOSE_VO + take("close")[1] + 1.8) * FPS) / FPS     # a whole number of frames
kit.LOGO = END_AT + 0.15; kit.LCY = 640

# ── layout ──
PILL_Y = 560; Q_TOP = 650; A_TOP = 1010; EXTRA_Y = 1390; RAIL_Y = 1600
DOT_X = [540 + (i - 2) * 110 for i in range(5)]


def ink(txt, font, size, color=WHITE):
    f = ImageFont.truetype(font, size); x0, y0, x1, y1 = f.getbbox(txt); pad = 24
    m = Image.new("L", (x1 - x0 + 2 * pad, y1 - y0 + 2 * pad), 0); ImageDraw.Draw(m).text((pad - x0, pad - y0), txt, font=f, fill=255)
    a = np.asarray(m, np.float32) / 255
    rgba = np.zeros(a.shape + (4,), np.float32); rgba[..., :3] = np.array(color, np.float32); rgba[..., 3] = a; return rgba


def wrap(txt, font, size, maxw):
    f = ImageFont.truetype(font, size); lines, cur = [], ""
    for w in txt.split():
        t = (cur + " " + w).strip()
        if f.getlength(t) <= maxw or not cur: cur = t
        else: lines.append(cur); cur = w
    lines += [cur]
    if len(lines) == 2:                            # balance two lines: the split with the shortest longer line
        ws = txt.split(); best = min(range(1, len(ws)), key=lambda k: max(f.getlength(" ".join(ws[:k])), f.getlength(" ".join(ws[k:]))))
        a, b = " ".join(ws[:best]), " ".join(ws[best:])
        if max(f.getlength(a), f.getlength(b)) <= maxw: lines = [a, b]
    return lines


def block(txt, font, size, color, maxw, lh):
    """centred multi-line text as one sprite"""
    lines = wrap(txt, font, size, maxw); f = ImageFont.truetype(font, size)
    w = int(max(f.getlength(l) for l in lines)) + 60; h = lh * len(lines) + 40
    m = Image.new("L", (w, h), 0); d = ImageDraw.Draw(m)
    for k, l in enumerate(lines): d.text((w / 2, 20 + lh * k + lh / 2), l, font=f, fill=255, anchor="mm")
    a = np.asarray(m, np.float32) / 255
    rgba = np.zeros(a.shape + (4,), np.float32); rgba[..., :3] = np.array(color, np.float32); rgba[..., 3] = a; return rgba


def rounded(w, h, r, color, ring=0):
    m = Image.new("L", (w * 2, h * 2), 0); d = ImageDraw.Draw(m)
    d.rounded_rectangle((0, 0, w * 2 - 1, h * 2 - 1), radius=r * 2, fill=255)
    if ring: d.rounded_rectangle((ring * 2, ring * 2, w * 2 - 1 - ring * 2, h * 2 - 1 - ring * 2), radius=(r - ring) * 2, fill=0)
    a = np.asarray(m.resize((w, h), Image.LANCZOS), np.float32) / 255
    rgba = np.zeros((h, w, 4), np.float32); rgba[..., :3] = np.array(color, np.float32); rgba[..., 3] = a; return rgba


def pill(txt, size=40, fg=NAVY_TXT, bg=GOLD, padx=44, h=None):
    f = ImageFont.truetype(SANS, size); tw = int(f.getlength(txt)); h = h or int(size * 2.0); w = tw + 2 * padx
    box = rounded(w, h, h // 2, bg); t = ink(txt, SANS, size, fg)
    out = box.copy(); th, tw2 = t.shape[:2]; y0, x0 = (h - th) // 2 + 2, (w - tw2) // 2
    ys, xs = slice(max(0, y0), min(h, y0 + th)), slice(max(0, x0), min(w, x0 + tw2))
    tt = t[ys.start - y0:ys.stop - y0, xs.start - x0:xs.stop - x0]; a = tt[..., 3:4]
    out[ys, xs, :3] = out[ys, xs, :3] * (1 - a) + tt[..., :3] * a
    return out


def tick_sprite(size=86):
    s = size * 4; im = Image.new("L", (s, s), 0); d = ImageDraw.Draw(im)
    d.ellipse((0, 0, s - 1, s - 1), fill=255)
    d.line([(s * 0.27, s * 0.52), (s * 0.44, s * 0.68), (s * 0.74, s * 0.34)], fill=0, width=int(s * 0.1), joint="curve")
    a = np.asarray(im.resize((size, size), Image.LANCZOS), np.float32) / 255
    rgba = np.zeros(a.shape + (4,), np.float32); rgba[..., :3] = np.array(GOLD, np.float32); rgba[..., 3] = a; return rgba


def dot(r, color, ring=0):
    s = r * 8; im = Image.new("L", (s, s), 0); d = ImageDraw.Draw(im); d.ellipse((0, 0, s - 1, s - 1), fill=255)
    if ring: d.ellipse((ring * 4, ring * 4, s - 1 - ring * 4, s - 1 - ring * 4), fill=0)
    a = np.asarray(im.resize((r * 2, r * 2), Image.LANCZOS), np.float32) / 255
    rgba = np.zeros(a.shape + (4,), np.float32); rgba[..., :3] = np.array(color, np.float32); rgba[..., 3] = a; return rgba


# ── sprites ──
def hook_line1():
    """gold "5" + white "questions" on one baseline"""
    f5, fq = ImageFont.truetype(SERIF, 150), ImageFont.truetype(SERIF, 124)
    w5, wq = f5.getlength("5"), fq.getlength(" questions"); w, h = int(w5 + wq) + 40, 230
    m5, mq = Image.new("L", (w, h), 0), Image.new("L", (w, h), 0)
    ImageDraw.Draw(m5).text((20, 175), "5", font=f5, fill=255, anchor="ls")
    ImageDraw.Draw(mq).text((20 + w5, 175), " questions", font=fq, fill=255, anchor="ls")
    a5, aq = np.asarray(m5, np.float32) / 255, np.asarray(mq, np.float32) / 255
    out = np.zeros((h, w, 4), np.float32); al = np.clip(a5 + aq, 0, 1)
    out[..., :3] = (np.array(GOLD, np.float32) * a5[..., None] + np.array(WHITE, np.float32) * aq[..., None]) / np.maximum(al, 1e-4)[..., None]
    out[..., 3] = al; return out


HOOK1 = hook_line1(); HOOK2 = ink("doctors ask us", SERIF, 124)
HOOK_PILL = pill("ANSWERED FAST", 42)
HOOK3 = block("before starting their career in the Gulf.", str(kit.Path(SANS).parent / "CastSerif-Italic.ttf"), 70, (214, 224, 240), 820, 86)
NPILL = [pill(f"{i + 1}/5", 40) for i in range(5)]
QSPR = [block(q, SERIF, 86, WHITE, 900, 104) for q, _, _ in QS]
ASPR = [block(a, SANS, 58, GOLD, 880, 80) for _, a, _ in QS]
TICK = tick_sprite(86)
DOT_OFF = dot(17, DIM, ring=3); DOT_ON = dot(17, GOLD)
CHIPS = [pill(t, 34, padx=28, h=74) for t in ("DHA", "DOH", "MOH", "SCFHS", "OMSB")]
TITLES = [pill(t, 38, padx=34, h=84) for t in ("GP", "Specialist", "Consultant")]
PLACE_L = pill("Dubai", 38, fg=WHITE, bg=(30, 58, 104), padx=36, h=84); PLACE_R = pill("Abu Dhabi", 38, fg=WHITE, bg=(30, 58, 104), padx=36, h=84)
BAR_W = 640
def _track():
    t = rounded(BAR_W, 24, 12, DIM); t[..., 3] *= 0.45; return t
BAR_TRACK = _track()
def _arrow(size=40):
    s = size * 4; im = Image.new("L", (s, s), 0); ImageDraw.Draw(im).polygon([(0, 0), (s, s / 2), (0, s)], fill=255)
    a = np.asarray(im.resize((size, size), Image.LANCZOS), np.float32) / 255
    r = np.zeros(a.shape + (4,), np.float32); r[..., :3] = np.array(GOLD, np.float32); r[..., 3] = a; return r
ARROW = _arrow(36)
END_LINE = block("Know your level. Know your exam.", SERIF, 76, WHITE, 640, 92)


def back_out(x, s=1.7):
    x = min(1.0, max(0.0, x)); x -= 1; return 1 + (s + 1) * x ** 3 + s * x ** 2


def backdrop(t):
    yy = np.linspace(0, 1, H, dtype=np.float32)[:, None]; xx = np.linspace(0, 1, W, dtype=np.float32)[None, :]
    k = (t % 14) / 14
    glow = np.exp(-(((xx - (0.15 + 0.7 * k)) / 0.45) ** 2 + ((yy - 0.45) / 0.55) ** 2)) * 0.08
    img = BG + glow[..., None] * np.array([90, 120, 170], np.float32)
    # faint gold hairlines drifting slowly, the "light motion graphics" under the text
    for j, (y0, sp) in enumerate(((300, 9), (1700, -7))):
        y = int(y0 + sp * t) % H; x0 = int((t * 40 * (1 if j else -1)) % W)
        seg = np.zeros(W, np.float32); seg[np.arange(W)] = np.clip(np.sin((np.arange(W) - x0) / W * math.pi * 2) * 0.5 + 0.2, 0, 1) * 0.10
        img[y:y + 2] = img[y:y + 2] * (1 - seg[None, :, None]) + np.array(GOLD, np.float32) * seg[None, :, None]
    return img


def hook(img, t):
    if t >= HOOK_END + 0.35: return
    out = ease((t - (HOOK_END - 0.25)) / 0.45) if t > HOOK_END - 0.25 else 0.0
    lift = -160 * out ** 2; fa = 1 - out
    for sp, y, at in ((HOOK1, 720, 0.10), (HOOK2, 860, 0.35)):
        if t < at: continue
        q = ease((t - at) / 0.4); paste(img, sp, 540, y + 40 * (1 - q) + lift, 1.0, q * fa)
    t3 = H_VO + word_time("h", "before") - 0.1
    if t >= t3:
        q = ease((t - t3) / 0.4); paste(img, HOOK3, 540, 1010 + HOOK3.shape[0] / 2 - 30 + 30 * (1 - q) + lift, 1.0, q * fa)
    if t >= HOOK_PILL_AT:
        k = back_out((t - HOOK_PILL_AT) / 0.25); paste(img, HOOK_PILL, 540, 1250 + lift, 0.7 + 0.3 * k, min(1, (t - HOOK_PILL_AT) / 0.1) * fa)


def rail(img, t, fa=1.0):
    if fa <= 0: return
    sub = img.copy(); _rail(sub, t); img[:] = img * (1 - fa) + sub * fa


def _rail(img, t):
    for i, x in enumerate(DOT_X):
        at = 1.05 + 0.08 * i
        if t < at: continue
        a = min(1, (t - at) / 0.15); sc = 0.6 + 0.4 * back_out((t - at) / 0.25)
        paste(img, DOT_OFF, x, RAIL_Y, sc, a)
        on = A_AT[i]
        if t >= on:
            p = ease((t - on) / 0.2); paste(img, DOT_ON, x, RAIL_Y, 1 + 0.25 * math.sin(min(1, (t - on) / 0.35) * math.pi), p)
            if t - on < 0.5: paste(img, GLOW, x, RAIL_Y, 0.45, 0.6 * (1 - (t - on) / 0.5))
        if i and t >= A_AT[i] - 0.15:              # gold line joins answered dots
            p = ease((t - (A_AT[i] - 0.15)) / 0.3)
            if True:
                xa, xb = DOT_X[i - 1] + 19, DOT_X[i - 1] + 19 + int((x - 19 - DOT_X[i - 1] - 19) * p)
                img[RAIL_Y - 2:RAIL_Y + 2, xa:xb] = np.array(GOLD, np.float32)


def question(img, t, i):
    t0 = Q_AT[i]; t1 = t0 + Q_LEN[i]
    if not (t0 - 0.01 <= t < t1 + 0.05): return
    out = ease((t - (t1 - OUT_DUR)) / OUT_DUR) if t > t1 - OUT_DUR else 0.0
    up = -140 * out ** 2; fa = 1 - out
    k = back_out((t - t0) / 0.25); paste(img, NPILL[i], 540, PILL_Y + up, 0.7 + 0.3 * k, min(1, (t - t0) / 0.1) * fa)
    q = ease((t - t0 - 0.05) / 0.4); qh = QSPR[i].shape[0]
    paste(img, QSPR[i], 540, Q_TOP + qh / 2 + 50 * (1 - q) + up, 1.0, q * fa)
    ta = A_AT[i] - 0.05
    if t >= ta:
        s = 1.18 - 0.18 * back_out((t - ta) / 0.2); a = min(1, (t - ta) / 0.07) * fa
        ah = ASPR[i].shape[0]; ay = A_TOP + ah / 2 + up
        paste(img, TICK, 540, A_TOP - 40 + up, 0.6 + 0.4 * back_out((t - ta) / 0.25), a)
        paste(img, ASPR[i], 540, ay + 30, s, a)
        if t - ta < 0.35: paste(img, GLOW, 540, A_TOP - 40 + up, 0.7, 0.7 * (1 - (t - ta) / 0.35))
        extra(img, t, i, ta, up, fa)


def extra(img, t, i, ta, up, fa):
    kind = QS[i][2]
    if kind == "chips":
        widths = [c.shape[1] for c in CHIPS]; gap = 16; x = 540 - (sum(widths) + gap * 4) / 2
        for j, (c, w) in enumerate(zip(CHIPS, widths)):
            at = ta + 0.45 + 0.12 * j
            if t >= at: paste(img, c, x + w / 2, EXTRA_Y + up, 0.6 + 0.4 * back_out((t - at) / 0.25), min(1, (t - at) / 0.1) * fa)
            x += w + gap
    elif kind == "bar":          # a status bar that moves but never finishes (no timeline promised)
        a = min(1, (t - ta - 0.3) / 0.2) * fa
        if a > 0:
            paste(img, BAR_TRACK, 540, EXTRA_Y + up, 1.0, a)
            p = 0.62 * ease((t - ta - 0.4) / 2.6) + 0.03 * math.sin((t - ta) * 3)
            x0 = 540 - BAR_W / 2 + 6; x1 = int(x0 + (BAR_W - 12) * max(0.0, p)); y = int(EXTRA_Y + up)
            if x1 > x0: img[y - 6:y + 6, int(x0):x1] = img[y - 6:y + 6, int(x0):x1] * (1 - a) + np.array(GOLD, np.float32) * a
            paste(img, GLOW, x1, y, 0.35, 0.5 * a * (0.6 + 0.4 * math.sin((t - ta) * 6)))
    elif kind == "titles":
        widths = [c.shape[1] for c in TITLES]; gap = 22; x = 540 - (sum(widths) + gap * 2) / 2
        for j, (c, w) in enumerate(zip(TITLES, widths)):
            at = ta + 0.5 + 0.25 * j
            if t >= at: paste(img, c, x + w / 2, EXTRA_Y + up, 0.6 + 0.4 * back_out((t - at) / 0.25), min(1, (t - at) / 0.1) * fa)
            x += w + gap
    elif kind == "move":
        ya = EXTRA_Y + up; xl, xr = 540 - 250, 540 + 250
        if t >= ta + 0.4: paste(img, PLACE_L, xl, ya, 0.6 + 0.4 * back_out((t - ta - 0.4) / 0.25), min(1, (t - ta - 0.4) / 0.1) * fa)
        if t >= ta + 1.3: paste(img, PLACE_R, xr, ya, 0.6 + 0.4 * back_out((t - ta - 1.3) / 0.25), min(1, (t - ta - 1.3) / 0.1) * fa)
        if t >= ta + 0.75:
            p = ease((t - ta - 0.75) / 0.55); a0 = xl + PLACE_L.shape[1] / 2 - 10; a1 = xr - PLACE_R.shape[1] / 2 + 10
            xe = int(a0 + (a1 - a0 - 24) * p); y = int(ya)
            img[y - 2:y + 3, int(a0):xe] = img[y - 2:y + 3, int(a0):xe] * (1 - fa) + np.array(GOLD, np.float32) * fa
            if p > 0.9: paste(img, ARROW, a1 - 14, ya, 1.0, fa * min(1, (p - 0.9) / 0.1))


def end_card(img, t):
    if t < END_AT: return
    kit.draw_logo(img, t)
    a = ease((t - END_AT - 1.0) / 0.5)
    if a > 0: paste(img, END_LINE, 540, 1040 + 20 * (1 - a), 1.0, a)


def frame(t):
    img = backdrop(t)
    hook(img, t)
    if t < END_AT + 0.5: rail(img, t, 1 - ease((t - END_AT + 0.2) / 0.4) if t > END_AT - 0.2 else 1.0)
    for i in range(5): question(img, t, i)
    end_card(img, t)
    return np.clip(img, 0, 255).astype(np.uint8)


def render(end, name):
    N = int(round(end * FPS))
    ff = subprocess.Popen([FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-framerate", str(FPS), "-i", "-",
                           "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", str(end),
                           "-c:v", "libx264", "-preset", "slow", "-crf", "14", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest",
                           "-movflags", "+faststart", str(OUT / f"{name}.mp4")], stdin=subprocess.PIPE)
    for i in range(N): ff.stdin.write(frame(i / FPS).tobytes())
    ff.stdin.close(); ff.wait(); print("wrote", OUT / f"{name}.mp4", N, "frames")


if __name__ == "__main__":
    if sys.argv[1] == "still":
        for x in sys.argv[2:]:
            t = float(x); Image.fromarray(frame(t)).save(QC / f"s_{t:05.2f}.jpg", quality=88)
        print("stills", sys.argv[2:])
    else: render(float(sys.argv[2]), sys.argv[3])
