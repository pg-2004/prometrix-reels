"""Picture of the Axiona "Agent red flags" reel, 30 fps, 1080x1920, timed from the picked voice takes (vo.json).
A made-up chat window: typing dots, a message pops in, a red flag stamps it as the true line is spoken; the chat leaves; end card.
  python flags.py still <t> [t...]   -> qc/s_<t>.jpg
  python flags.py render             -> out/pic.mp4 (4 workers)"""
import json, math, subprocess, sys
from functools import lru_cache
from multiprocessing import Pool
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from cast_paths import BACKEND, FFMPEG as FF
import endcard
HERE = Path(__file__).parent; W, H, FPS = 1080, 1920, 30
POP = str(BACKEND.parent / "src/assets/fonts/Poppins-SemiBold.ttf"); SERIF = str(BACKEND.parent / "src/assets/fonts/CastSerif-Regular.ttf")
NAVY, HI, GOLD, RED, WHITE = (3, 22, 52), (12, 44, 92), (219, 162, 51), (200, 69, 59), (255, 255, 255)
PICK = {"h": 1, "r1": 2, "r2": 2, "r3": 2, "turn": 2, "cta": 2}
VO = json.loads((HERE / "vo.json").read_text(encoding="utf-8"))
def tk(k): return next(e for e in VO[f"ishan_{k}"] if e["n"] == PICK[k])
def ln(k): return tk(k)["alignment"]["character_end_times_seconds"][-1]
def at(k, w):
    al = tk(k)["alignment"]; return al["character_start_times_seconds"]["".join(al["characters"]).rindex(w)]

# ── timing ──
V = {"h": 0.25}; MSG, FLAG = [], []
t = V["h"] + ln("h") + 0.3
for k, w in (("r1", "Job"), ("r2", "Licence"), ("r3", "पहले")):
    MSG.append(t); V[k] = t + 0.45; FLAG.append(V[k] + at(k, w) - 0.05); t = V[k] + ln(k) + 0.45
TURN = t; V["turn"] = TURN + 0.4; TURN2 = V["turn"] + at("turn", "हर") - 0.05
CARD = round((V["turn"] + ln("turn") + 0.4) * FPS) / FPS; V["cta"] = CARD + 0.35
END = round((V["cta"] + ln("cta") + 1.1) * FPS) / FPS
STOP = at("h", "रुक") + V["h"] - 0.05
CHAT = ["100% job guarantee!", "Licence pakka. Exam ki\ntension mat lo.", "Aaj hi payment kar do.\nDocuments baad mein."]
TRUE = ["Job hospital deta hai.", "Licence authority deti hai.", "Pehle likhit mein lijiye."]
PX, PY, PW, PH = 70, 300, 940, 985; BY = [470, 700, 990]; LINE_Y = 1440


def eo(x): x = min(1, max(0, x)); return 1 - (1 - x) ** 3
def back(x, s=1.7): x = min(1, max(0, x)) - 1; return 1 + (s + 1) * x ** 3 + s * x ** 2
@lru_cache(None)
def font(p, z): return ImageFont.truetype(p, z)


def rr(w, h, r, fill, outline=None, width=0):
    im = Image.new("RGBA", (w * 2, h * 2), fill[:3] + (0,))
    ImageDraw.Draw(im).rounded_rectangle((0, 0, w * 2 - 1, h * 2 - 1), r * 2, fill=fill, outline=outline, width=width * 2)
    return im.resize((w, h), Image.LANCZOS)


@lru_cache(None)
def words(txt, p, z, col):
    f = font(p, z); d = ImageDraw.Draw(Image.new("L", (1, 1))); b = d.multiline_textbbox((0, 0), txt, font=f, spacing=z * 0.28, align="center")
    im = Image.new("RGBA", (int(b[2] - b[0]) + 20, int(b[3] - b[1]) + 20), col + (0,))
    ImageDraw.Draw(im).multiline_text((10 - b[0], 10 - b[1]), txt, font=f, fill=col + (255,), spacing=z * 0.28, align="center"); return im


@lru_cache(None)
def bubble(i, red):
    f = font(POP, 54); b = ImageDraw.Draw(Image.new("L", (1, 1))).multiline_textbbox((0, 0), CHAT[i], font=f, spacing=14)
    w, h = int(b[2]) + 84, int(b[3]) + 62
    im = rr(w, h, 34, (238, 242, 248, 255), RED + (255,) if red else None, 7 if red else 0)
    ImageDraw.Draw(im).multiline_text((42, 26), CHAT[i], font=f, fill=NAVY, spacing=14); return im


