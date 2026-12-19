"""Picture of the Axiona Consultancy "Workforce Partner" reel, FULL v1: the presenter (the client's own photo, animated by Omni) runs it.
30 fps, 1080x1920, rendered frame by frame from the Omni clips p1..p5 (each made from her original photo fP.png), then the animated
end card (endcard.py) after a dissolve. The framing changes at every cut (tight 1.22 / wide 1.0 / medium 1.12) so the pose reset reads
as an edit. Royal grade, navy vignette, navy shades top (logo) and bottom (words).
Texts, logo, voices (one stand-in take per clip, trimmed like its picture) and the bed are added in CAST (tl.py).
The 10 s sample version is pic_sample10.py; the clockwork opening is pic_clock.py.
  python pic.py still <t> [t...]   -> qc/still_<t>.jpg
  python pic.py render <name>      -> out/<name>.mp4 (length END)"""
import subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image
from cast_paths import FFMPEG as FF
import endcard

HERE = Path(__file__).parent; OUT = HERE / "out"; QC = HERE / "qc"; QC.mkdir(exist_ok=True)
FPS, W, H = 30, 1080, 1920
SW, SH, SFPS = 720, 1280, 24
TIGHT, WIDE, MED = 1.22, 1.0, 1.12

# ---- the cut list: clip, source in/out (s), framings [(from source time, zoom start, zoom end)] ----
# speech segments (stand-in takes, speech.py):
#   p1 "One empty shift" .83-1.60 | "and your whole operation slows down" 1.92-3.73 | "Staff shortages" 4.86-5.93 | "Delayed replacements" 6.40-7.53
#      | "Attendance issues" 7.84-8.80 | "Payroll chaos" 9.09-10.0
#   p2b "Operations run better when your workforce is organised" .95-4.14 | "That's what we do, at Axiona Consulting" 4.84-7.42
#       (p2b replaced p2, which said "Consultancy": the brand is Axiona CONSULTING, user 19 Dec)
#   exact word times: out/vo/<take>.words.json (align.py, ElevenLabs forced alignment)
#   p3 "We handle staffing and deployment" .50-2.09 | "Recruitment and replacements" 2.39-3.68 | "Contract workforce" 3.90-4.83
#      | "Attendance and payroll" 5.09-6.15 | "Documentation and onboarding" 6.48-7.97 | "And statutory compliance" 8.30-9.52
SEGS = [
    {"clip": "p1", "in": 0.55, "out": 9.99, "framing": [(0.0, TIGHT, TIGHT + 0.03), (4.78, WIDE, WIDE + 0.04)]},
    {"clip": "p2b", "in": 0.72, "out": 7.70, "framing": [(0.0, MED, MED + 0.04)]},
    {"clip": "p3", "in": 0.30, "out": 9.72, "framing": [(0.0, WIDE, WIDE + 0.03)], "inset": True},   # gold-framed portrait: the list sits below her, off her hands
    {"clip": "p4", "in": None, "out": None, "framing": None},      # filled below
    {"clip": "p5", "in": None, "out": None, "framing": None},
]
P4 = {"in": 0.32, "out": 9.40, "split": 5.40}         # p4 "And you get one dedicated expert, who handles everything, end to end" .55-4.91 | "Smooth operations... at a cost that works for your business" 5.81-9.12
P5 = {"in": 0.45, "out": 4.60}                        # p5 "Ongoing manpower needs?" .72-1.85 | "Let's connect" 2.46-2.97, then a smile and nod
SEGS[3].update({"in": P4["in"], "out": P4["out"], "framing": [(0.0, WIDE, WIDE + 0.03), (P4["split"], TIGHT, TIGHT + 0.03)]})   # wide keeps her raised hand clear of the label; push in on "Smooth operations"
SEGS[4].update({"in": P5["in"], "out": P5["out"], "framing": [(0.0, MED, MED + 0.07)]})
DISSOLVE = 0.5                                        # last clip -> end card
ENDCARD = 3.0

# output start of each segment
t0 = 0.0
for sg in SEGS:
    sg["at"] = t0; t0 += sg["out"] - sg["in"]
END_AT = t0 - DISSOLVE                                # end card starts (dissolve begins)
END = round((END_AT + ENDCARD) * FPS) / FPS


