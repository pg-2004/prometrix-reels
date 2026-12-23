"""Picture of the Axiona Consulting "Three Voices" reel: three people take turns on camera (A presenter, B woman, C man).
30 fps, 1080x1920, frame by frame from the Omni clips (each made from that person's own first frame). A gold-edged wipe at every
turn, royal grade + navy vignette, badge top-left, three speaker dots top-right (the current speaker's is lit), subtitles with gold
keywords (word times from ElevenLabs forced alignment, align.py). Voices (stand-in takes, one per clip), bed and the CAST timeline: tl.py.
  python pic.py still <t> [t...]   python pic.py render <name>   python pic.py times"""
import json, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from cast_paths import FFMPEG as FF
import fx

HERE = Path(__file__).parent; OUT = HERE / "out"; QC = HERE / "qc"; QC.mkdir(exist_ok=True)
FPS, W, H = 30, 1080, 1920
SW, SH, SFPS = 720, 1280, 24
TIGHT, WIDE, MED = 1.22, 1.0, 1.12
TRANS = 0.40
BAKED = True

# who: 0 = A (presenter), 1 = B (woman), 2 = C (man). chunks: "*word*" = a gold keyword; (text, em) sets a bigger size.
TURNS = [
    {"clip": "a1", "who": 0, "take": "a1_riya_1", "in": 0.62, "out": 4.75, "framing": [(0.0, TIGHT, TIGHT + 0.04)],
     "chunks": [("*Three* *people* didn't turn up *today.*", 0.056), ("*Who* *covers* the *shift?*", 0.092)]},
    {"clip": "b1", "who": 1, "take": "b1_maya_1", "in": 0.55, "out": 6.95, "framing": [(0.0, WIDE, WIDE + 0.05)],
     "chunks": ["*Staff* *shortages.*", "*Delayed* *replacements.*", "*Attendance* *issues.*", "*Payroll* *chaos.*"]},
    {"clip": "c1", "who": 2, "take": "c1_nivaan_1", "in": 0.55, "out": 7.30, "framing": [(0.0, MED, MED + 0.04)],
     "chunks": ["Operations run *better*", "when your *workforce*", "is *organised.*", "That's what we do,", "at *Axiona* *Consulting.*"]},
    {"clip": "a2", "who": 0, "take": "a2_riya_1", "in": 0.55, "out": 6.80, "framing": [(0.0, MED, MED + 0.04)],
     "chunks": ["We handle *staffing*", "and *deployment,*", "*recruitment* and *replacements,*", "and *contract* *workforce.*"]},
    {"clip": "b2", "who": 1, "take": "b2_maya_1", "in": 0.55, "out": 6.20, "framing": [(0.0, TIGHT, TIGHT + 0.04)],
     "chunks": ["*Attendance* and *payroll,*", "*documentation* and *onboarding,*", "and *statutory* *compliance.*"]},
    {"clip": "c2", "who": 2, "take": "c2_nivaan_1", "in": 0.55, "out": 9.00, "framing": "c2",
     "chunks": ["And you get *one*", "*dedicated* *expert,*", "who handles *everything,*", "*end* *to* *end,*", "at a *cost* that *works*", "for your *business.*"]},
    {"clip": "a3", "who": 0, "take": "a3_riya_1", "in": 0.30, "out": 4.50, "framing": [(0.0, MED, MED + 0.06)],
     "chunks": ["Ongoing *manpower* *needs?*", "*Let's* *connect.*"]},
]
DISSOLVE = 0.5; ENDCARD = 3.0
SUB_Y, SUB_EM = 0.885, 0.072
GOLD = "#EEB534"
VO = {t["clip"]: t["take"] for t in TURNS}
WORDS = {t["clip"]: json.loads((OUT / "vo" / f"{t['take']}.words.json").read_text(encoding="utf-8")) for t in TURNS}

for tn in TURNS:
    if tn["framing"] == "c2":
        k = [w["start"] for w in WORDS[tn["clip"]]][12]
        tn["framing"] = [(0.0, WIDE, WIDE + 0.03), (k - 0.1, TIGHT, TIGHT + 0.03)]
t0 = 0.0
for tn in TURNS:
    tn["at"] = t0; t0 += tn["out"] - tn["in"]
END_AT = t0 - DISSOLVE
END = round((END_AT + ENDCARD) * FPS) / FPS
import endcard
VO_ITEMS = [(t["clip"], t["at"], t["in"], t["out"]) for t in TURNS]
TEXTS = []
TEXTS += [("Ongoing manpower needs?", END_AT + 0.9, END + 1, 0.60, 0.066, "#FFFFFF", {"shadow": False}),
          ("Let's connect", END_AT + 1.3, END + 1, 0.80, 0.066, "#001740", {"fx": "button", "bold": True}),
          ("Some scenes in this video were made with AI.", END_AT + 1.6, END + 1, 0.935, 0.026, "#9FB0CC", {"shadow": False})]


