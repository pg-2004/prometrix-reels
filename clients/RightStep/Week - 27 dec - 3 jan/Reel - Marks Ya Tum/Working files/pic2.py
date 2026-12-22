"""Presenter version picture: Omni clips (24 fps, 720x1280) -> one 1080x1920 30 fps clip with her own voice, plus an
animated end card that opens on the last frame (playbook/animated-end-card-clip.md).
Shots are (clip, from s, n output frames, zoom). zoom > 1 = punch-in, anchored near the top so her head stays in frame.
Each cut changes the framing, so the small jump between chained clips reads as an edit.
  python pic2.py sample out/pic2_sample.mp4
  python pic2.py full out/pic2_full.mp4"""
import subprocess, sys
from cast_paths import FFMPEG
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).parent; OUT = HERE / "out"; W, H, FPS = 1080, 1920, 30
VOICE_GAIN_DB = 1.0

SHOTS = {
    # opening sample: hook tight (cut in her pause at 3.0 s) / turn medium. Out: 0, 3.0 -> 10.0 (300 frames)
    "sample": [("mA", 0.0, 90, 1.25), ("mA", 3.0, 210, 1.12)],
    # FULL: hook tight / turn medium / relatable normal / proof 1 medium / numbers normal / promise tight / CTA medium.
    # Cuts sit in her pauses. Out: 0, 3.0, 9.9, 17.3, 26.967, 34.033, 37.167, card 40.933 -> 43.933 (1318 frames)
    "full": [("mA", 0.0, 90, 1.25), ("mA", 3.0, 207, 1.12), ("mB", 0.35, 222, 1.0), ("mC", 0.35, 290, 1.12),
             ("mD", 0.45, 212, 1.0), ("mE", 0.40, 94, 1.25), ("mE", 3.53, 113, 1.12)],
}
CARD_N = 90
BLUE = (88, 119, 209)            # RightStep #5877D1 (logo)
NAVY = (12, 22, 58)
TIMES, TIMES_B = "C:/Windows/Fonts/times.ttf", "C:/Windows/Fonts/timesbd.ttf"
SEGOE = "C:/Windows/Fonts/segoeui.ttf"


def starts(name):
    t, out = 0.0, []
    for clip, a, n, z in SHOTS[name]: out.append(round(t, 4)); t += n / FPS
    return out, round(t, 4)


def vf(zoom):
    if zoom == 1.0: return f"scale={W}:{H}:flags=lanczos,fps={FPS}"
    w, h = round(720 / zoom / 2) * 2, round(1280 / zoom / 2) * 2
    x, y = (720 - w) // 2, round((1280 - h) * 0.12)
    return f"crop={w}:{h}:{x}:{y},scale={W}:{H}:flags=lanczos,fps={FPS}"