@lru_cache(None)
def pill(txt):
    tx = words(txt, POP, 36, WHITE); im = rr(tx.width + 100, 76, 38, RED + (255,)); d = ImageDraw.Draw(im)
    d.line((40, 18, 40, 58), fill=WHITE, width=5); d.polygon([(42, 18), (68, 28), (42, 39)], fill=WHITE); im.alpha_composite(tx, (76, (76 - tx.height) // 2)); return im


@lru_cache(None)
def base():
    g = Image.radial_gradient("L").resize((2000, 2300)).crop((460, 270, 1540, 2190)).point(lambda v: max(0, 255 - round(v * 1.35)))
    im = Image.new("RGB", (W, H), NAVY); im.paste(Image.new("RGB", (W, H), HI), (0, 0), g); return im.convert("RGBA")


@lru_cache(None)
def panel():
    im = rr(PW, PH, 46, (16, 40, 78, 255), (52, 82, 128, 255), 2); d = ImageDraw.Draw(im)
    av = rr(84, 84, 42, (92, 116, 154, 255)); a = ImageDraw.Draw(av); a.ellipse((28, 16, 56, 44), fill=(222, 230, 242)); a.pieslice((14, 50, 70, 112), 180, 360, fill=(222, 230, 242))
    im.alpha_composite(av, (36, 26)); d.text((144, 32), "Agent", font=font(POP, 42), fill=WHITE); d.text((144, 84), "online", font=font(POP, 26), fill=(150, 170, 202))
    d.line((0, 136, PW, 136), fill=(52, 82, 128), width=2); return im


def put(im, sp, cx, cy, a=1.0, k=1.0):
    if a <= 0.01: return
    if abs(k - 1) > 0.004: sp = sp.resize((max(1, round(sp.width * k)), max(1, round(sp.height * k))), Image.BICUBIC)
    if a < 0.995: sp = sp.copy(); sp.putalpha(sp.getchannel("A").point(lambda v: round(v * a)))
    x, y = round(cx - sp.width / 2), round(cy - sp.height / 2); lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); lay.paste(sp, (x, y)); im.alpha_composite(lay)


def typing(im, t, y):
    b = rr(170, 92, 46, (238, 242, 248, 255)); d = ImageDraw.Draw(b)
    for j in range(3):
        o = 7 * max(0, math.sin(t * 9 - j * 0.9)); d.ellipse((38 + j * 36, 38 - o, 58 + j * 36, 58 - o), fill=(110, 128, 160))
    im.alpha_composite(b, (PX + 40, y))


def scene(t):
    im = base().copy(); q = eo((t - TURN) / 0.45)                       # the chat leaves at the turn
    if q < 1:
        c = Image.new("RGBA", (W, H), (0, 0, 0, 0)); c.alpha_composite(panel(), (PX, PY))
        nxt = next((i for i in range(3) if t < MSG[i]), None)
        if nxt is not None and (nxt == 0 or t > MSG[nxt] - 0.65): typing(c, t, BY[nxt])
        for i in range(3):
            if t < MSG[i]: continue
            red = t >= FLAG[i]; b = bubble(i, red); old = i < 2 and t >= MSG[i + 1]
            sh = 9 * math.sin((t - FLAG[i]) * 55) * max(0, 1 - (t - FLAG[i]) / 0.3) if red else 0
            k = 0.8 + 0.2 * back((t - MSG[i]) / 0.25)
            put(c, b, PX + 40 + b.width * k / 2 + sh, BY[i] + b.height / 2, eo((t - MSG[i]) / 0.12) * (0.5 if old else 1), k)
            if red:
                p = pill("RED FLAG"); u = (t - FLAG[i]) / 0.22
                put(c, p, min(PX + PW - 30 - p.width / 2, PX + 40 + b.width - 40), BY[i] + b.height + 22, eo(u * 2) * (0.6 if old else 1), 1.5 - 0.5 * back(u))
        if q > 0: c.putalpha(c.getchannel("A").point(lambda v: round(v * (1 - q)))); s = Image.new("RGBA", (W, H), (0, 0, 0, 0)); s.paste(c, (0, round(-220 * q * q))); c = s
        im.alpha_composite(c)
        if t < MSG[0]:                                                  # hook
            o = 1 - eo((t - MSG[0] + 0.25) / 0.25); put(im, words("Agent ye bole?", SERIF, 142, WHITE), 540, 790, o)
            if t >= STOP: put(im, words("Ruk jaiye.", SERIF, 142, GOLD), 540, 980, o * eo((t - STOP) / 0.15), 1.25 - 0.25 * eo((t - STOP) / 0.25))
        for i in range(3):
            e = MSG[i + 1] if i < 2 else TURN
            if FLAG[i] <= t < e + 0.1: a = eo((t - FLAG[i]) / 0.3); put(im, words(TRUE[i], SERIF, 92, WHITE), 540, LINE_Y + 30 * (1 - a), a * (1 - eo((t - e + 0.2) / 0.25)))
    if t >= V["turn"] - 0.1:
        a = eo((t - V["turn"] + 0.1) / 0.35); put(im, words("Vaade nahi.", SERIF, 136, WHITE), 540, 830 + 40 * (1 - a), a)
    if t >= TURN2:
        a = eo((t - TURN2) / 0.35); put(im, words("Har step clear.", SERIF, 136, GOLD), 540, 1010 + 40 * (1 - a), a)
        w = 380 * eo((t - TURN2 - 0.2) / 0.5); ImageDraw.Draw(im).rectangle((540 - w, 1112, 540 + w, 1118), fill=GOLD)
    return im.convert("RGB")


def one(i): return scene(i / FPS).tobytes()


if __name__ == "__main__":
    if sys.argv[1] == "times": print({k: round(v, 2) for k, v in V.items()}, "MSG", MSG, "FLAG", FLAG, "TURN", TURN, "CARD", CARD, "END", END)
    elif sys.argv[1] == "still":
        for x in sys.argv[2:]: scene(float(x)).save(HERE / f"qc/s_{float(x):05.2f}.jpg", quality=88)
    else:
        n = round(CARD * FPS); endcard.N = round(END * FPS) - n
        p = subprocess.Popen([FF, "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
            "-c:v", "libx264", "-crf", "15", "-preset", "fast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", str(HERE / "out/pic.mp4")], stdin=subprocess.PIPE)
        with Pool(4) as pool:
            for b in pool.imap(one, range(n), chunksize=8): p.stdin.write(b)
        for im in endcard.frames(scene((n - 1) / FPS)): p.stdin.write(im.tobytes())
        p.stdin.close(); p.wait(); print("frames", round(END * FPS))