def at(clip, src):
    """Output time of a moment in a clip's source."""
    sg = next(s for s in SEGS if s["clip"] == clip); return sg["at"] + (src - sg["in"])


# voices: one stand-in take per clip, placed at the segment start, trimmed like the picture
VO = {"p1": "p1_riya_2", "p2b": "p2b_riya_1", "p3": "p3_riya_1", "p4": "p4_riya_1", "p5": "p5_riya_1"}
VO_ITEMS = [(sg["clip"], sg["at"], sg["in"], sg["out"]) for sg in SEGS]

import json as _json
WORDS = {c: _json.loads((OUT / "vo" / f"{VO[c]}.words.json").read_text(encoding="utf-8")) for c in VO}
def wt(clip, i): return at(clip, WORDS[clip][i]["start"])          # output time of word i of a clip's take

# bed cues
SLOW_END = at("p1", 3.15)
TURN_AT = wt("p2b", 0)
PAIN_AT = [wt("p1", i) for i in (9, 11, 13, 15)]                     # Staff, Delayed, Attendance, Payroll
SERVICE_AT = [wt("p3", i) for i in (0, 5, 8, 10, 13, 16)]            # We(handle staffing), Recruitment, Contract, Attendance, Documentation, And(statutory)

GOLD = "#EEB534"; WHITE = "#FFFFFF"
NUM = ["I", "II", "III", "IV", "V", "VI"]
BAKED = True                                      # texts and logo are animated inside the picture (fx.py): CAST text items can't animate

# ---- subtitles: what she says, phrase by phrase; *word* = a main word, it turns gold with a pop as she says it ----
CHUNKS = {
    "p1": ["One *empty* *shift...*", "and your *whole* *operation*", "*slows* *down.*", "*Staff* *shortages.*", "*Delayed* *replacements.*",
           "*Attendance* *issues.*", "*Payroll* *chaos.*"],
    "p2b": ["Operations run *better*", "when your *workforce*", "is *organised.*", "That's what we do,", "at *Axiona* *Consulting.*"],
    "p3": ["We handle *staffing*", "and *deployment.*", "*Recruitment* and *replacements.*", "*Contract* *workforce.*", "*Attendance* and *payroll.*",
           "*Documentation* and *onboarding.*", "And *statutory* *compliance.*"],
    "p4": ["And you get *one*", "*dedicated* *expert,*", "who handles *everything,*", "*end* *to* *end.*", "*Smooth* *operations...*",
           "at a *cost* that *works*", "for your *business.*"],
    "p5": ["Ongoing *manpower* *needs?*", "Let's *connect.*"],
}
SUB_Y, SUB_Y_INSET, SUB_EM = 0.885, 0.915, 0.072


def build_subs():
    subs = []
    for sg in SEGS:
        c = sg["clip"]; ws = WORDS[c]; i = 0; chs = []
        for line in CHUNKS[c]:
            toks = line.split(); words = []
            for tok in toks:
                hl = tok.startswith("*"); text = tok.strip("*")
                words.append((text, at(c, ws[i]["start"]), hl)); i += 1
            chs.append({"words": words, "a": words[0][1] - 0.10, "last_end": at(c, ws[i - 1]["end"]),
                        "y": SUB_Y_INSET if sg.get("inset") else SUB_Y, "em": 0.066 if sg.get("inset") else SUB_EM})
        assert i == len(ws), f"{c}: {i} subtitle words vs {len(ws)} spoken"
        seg_end = sg["at"] + (sg["out"] - sg["in"])
        for k, ch in enumerate(chs):
            nxt = chs[k + 1]["a"] if k + 1 < len(chs) else seg_end - TRANS / 2
            ch["b"] = min(nxt, ch["last_end"] + 0.7) if k + 1 < len(chs) else min(nxt, ch["last_end"] + 1.2)
        subs += chs
    return subs