def shots(name, out):
    sh = SHOTS[name]; ins, parts = [], []
    for i, (clip, a, n, z) in enumerate(sh):
        ins += ["-i", str(OUT / f"{clip}.mp4")]; b = a + n / FPS
        parts.append(f"[{i}:v]trim={a}:{b + 0.2},setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration=0.3,{vf(z)},trim=end_frame={n},setpts=PTS-STARTPTS,setsar=1[v{i}];"
                     f"[{i}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000,apad=whole_dur={n / FPS:.4f}[a{i}];")
    k = len(sh)
    graph = "".join(parts) + "".join(f"[v{i}][a{i}]" for i in range(k)) + f"concat=n={k}:v=1:a=1[v][a0];[a0]volume={VOICE_GAIN_DB}dB[a]"
    subprocess.run([FFMPEG, "-y", "-loglevel", "error", *ins, "-filter_complex", graph, "-map", "[v]", "-map", "[a]",
                    "-c:v", "libx264", "-crf", "14", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", str(out)], check=True)


# ---------- end card ----------
def clamp(x): return max(0.0, min(1.0, x))
def ease_out(x): x = clamp(x); return 1 - (1 - x) ** 3
def ease_in_out(x): x = clamp(x); return 3 * x * x - 2 * x * x * x
def back_out(x, s=1.9): x = clamp(x) - 1; return 1 + (s + 1) * x ** 3 + s * x ** 2


def text_img(txt, font, fill):
    l, t, r, b = font.getbbox(txt); im = Image.new("RGBA", (r - l + 8, b + 12), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((-l + 4, 0), txt, font=font, fill=fill); return im.crop(im.getbbox())


def paste(base, im, cx, cy, alpha=1.0, scale=1.0):
    if alpha <= 0 or scale <= 0: return
    if scale != 1.0: im = im.resize((max(1, round(im.width * scale)), max(1, round(im.height * scale))), Image.LANCZOS)
    if alpha < 1.0:
        a = im.getchannel("A").point(lambda v: round(v * alpha)); im = im.copy(); im.putalpha(a)
    base.alpha_composite(im, (round(cx - im.width / 2), round(cy - im.height / 2)))


def endcard(last_png, out):
    bg = Image.open(last_png).convert("RGB").resize((W, H)); blurs = {}
    logo = Image.open(HERE / "brand" / "rs_logo.png").convert("RGBA"); logo = logo.crop(logo.getbbox())
    logo = logo.resize((round(W * 0.46), round(logo.height * W * 0.46 / logo.width)), Image.LANCZOS)
    label = text_img("Start Career Assessment", ImageFont.truetype(TIMES_B, 66), (255, 255, 255, 255))
    bw, bh = label.width + 110, label.height + 66
    btn = Image.new("RGBA", (bw, bh), (0, 0, 0, 0)); ImageDraw.Draw(btn).rounded_rectangle((0, 0, bw - 1, bh - 1), radius=bh // 2, fill=BLUE + (255,))
    btn.alpha_composite(label, ((bw - label.width) // 2, (bh - label.height) // 2 - 4))
    url = text_img("rightstep.edumilestones.com", ImageFont.truetype(TIMES, 50), (235, 240, 255, 255))
    ai = text_img("Some scenes made with AI", ImageFont.truetype(SEGOE, 28), (170, 182, 214, 255))
    p = subprocess.Popen([FFMPEG, "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", f"{CARD_N / FPS:.4f}", "-c:v", "libx264", "-crf", "14",
                          "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", str(out)], stdin=subprocess.PIPE)
    for i in range(CARD_N):
        t = i / FPS
        k = ease_in_out((t - 0.05) / 0.55)                       # blur + navy tint
        r = round(28 * k)
        if r not in blurs: blurs[r] = bg.filter(ImageFilter.GaussianBlur(r)) if r else bg
        fr = Image.blend(blurs[r], Image.new("RGB", (W, H), NAVY), 0.8 * k).convert("RGBA")
        q = (t - 0.35) / 0.45                                    # logo pop
        paste(fr, logo, W / 2, H * 0.38, alpha=ease_out(q * 1.6), scale=0.72 + 0.28 * back_out(q))
        w = (t - 0.95) / 0.4                                     # button pop
        paste(fr, btn, W / 2, H * 0.655, alpha=ease_out(w * 1.8), scale=0.6 + 0.4 * back_out(w))
        u = ease_out((t - 1.25) / 0.4)                           # url + AI note rise in
        paste(fr, url, W / 2, H * 0.735 + 30 * (1 - u), alpha=u)
        paste(fr, ai, W / 2, H * 0.94, alpha=u)
        p.stdin.write(fr.convert("RGB").tobytes())
    p.stdin.close(); p.wait()


def render(name, out):
    body = OUT / f"pic2_{name}_body.mp4"; shots(name, body)
    if name == "sample": body.replace(out); print(out); return
    last = OUT / "pic2_last.png"; n = sum(s[2] for s in SHOTS[name])
    subprocess.run([FFMPEG, "-y", "-loglevel", "error", "-i", str(body), "-vf", f"select=eq(n\\,{n - 1})", "-fps_mode", "passthrough",
                    "-frames:v", "1", str(last)], check=True)
    card = OUT / "pic2_card.mp4"; endcard(last, card)
    subprocess.run([FFMPEG, "-y", "-loglevel", "error", "-i", str(body), "-i", str(card), "-filter_complex",
                    "[0:v][0:a][1:v][1:a]concat=n=2:v=1:a=1[v][a]", "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "14",
                    "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", str(out)], check=True)
    print(out, "starts", starts(name))


if __name__ == "__main__":
    render(sys.argv[1], HERE / sys.argv[2])