def at(clip, src):
    tn = next(t for t in TURNS if t["clip"] == clip); return tn["at"] + (src - tn["in"])


def wt(clip, i): return at(clip, WORDS[clip][i]["start"])


SLOW_END = wt("a1", 6) - 0.02            # the ticks stop on "Who covers the shift?"
PAIN_AT = [wt("b1", i) for i in (0, 2, 4, 6)]
TURN_AT = wt("c1", 0)
SERVICE_AT = [wt("a2", 2), wt("a2", 5), wt("a2", 9), wt("b2", 0), wt("b2", 3), wt("b2", 7)]


def build_subs():
    subs = []
    for tn in TURNS:
        c = tn["clip"]; ws = WORDS[c]; i = 0; chs = []
        for ch in tn["chunks"]:
            line, em = ch if isinstance(ch, tuple) else (ch, SUB_EM)
            words = []
            for tok in line.split():
                hl = tok.startswith("*"); words.append((tok.strip("*"), at(c, ws[i]["start"]), hl)); i += 1
            chs.append({"words": words, "a": words[0][1] - 0.10, "last_end": at(c, ws[i - 1]["end"]), "y": SUB_Y, "em": em})
        assert i == len(ws), f"{c}: {i} subtitle words vs {len(ws)} spoken"
        seg_end = tn["at"] + (tn["out"] - tn["in"])
        for k, ch in enumerate(chs):
            nxt = chs[k + 1]["a"] if k + 1 < len(chs) else seg_end - TRANS / 2
            ch["b"] = min(nxt, ch["last_end"] + (0.7 if k + 1 < len(chs) else 1.2))
        subs += chs
    return subs


SUBS = build_subs()
LOGO = HERE / "brand" / "badge_round.png"; LOGO_PLACE = dict(cx=150, cy=146, width=212)


def zoom_at(tn, src):
    fr = [f for f in tn["framing"] if f[0] <= src][-1]
    nxt = [f[0] for f in tn["framing"] if f[0] > src]
    a, b = max(fr[0], tn["in"]), (nxt[0] if nxt else tn["out"])
    return fr[1] + (fr[2] - fr[1]) * min(1, max(0, (src - a) / max(0.01, b - a)))


class Src:
    def __init__(self, clip):
        self.p = subprocess.Popen([FF, "-v", "error", "-i", str(OUT / f"{clip}.mp4"), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                                  stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        self.frames = {}; self.next = 0; self.last = None
    def get(self, i):
        while self.next <= i:
            b = self.p.stdout.read(SW * SH * 3)
            if len(b) < SW * SH * 3: break
            self.frames[self.next] = np.frombuffer(b, np.uint8).reshape(SH, SW, 3); self.last = self.next; self.next += 1
            for k in [k for k in self.frames if k < self.next - 3]: del self.frames[k]
        return self.frames.get(min(i, self.last))
    def close(self):
        self.p.stdout.close(); self.p.kill()


NAVY_D = np.array([0, 10, 30], np.float32); NAVY_L = np.array([4, 34, 86], np.float32)
_M = {}
def masks():
    if not _M:
        y = np.linspace(0, 1, H)[:, None]; x = np.linspace(0, 1, W)[None, :]
        top = np.clip(1 - y / 0.19, 0, 1) ** 1.2 * 0.80; bot = np.clip((y - 0.70) / 0.14, 0, 1) ** 1.2 * 0.88
        _M["shade"] = np.maximum(top, bot)[..., None].astype(np.float32)
        v = np.clip(np.sqrt(((x - 0.5) / 0.62) ** 2 + ((y - 0.40) / 0.66) ** 2) - 0.50, 0, 1)
        _M["vig"] = (v * 0.85)[..., None].astype(np.float32)
    return _M


def grade(a):
    lum = a.mean(2, keepdims=True)
    a = a * 0.92 + 0.08 * (lum * np.array([1.07, 0.99, 0.86], np.float32))
    sh = np.clip(1 - lum * 2.2, 0, 1)
    return a * (1 - 0.16 * sh) + (NAVY_L / 255) * 0.16 * sh


def person(src, tn, s):
    m = masks(); st = s * SFPS; i = int(st); f = st - i
    a = src.get(i).astype(np.float32); b = src.get(i + 1)
    img = a if b is None or f < 0.02 else a * (1 - f) + b.astype(np.float32) * f
    z = zoom_at(tn, s); cw, ch = SW / z, SH / z
    x0 = (SW - cw) / 2; y0 = min(SH - ch, (SH - ch) * 0.12)
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).resize((W, H), Image.LANCZOS, box=(x0, y0, x0 + cw, y0 + ch))
    out = grade(np.asarray(im, np.float32) / 255)
    out = out * (1 - m["vig"]) + (NAVY_D / 255) * m["vig"]
    out = out * (1 - m["shade"]) + (NAVY_D / 255) * m["shade"]
    return np.clip(out, 0, 1) * 255


def dots(img, who, k):
    """Three speaker dots, top-right. who = the current speaker; k = 0..1 progress of the hand-over from the previous one (during a wipe)."""
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    for j in range(3):
        cx, cy = 810 + j * 70, 146; lit = 1.0 if j == who else 0.0
        r = 13 + 6 * lit
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(238, 181, 52, 255) if lit else (238, 181, 52, 0), outline=(238, 181, 52, 255 if lit else 120), width=3)
    a = np.asarray(ov, np.float32) / 255
    img[:] = img * (1 - a[..., 3:4]) + a[..., :3] * 255 * a[..., 3:4]