TRANS = 0.40                                      # gold-edged wipe at every clip-to-clip cut, centred on the cut
SUBS = build_subs()
# other animated texts: the numerals over the services, and the end card (text, start, end, y, em, colour, kw)
TEXTS = []
for k in range(6):
    a_ = SERVICE_AT[k] - 0.10; b_ = (SERVICE_AT[k + 1] - 0.10) if k < 5 else SEGS[3]["at"] - TRANS / 2
    TEXTS.append((NUM[k], a_, b_, 0.858, 0.046, GOLD, {"fx": "num", "shadow": False, "bold": True}))
TEXTS += [("Ongoing manpower needs?", END_AT + 0.9, END + 1, 0.60, 0.066, WHITE, {"shadow": False}),
          ("Let's connect", END_AT + 1.3, END + 1, 0.80, 0.066, "#001740", {"fx": "button", "bold": True}),
          ("Some scenes in this video were made with AI.", END_AT + 1.6, END + 1, 0.935, 0.026, "#9FB0CC", {"shadow": False})]
LOGO_GLINT_AT = wt("p2b", 13)                     # on "Axiona"
LOGO = HERE / "brand" / "badge_round.png"         # the round AXIONA CONSULTING badge (client's file, 19 Dec)
LOGO_PLACE = dict(cx=150, cy=146, width=212)      # top-left badge, ~0.2 wide


def _zoom_raw(sg, src):
    fr = [f for f in sg["framing"] if f[0] <= src][-1]
    nxt = [f[0] for f in sg["framing"] if f[0] > src]
    a, b = max(fr[0], sg["in"]), (nxt[0] if nxt else sg["out"])
    return fr[1] + (fr[2] - fr[1]) * min(1, max(0, (src - a) / max(0.01, b - a)))


REFRAME = 0.45
def zoom_at(sg, src):
    """Framing changes inside one clip glide (ease-in-out, 0.45 s) instead of jumping."""
    z = _zoom_raw(sg, src)
    for f in sg["framing"][1:]:
        if f[0] <= src < f[0] + REFRAME:
            prev = _zoom_raw(sg, f[0] - 0.001); k = (src - f[0]) / REFRAME; k = k * k * (3 - 2 * k)
            return prev + (z - prev) * k
    return z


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
        top = np.clip(1 - y / 0.19, 0, 1) ** 1.2 * 0.80
        bot = np.clip((y - 0.70) / 0.14, 0, 1) ** 1.2 * 0.88
        _M["shade"] = np.maximum(top, bot)[..., None].astype(np.float32)
        _M["shade_top"] = top[..., None].astype(np.float32) * np.ones((1, W, 1), np.float32)
        v = np.clip(np.sqrt(((x - 0.5) / 0.62) ** 2 + ((y - 0.40) / 0.66) ** 2) - 0.50, 0, 1)
        _M["vig"] = (v * 0.85)[..., None].astype(np.float32)
    return _M


def grade(a):
    lum = a.mean(2, keepdims=True)
    a = a * 0.92 + 0.08 * (lum * np.array([1.07, 0.99, 0.86], np.float32))
    sh = np.clip(1 - lum * 2.2, 0, 1)
    return a * (1 - 0.16 * sh) + (NAVY_L / 255) * 0.16 * sh


def presenter(src, sg, s):
    m = masks(); st = s * SFPS; i = int(st); f = st - i
    a = src.get(i).astype(np.float32); b = src.get(i + 1)
    img = a if b is None or f < 0.02 else a * (1 - f) + b.astype(np.float32) * f
    z = zoom_at(sg, s); cw, ch = SW / z, SH / z
    x0 = (SW - cw) / 2; y0 = min(SH - ch, (SH - ch) * 0.12)          # head stays ~12 % from the top in punch-ins
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).resize((W, H), Image.LANCZOS, box=(x0, y0, x0 + cw, y0 + ch))
    out = grade(np.asarray(im, np.float32) / 255)
    out = out * (1 - m["vig"]) + (NAVY_D / 255) * m["vig"]
    sh = m["shade_top"] if sg.get("inset") else m["shade"]          # nothing sits over her in the inset: no bottom shade
    out = out * (1 - sh) + (NAVY_D / 255) * sh
    out = np.clip(out, 0, 1) * 255
    if sg.get("inset"): out = inset(out, s - sg["in"])
    return out


