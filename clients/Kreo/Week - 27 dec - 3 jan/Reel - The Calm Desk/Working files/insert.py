"""Full-frame insert of a real KreoPMS screen (9:16, 24 fps): the Register-patient window on Kreo ink navy, a slow camera move, a done-green chip.
Captures come from the KreoPMS explainer (demo fixtures, phone already blurred).
  pwenv python insert.py reg      -> out/ins_reg.mp4"""
import subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import cast_paths

HERE = Path(__file__).parent; CAP = HERE / "caps"; OUT = HERE / "out"
W, H, FPS = 1080, 1920, 24
NAVY, GREEN = (15, 43, 61), (23, 163, 95)
MODAL = (915, 50, 2283, 1682)                      # the Register-patient window in the 3200x1800 capture
WIN_W, WIN_X, WIN_Y = 1000, 40, 250
FONT = "C:/Windows/Fonts/segoeuib.ttf"


def ease(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
def lerp(a, b, k): return a + (b - a) * k


def modal(name): return Image.open(CAP / f"{name}.png").convert("RGB").crop(MODAL)


def window(src, z, cx, cy, win_h):
    """The part of the modal the camera sees: a WIN_W x win_h view, z = window px per source px."""
    sw, sh = src.size; win_h = round(win_h)
    vw, vh = WIN_W / z, win_h / z
    cx = min(max(cx, vw / 2), sw - vw / 2); cy = min(max(cy, vh / 2), sh - vh / 2)
    im = src.crop((round(cx - vw / 2), round(cy - vh / 2), round(cx + vw / 2), round(cy + vh / 2))).resize((WIN_W, win_h), Image.LANCZOS)
    return im


def chip(text):
    f = ImageFont.truetype(FONT, 46); tw = f.getbbox(text)[2]; w, h = tw + 150, 96
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), radius=h // 2, fill=GREEN + (255,))
    d.line([(44, 50), (58, 64), (84, 34)], fill="white", width=8, joint="curve")   # tick, drawn
    d.text((112, h / 2), text, font=f, fill="white", anchor="lm"); return im


def bg():
    im = Image.new("RGB", (W, H), NAVY); g = Image.new("L", (W, H), 0); ImageDraw.Draw(g).ellipse((-300, 100, W + 300, 1500), fill=60)
    return Image.composite(Image.new("RGB", (W, H), (32, 72, 96)), im, g.filter(ImageFilter.GaussianBlur(220)))


