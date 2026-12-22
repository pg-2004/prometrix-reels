"""Animated end card for "Naya Saal, Naya Podcast" (from the Booking v2 card). It starts on the 24 fps frame after the last one
the timeline uses from shot G (her namaste), so the cut into it is invisible. The frame blurs into the brand's deep blue,
the Achievers.Studio logo pops in, a yellow bar wipes under it, then "NAYA SAAL. NAYA PODCAST.", "PODCAST STUDIO ON RENT",
the WhatsApp/call numbers and the address (both from the client, 18 Dec 2026), a yellow BOOK YOUR SLOT button
and a small "Some scenes made with AI" line.
  python endcard.py   -> out/endcard.mp4 (1080x1920, 30 fps, 135 frames = 4.5 s, silent stereo track)"""
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).parent; OUT = HERE / "out"
from cast_paths import FFMPEG as FF
W, H, FPS, N = 1080, 1920, 30, 135
LOGO = HERE / "brand" / "achievers_studio_logo.png"          # website wordmark (mic + ACHIEVERS.STUDIO)
ANTON = HERE / "fonts" / "Anton-Regular.ttf"; INTER = HERE / "fonts" / "Inter.ttf"
BLUE_DEEP, YELLOW = (6, 43, 115), (255, 201, 40)                # #062B73, #FFC928 (website brand)
G_NEXT = 188                                                    # cG: timeline uses 24 fps frames 0-187 (f0 0, 235 frames at 30 fps)


def clamp(x): return max(0.0, min(1.0, x))
def ease_out(x): x = clamp(x); return 1 - (1 - x) ** 3
def ease_in_out(x): x = clamp(x); return 3 * x * x - 2 * x * x * x
def back_out(x, s=1.9):
    x = clamp(x) - 1; return 1 + (s + 1) * x ** 3 + s * x ** 2


def last_frame():
    p = OUT / "cG_next.png"
    subprocess.run([FF, "-y", "-v", "error", "-i", str(OUT / "cG.mp4"), "-vf", f"select=eq(n\\,{G_NEXT}),scale={W}:{H}:flags=lanczos",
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
    logo = logo.resize((round(W * 0.78), round(logo.height * W * 0.78 / logo.width)), Image.LANCZOS)
    tag = text_img("NAYA SAAL. NAYA PODCAST.", ImageFont.truetype(str(ANTON), 82), (255, 255, 255, 255))
    sub_font = ImageFont.truetype(str(INTER), 36)
    sub = text_img("PODCAST STUDIO ON RENT", sub_font, YELLOW + (255,), spacing=7)
    lab = text_img("WHATSAPP / CALL", ImageFont.truetype(str(INTER), 32), YELLOW + (255,), spacing=5)
    phone = text_img("98990 91521  |  98992 71521", ImageFont.truetype(str(ANTON), 66), (255, 255, 255, 255))
    af = ImageFont.truetype(str(INTER), 38)
    addr1 = text_img("C-183, Ground Floor, Main Road,", af, (255, 255, 255, 235))
    addr2 = text_img("Ramprastha Colony, Ghaziabad 201011", af, (255, 255, 255, 235))
    ai = text_img("Some scenes made with AI", ImageFont.truetype(str(INTER), 26), (255, 255, 255, 150))
    btn_font = ImageFont.truetype(str(ANTON), 64); label = text_img("BOOK YOUR SLOT", btn_font, BLUE_DEEP + (255,))
    bw, bh = label.width + 120, label.height + 64
    btn = Image.new("RGBA", (bw, bh), (0, 0, 0, 0)); ImageDraw.Draw(btn).rounded_rectangle((0, 0, bw - 1, bh - 1), radius=bh // 2, fill=YELLOW + (255,))
    btn.alpha_composite(label, ((bw - label.width) // 2, (bh - label.height) // 2))

    proc = subprocess.Popen([FF, "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                             "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", f"{N / FPS:.4f}",
                             "-c:v", "libx264", "-crf", "15", "-preset", "slow", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest",
                             str(OUT / "endcard.mp4")], stdin=subprocess.PIPE)
    cy = H * 0.25
    for i in range(N):
        t = i / FPS
        k = ease_in_out((t - 0.2) / 0.6)                         # 0.2-0.8 s: blur + blue tint
        r = round(30 * k)
        if r not in blurs: blurs[r] = bg.filter(ImageFilter.GaussianBlur(r)) if r else bg
        frame = Image.blend(blurs[r], Image.new("RGB", (W, H), BLUE_DEEP), 0.82 * k).convert("RGBA")
        p = (t - 0.5) / 0.45                                     # logo pop
        paste(frame, logo, W / 2, cy, alpha=ease_out(p * 1.6), scale=0.72 + 0.28 * back_out(p))
        q = ease_out((t - 0.9) / 0.35)                           # yellow bar wipes out from the centre
        yb = cy + logo.height / 2 + 34
        if q > 0:
            bar_w = round(W * 0.46 * q); ImageDraw.Draw(frame).rectangle((W / 2 - bar_w / 2, yb, W / 2 + bar_w / 2, yb + 10), fill=YELLOW + (255,))
        u = ease_out((t - 1.05) / 0.4); paste(frame, tag, W / 2, yb + 110 + 40 * (1 - u), alpha=u)
        v = ease_out((t - 1.3) / 0.4); paste(frame, sub, W / 2, yb + 195 + 30 * (1 - v), alpha=v)
        x = ease_out((t - 1.6) / 0.4)                            # contact block
        paste(frame, lab, W / 2, H * 0.475 + 30 * (1 - x), alpha=x)
        paste(frame, phone, W / 2, H * 0.515 + 30 * (1 - x), alpha=x)
        y = ease_out((t - 1.85) / 0.4)
        paste(frame, addr1, W / 2, H * 0.575 + 30 * (1 - y), alpha=y)
        paste(frame, addr2, W / 2, H * 0.603 + 30 * (1 - y), alpha=y)
        w = (t - 2.15) / 0.4                                     # button pops
        paste(frame, btn, W / 2, H * 0.695, alpha=ease_out(w * 1.8), scale=0.6 + 0.4 * back_out(w))
        z = ease_out((t - 2.4) / 0.4); paste(frame, ai, W / 2, H * 0.765, alpha=z)
        proc.stdin.write(frame.convert("RGB").tobytes())
    proc.stdin.close(); proc.wait(); print("saved", OUT / "endcard.mp4", proc.returncode)


if __name__ == "__main__":
    main()