class Renderer:
    def __init__(self): self.srcs = {}; self.keep = set()
    def src(self, clip, s):
        d = self.srcs.get(clip); i = int(s * SFPS)
        if d is None or i + 1 < d.next - 3:
            if d: d.close()
            d = self.srcs[clip] = Src(clip)
        for k in [k for k in self.srcs if k != clip and k not in self.keep]: self.srcs.pop(k).close()
        return d
    def seg(self, tn, t):
        clip_end = (SFPS * 6.0 - 1) / SFPS if False else None
        s = max(0.0, tn["in"] + (t - tn["at"]))
        return person(self.src(tn["clip"], s), tn, s)
    def frame(self, t):
        if t >= END_AT + DISSOLVE:
            img = endcard.frame(t - END_AT).astype(np.float32)
            for item in TEXTS: fx.draw_text(img, t, item)
            return np.clip(img, 0, 255).astype(np.uint8)
        i = max(k for k, tn in enumerate(TURNS) if tn["at"] <= t)
        cur = TURNS[i]; nxt = TURNS[i + 1] if i + 1 < len(TURNS) else None
        self.keep = {cur["clip"]} | ({nxt["clip"]} if nxt else set()) | ({TURNS[i - 1]["clip"]} if i else set())
        who = cur["who"]
        if nxt and t > nxt["at"] - TRANS / 2:
            p = (t - (nxt["at"] - TRANS / 2)) / TRANS; img = fx.wipe(self.seg(cur, t), self.seg(nxt, t), p); who = nxt["who"] if p > 0.5 else who
        elif i > 0 and t < cur["at"] + TRANS / 2:
            prv = TURNS[i - 1]; p = (t - (cur["at"] - TRANS / 2)) / TRANS; img = fx.wipe(self.seg(prv, t), self.seg(cur, t), p); who = cur["who"] if p > 0.5 else prv["who"]
        else:
            img = self.seg(cur, t)
        if t >= END_AT:                                            # last turn dissolves into the end card
            k = (t - END_AT) / DISSOLVE; k = k * k * (3 - 2 * k)
            img = img * (1 - k) + endcard.frame(t - END_AT).astype(np.float32) * k
        fade = 1 - min(1.0, max(0.0, (t - END_AT) / DISSOLVE))
        fx.draw_logo(img, LOGO, t, -10, min(1.0, t / 0.4) * fade, **LOGO_PLACE)
        if fade > 0.01: dots(img, who, 1.0)
        for ch in SUBS: fx.draw_sub(img, t, ch)
        for item in TEXTS: fx.draw_text(img, t, item)
        return np.clip(img, 0, 255).astype(np.uint8)
    def close(self):
        for d in self.srcs.values(): d.close()


def render(name):
    n = int(round(END * FPS)); r = Renderer()
    enc = subprocess.Popen([FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                            "-c:v", "libx264", "-crf", "14", "-preset", "slow", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
                            str(OUT / f"{name}.mp4")], stdin=subprocess.PIPE)
    for k in range(n): enc.stdin.write(r.frame(k / FPS).tobytes())
    enc.stdin.close(); enc.wait(); r.close(); print("wrote", OUT / f"{name}.mp4", n, "frames", f"{END:.3f}s")


def still(ts):
    for t in ts:
        r = Renderer(); Image.fromarray(r.frame(float(t))).save(QC / f"still_{t}.jpg", quality=90); r.close()


if __name__ == "__main__":
    if sys.argv[1] == "still": still(sys.argv[2:])
    elif sys.argv[1] == "render": render(sys.argv[2])
    elif sys.argv[1] == "times":
        for t in TURNS: print(t["clip"], f'{t["at"]:.2f}', t["in"], t["out"])
        print("END_AT", round(END_AT, 2), "END", END, "SLOW_END", round(SLOW_END, 2), [round(x, 2) for x in PAIN_AT])