def compose(base, win, chip_im=None, chip_k=0.0):
    fr = base.copy(); wh = win.size[1]; WIN_Y = max(150, (1500 - wh) // 2)   # centred above the chip and the subtitle band
    sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).rounded_rectangle((WIN_X + 10, WIN_Y + 24, WIN_X + WIN_W + 10, WIN_Y + wh + 30), 30, fill=120)
    fr = Image.composite(Image.new("RGB", (W, H), (5, 15, 22)), fr, sh.filter(ImageFilter.GaussianBlur(28)))
    m = Image.new("L", win.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, WIN_W - 1, wh - 1), 26, fill=255)
    fr.paste(win, (WIN_X, WIN_Y), m)
    if chip_im is not None and chip_k > 0:
        k = ease(chip_k); c = chip_im.copy(); c.putalpha(c.getchannel("A").point(lambda a: int(a * k)))
        fr.paste(c, ((W - c.size[0]) // 2, int(WIN_Y + wh + 70 + 30 * (1 - k))), c)
    return fr


def reg():
    L = [modal("reg_1_listening").crop((0, 0, 1368, 1015)), modal("reg_1b_listening").crop((0, 0, 1368, 1015))]; F = modal("reg_3_filled_notoast")
    sw, sh = F.size; fit = WIN_W / sw; ZIN = 0.85; STRIP = (sw / 2, 221)
    H_L, H_F = 1015 * fit, sh * fit                           # the real window grows when the booking fields appear
    T_FILL, T_BACK, T_CHIP, END = 4.75, 5.0, 6.0, 8.25        # voice ends at 4.73 s into the insert (reel 13.13)
    base = bg(); ch = chip("Registered  ·  Booked 12:15 PM")
    for i in range(round(END * FPS)):
        t = i / FPS
        if t < T_FILL:                                        # listening: the mic bars move, camera eases in on the voice strip
            k = ease(t / 2.6); z = lerp(fit, ZIN, k); cy = lerp(1015 / 2, STRIP[1], k)
            yield compose(base, window(L[int(t / 0.35) % 2], z, STRIP[0], cy, H_L))
        else:                                                  # the form fills; camera eases back to the whole window, then the chip
            k = ease((t - T_BACK) / 1.6); z = lerp(ZIN, fit, k); cy = lerp(STRIP[1], sh / 2, k); wh = lerp(H_L, H_F, k)
            b = window(F, z, STRIP[0], cy, wh)
            win = Image.blend(window(L[0], ZIN, STRIP[0], STRIP[1], H_L), b, ease((t - T_FILL) / 0.25)) if t < T_BACK else b
            yield compose(base, win, ch, (t - T_CHIP) / 0.35)


def pan(cap, crop, end, chip_text, t_chip, focus, z_end, t_move=(0.2, 2.0)):
    """One real screen: a fixed window, the camera eases from the whole crop in on `focus` (crop px), then a done-green chip."""
    src = Image.open(CAP / f"{cap}.png").convert("RGB").crop(crop); sw, sh = src.size
    fit = WIN_W / sw; wh = sh * fit; base = bg(); ch = chip(chip_text)
    for i in range(round(end * FPS)):
        t = i / FPS; k = ease((t - t_move[0]) / (t_move[1] - t_move[0]))
        z = lerp(fit, z_end, k); cx = lerp(sw / 2, focus[0], k); cy = lerp(sh / 2, focus[1], k)
        yield compose(base, window(src, z, cx, cy, wh), ch, (t - t_chip) / 0.35)


def bill():   # Collect payment for Anjali Verma (demo), UPI picked; camera in on the bill lines and "Paid by"
    return pan("bill_2_upi", (1024, 48, 2176, 955), 2.85, "Bill sent on WhatsApp", 0.9, (576, 500), 0.95)


def rx():     # WhatsApp message log: Anjali Verma, 11:19 "Prescription after it's written", 11:21 "Bill after payment"
    return pan("wa_1_messages", (620, 480, 1960, 1060), 2.65, "Prescription sent on WhatsApp", 0.8, (560, 200), 0.85)


def rem():    # WhatsApp campaign: "Check-up due" list (checkup_recall template)
    return pan("wa_0", (640, 400, 2200, 1280), 2.65, "Check-up reminder on WhatsApp", 0.8, (560, 420), 0.75)


def end():    # end card on Kreo paper: logo, the line from Kreo's own film, one button, AI note
    PAPER, INK = (246, 247, 245), (18, 20, 23)
    logo = Image.open(HERE / "brand" / "KreoHealth_logo_redrawn.png").convert("RGBA")
    serif = ImageFont.truetype("C:/Windows/Fonts/times.ttf", 92); small = ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", 34)
    btn_f = ImageFont.truetype(FONT, 54)
    for i in range(round(5.15 * FPS)):
        t = i / FPS; fr = Image.new("RGB", (W, H), PAPER)
        k = ease(t / 0.6); lw = int(lerp(760, 860, k)); lg = logo.resize((lw, round(logo.size[1] * lw / logo.size[0])), Image.LANCZOS)
        lg.putalpha(lg.getchannel("A").point(lambda a: int(a * k))); fr.paste(lg, ((W - lw) // 2, 640 - lg.size[1] // 2), lg)
        d = ImageDraw.Draw(fr, "RGBA")
        k2 = ease((t - 0.8) / 0.5)
        if k2 > 0: d.text((W / 2, 900 + 20 * (1 - k2)), "Run your clinic by voice.", font=serif, fill=INK + (int(255 * k2),), anchor="mm")
        k3 = ease((t - 1.4) / 0.4)
        if k3 > 0:
            bw, bh, by = 620, 128, 1480
            d.rounded_rectangle(((W - bw) / 2, by, (W + bw) / 2, by + bh), radius=bh // 2, fill=NAVY + (int(255 * k3),))
            d.text((W / 2, by + bh / 2), "kreohealth.com", font=btn_f, fill=(255, 255, 255, int(255 * k3)), anchor="mm")
            d.text((W / 2, 1780), "Some scenes made with AI.", font=small, fill=(110, 116, 122, int(255 * k3)), anchor="mm")
        yield fr


if __name__ == "__main__":
    name = sys.argv[1]; out = OUT / f"ins_{name}.mp4"
    p = subprocess.Popen([cast_paths.FFMPEG, "-hide_banner", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-shortest", "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p",
                          "-c:a", "aac", str(out)], stdin=subprocess.PIPE)
    n = 0
    for fr in globals()[name](): p.stdin.write(fr.tobytes()); n += 1
    p.stdin.close(); p.wait(); print(out.name, n, "frames")