INSET_SCALE, INSET_TOP, INSET_IN = 0.70, 262, 0.45
def inset(full, t):
    """She eases back (0.45 s) into a gold-framed portrait under the logo, on navy; the services list sits in the clean band below."""
    import prep
    if "navy" not in _M: _M["navy"] = np.asarray(prep.navy_bg(), np.float32)
    k = min(1.0, max(0.0, t / INSET_IN)); k = 1 - (1 - k) ** 3
    sc = 1 - (1 - INSET_SCALE) * k; w, h = int(round(W * sc)), int(round(H * sc))
    x0 = (W - w) // 2; y0 = int(round(INSET_TOP * k))
    small = np.asarray(Image.fromarray(full.astype(np.uint8)).resize((w, h), Image.LANCZOS), np.float32)
    img = _M["navy"].copy(); img[y0:y0 + h, x0:x0 + w] = small
    if k > 0.05:                                                     # thin gold double frame, fading in
        gold = np.array([238, 181, 52], np.float32); dgold = np.array([150, 112, 36], np.float32)
        for off, col, th in ((10, gold, 2), (16, dgold, 1)):
            a = k
            xa, ya, xb, yb = x0 - off, y0 - off, x0 + w + off, y0 + h + off
            for (r0, r1, c0, c1) in ((ya, ya + th, xa, xb), (yb - th, yb, xa, xb), (ya, yb, xa, xa + th), (ya, yb, xb - th, xb)):
                r0, r1, c0, c1 = max(0, r0), min(H, r1), max(0, c0), min(W, c1)
                img[r0:r1, c0:c1] = img[r0:r1, c0:c1] * (1 - a) + col * a
    return img


class Renderer:
    def __init__(self): self.srcs = {}; self.keep = set()
    def src(self, clip, s):
        """One decoder per clip; reopened if asked to go backwards."""
        d = self.srcs.get(clip); i = int(s * SFPS)
        if d is None or i + 1 < d.next - 3:
            if d: d.close()
            d = self.srcs[clip] = Src(clip)
        for k in [k for k in self.srcs if k != clip and k not in self.keep]: self.srcs.pop(k).close()
        return d
    def seg_frame(self, sg, t):
        clip_end = (SFPS * 10.03 - 1) / SFPS
        s = min(max(0.0, sg["in"] + (t - sg["at"])), clip_end)
        return presenter(self.src(sg["clip"], s), sg, s)
    def frame(self, t):
        import fx
        if t >= END_AT + DISSOLVE: img = endcard.frame(t - END_AT).astype(np.float32)
        else:
            i = max(k for k, sg in enumerate(SEGS) if sg["at"] <= t)
            nxt = SEGS[i + 1] if i + 1 < len(SEGS) else None; cur = SEGS[i]
            self.keep = {cur["clip"]} | ({nxt["clip"]} if nxt else set()) | ({SEGS[i - 1]["clip"]} if i else set())
            if nxt and t > nxt["at"] - TRANS / 2:                         # wipe starts before the cut
                p = (t - (nxt["at"] - TRANS / 2)) / TRANS
                img = fx.wipe(self.seg_frame(cur, t), self.seg_frame(nxt, t), p)
            elif i > 0 and t < cur["at"] + TRANS / 2:                    # ... and ends after it
                prv = SEGS[i - 1]; p = (t - (cur["at"] - TRANS / 2)) / TRANS
                img = fx.wipe(self.seg_frame(prv, t), self.seg_frame(cur, t), p)
            else:
                img = self.seg_frame(cur, t)
            if t >= END_AT:                                            # dissolve into the end card
                k = (t - END_AT) / DISSOLVE; k = k * k * (3 - 2 * k)
                img = img * (1 - k) + endcard.frame(t - END_AT).astype(np.float32) * k
        if t < END_AT + DISSOLVE:                                      # logo top-left (fades in, glints on the brand name, out with the dissolve)
            op = min(1.0, t / 0.5) * (1 - min(1.0, max(0.0, (t - END_AT) / DISSOLVE)))
            fx.draw_logo(img, LOGO, t, LOGO_GLINT_AT, op, **LOGO_PLACE)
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
        for sg in SEGS: print(sg["clip"], f'{sg["at"]:.2f}', sg["in"], sg["out"])
        print("END_AT", round(END_AT, 2), "END", END)
