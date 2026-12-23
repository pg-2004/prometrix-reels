"""Build the chain of stills: s0 = Clip 1b's settled frame with the crisp Class XII marksheet; each next still lays one more
prop document on the stack (tilted, lit like the real paper, with a soft shadow). Writes stills/s<k>_1080.png (overlays)
and stills/s<k>_720.png (Omni first/last frames), plus graphics/gfx/ov_s<k>.png (feathered crop of the stack for CAST).
Run from this folder with CAST's venv python."""
import numpy as np
from pathlib import Path
from PIL import Image, ImageFilter

HERE = Path(__file__).parent; G = HERE / "graphics" / "gfx"; OUT = HERE / "stills"; OUT.mkdir(exist_ok=True)
X0, Y0, X1, Y1 = 312, 657, 762, 1286           # the sheet in 1080x1920 (from Clip 1's blank sheet, 208-508 x 438-857 at 720)
SW, SH = X1 - X0, Y1 - Y0; CX, CY = (X0 + X1) / 2, (Y0 + Y1) / 2
CROP = (285, 625, 795, 1325)                    # overlay crop: the whole stack with room for tilts

# paper light from the blank sheet of the first clip (1.0 = brightest paper)
blank = Image.open(HERE / "qc" / "clip1_last.png").convert("L").resize((1080, 1920), Image.LANCZOS).crop((X0, Y0, X1, Y1))
LIGHT = np.asarray(blank).astype(float); LIGHT = np.clip(LIGHT / np.percentile(LIGHT, 95), 0.6, 1.02)


def layer(name, w, h, light=None):
    d = Image.open(G / f"doc_{name}.png").convert("RGB").resize((w, h), Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.5))
    a = np.asarray(d).astype(float)
    if light is None: light = np.full((h, w), 0.97)
    return Image.fromarray(np.clip(a * light[..., None], 0, 255).astype(np.uint8)).convert("RGBA")


def put(still, im, cx, cy, rot, shadow=70):
    im = im.rotate(rot, Image.BICUBIC, expand=True)
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); sh.putalpha(im.getchannel("A").point(lambda v: v * shadow // 255))
    pad = 24; canvas = Image.new("RGBA", (im.width + 2 * pad, im.height + 2 * pad), (0, 0, 0, 0))
    canvas.alpha_composite(sh, (pad + 3, pad + 5)); canvas = canvas.filter(ImageFilter.GaussianBlur(6)); canvas.alpha_composite(im, (pad, pad))
    still.alpha_composite(canvas, (int(cx - canvas.width / 2), int(cy - canvas.height / 2)))


def sheet(name, dx, dy, rot):
    return lambda st: put(st, layer(name, SW, SH, LIGHT), CX + dx, CY + dy, rot)


def id_and_photos(st):
    put(st, layer("idcard", 270, 170), CX - 55, CY + 150, -7, shadow=90)
    put(st, layer("photo", 96, 124), CX + 118, CY - 150, 5, shadow=90)
    put(st, layer("photo", 96, 124), CX + 150, CY - 118, 12, shadow=90)


STEPS = [("tc", sheet("tc", -7, 5, -1.6)), ("migration", sheet("migration", 6, -4, 1.3)),
         ("scorecard", sheet("scorecard", -4, 7, -0.9)), ("income", sheet("income", 5, 3, 1.7)), ("idphotos", id_and_photos)]


def feathered(img, edge=14):
    a = np.ones((img.height, img.width))
    r = np.linspace(0, 1, edge)
    a[:edge] *= r[:, None]; a[-edge:] *= r[::-1][:, None]; a[:, :edge] *= r[None]; a[:, -edge:] *= r[::-1][None]
    out = img.convert("RGBA"); out.putalpha(Image.fromarray((a * 255).astype(np.uint8))); return out


def save(k, st):
    st.convert("RGB").save(OUT / f"s{k}_1080.png")
    st.convert("RGB").resize((720, 1280), Image.LANCZOS).save(OUT / f"s{k}_720.png")
    feathered(st.crop(CROP)).save(G / f"ov_s{k}.png")


if __name__ == "__main__":
    st = Image.open(HERE / "qc" / "last_1080_doc.png").convert("RGBA"); save(0, st)
    for k, (name, fn) in enumerate(STEPS, 1):
        fn(st); save(k, st); print(k, name)
    c = CROP; print("overlay x %.4f y %.4f w %.4f" % ((c[0] + c[2]) / 2 / 1080, (c[1] + c[3]) / 2 / 1920, (c[2] - c[0]) / 1080))
