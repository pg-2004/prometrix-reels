"""Animated end card for v2. It starts on the exact last frame of shot E (her namaste), so the cut into it is invisible.
The frame then blurs into the brand's deep blue, the Achievers.Studio logo pops in, a yellow bar wipes under it,
and the tagline, "Podcast studio on rent" and a yellow BOOK YOUR SLOT button follow.
  python endcard.py   -> out/endcard.mp4 (1080x1920, 30 fps, 105 frames = 3.5 s, silent stereo track)"""
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).parent; OUT = HERE / "out"
FF = "d:/My Agent/CAST/backend/venv/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v7.1.exe"
W, H, FPS, N = 1080, 1920, 30, 105
LOGO = HERE / "brand" / "achievers_studio_logo.png"          # website wordmark (mic + ACHIEVERS.STUDIO)
ANTON = HERE / "fonts" / "Anton-Regular.ttf"; INTER = HERE / "fonts" / "Inter.ttf"
BLUE_DEEP, YELLOW = (6, 43, 115), (255, 201, 40)                # #062B73, #FFC928 (website brand)
E_LAST = 167                                                    # last 24 fps frame of cE used by the timeline (f0 8 + 160 - 1)


def clamp(x): return max(0.0, min(1.0, x))
def ease_out(x): x = clamp(x); return 1 - (1 - x) ** 3
def ease_in_out(x): x = clamp(x); return 3 * x * x - 2 * x * x * x
def back_out(x, s=1.9):
    x = clamp(x) - 1; return 1 + (s + 1) * x ** 3 + s * x ** 2


def last_frame():
    p = OUT / "cE_last.png"
    subprocess.run([FF, "-y", "-v", "error", "-i", str(OUT / "cE.mp4"), "-vf", f"select=eq(n\\,{E_LAST}),scale={W}:{H}:flags=lanczos",
                    "-frames:v", "1", str(p)], check=True)
    return Image.open(p).convert("RGB")


def text_img(txt, font, fill, spacing=0):
    if spacing:
        ws = [font.getbbox(c)[2] - font.getbbox(c)[0] if c != " " else font.size // 3 for c in txt]
        w = sum(ws) + spacing * (len(txt) - 1); h = font.size * 2
        im = Image.new("RGBA", (w + 4, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); x = 0
        for c, cw in zip(txt, ws):
            d.text((x - font.getbbox(c)[0], 0), c, font=font, fill=fill); x += cw + spacing
    else:
        l, t, r, b = font.getbbox(txt); im = Image.new("RGBA", (r - l + 4, b + 8), (0, 0, 0, 0))
        ImageDraw.Draw(im).text((-l + 2, 0), txt, font=font, fill=fill)
    return im.crop(im.getbbox())


def paste(base, im, cx, cy, alpha=1.0, scale=1.0):
    if alpha <= 0 or scale <= 0: return
    if scale != 1.0: im = im.resize((max(1, round(im.width * scale)), max(1, round(im.height * scale))), Image.LANCZOS)
    if alpha < 1.0:
        a = im.getchannel("A").point(lambda v: round(v * alpha)); im = im.copy(); im.putalpha(a)
    base.alpha_composite(im, (round(cx - im.width / 2), round(cy - im.height / 2)))


def main():
    bg = last_frame()
    blurs = {}
    logo = Image.open(LOGO).convert("RGBA"); logo = logo.crop(logo.getbbox())
    logo = logo.resize((round(W * 0.84), round(logo.height * W * 0.84 / logo.width)), Image.LANCZOS)
    tag = text_img("YOUR STORY. OUR STUDIO.", ImageFont.truetype(str(ANTON), 84), (255, 255, 255, 255))
    sub_font = ImageFont.truetype(str(INTER), 38); sub_font.set_variation_by_axes([600]) if hasattr(sub_font, "set_variation_by_axes") else None
    sub = text_img("PODCAST STUDIO ON RENT", sub_font, YELLOW + (255,), spacing=7)
    btn_font = ImageFont.truetype(str(ANTON), 64); label = text_img("BOOK YOUR SLOT", btn_font, BLUE_DEEP + (255,))
    bw, bh = label.width + 120, label.height + 64
    btn = Image.new("RGBA", (bw, bh), (0, 0, 0, 0)); ImageDraw.Draw(btn).rounded_rectangle((0, 0, bw - 1, bh - 1), radius=bh // 2, fill=YELLOW + (255,))
    btn.alpha_composite(label, ((bw - label.width) // 2, (bh - label.height) // 2))

    proc = subprocess.Popen([FF, "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                             "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", f"{N / FPS:.4f}",
                             "-c:v", "libx264", "-crf", "15", "-preset", "slow", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest",
                             str(OUT / "endcard.mp4")], stdin=subprocess.PIPE)
    for i in range(N):
        t = i / FPS
        k = ease_in_out((t - 0.25) / 0.6)                        # 0.25-0.85 s: blur + blue tint
        r = round(30 * k)
        if r not in blurs: blurs[r] = bg.filter(ImageFilter.GaussianBlur(r)) if r else bg
        frame = Image.blend(blurs[r], Image.new("RGB", (W, H), BLUE_DEEP), 0.78 * k).convert("RGBA")
        cy = H * 0.41
        p = (t - 0.55) / 0.45                                    # logo pop: 0.55-1.0 s
        paste(frame, logo, W / 2, cy, alpha=ease_out(p * 1.6), scale=0.72 + 0.28 * back_out(p))
        q = ease_out((t - 0.95) / 0.35)                          # yellow bar wipes out from the centre
        if q > 0:
            bar_w = round(W * 0.46 * q); ImageDraw.Draw(frame).rectangle((W / 2 - bar_w / 2, cy + logo.height / 2 + 34, W / 2 + bar_w / 2, cy + logo.height / 2 + 44), fill=YELLOW + (255,))
        u = ease_out((t - 1.1) / 0.4)                            # tagline rises in
        paste(frame, tag, W / 2, cy + logo.height / 2 + 130 + 40 * (1 - u), alpha=u)
        v = ease_out((t - 1.35) / 0.4)
        paste(frame, sub, W / 2, cy + logo.height / 2 + 225 + 30 * (1 - v), alpha=v)
        w = (t - 1.7) / 0.4                                      # button pops
        paste(frame, btn, W / 2, H * 0.665, alpha=ease_out(w * 1.8), scale=0.6 + 0.4 * back_out(w))
        proc.stdin.write(frame.convert("RGB").tobytes())
    proc.stdin.close(); proc.wait(); print("saved", OUT / "endcard.mp4", proc.returncode)


if __name__ == "__main__":
    main()
