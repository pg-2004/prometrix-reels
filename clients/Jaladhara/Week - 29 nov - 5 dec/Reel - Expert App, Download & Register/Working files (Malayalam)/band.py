"""Malayalam version of the Jaladhaara Expert reel: redraw the bottom strip of the original animation (background,
phone shadow, subtitles, close/CTA line) with Malayalam text, using the same stage code, then paste it over the original.

First recreate the original frames (deleted to save space):
  ffmpeg -i out/anim_hindi.mp4 -vsync 0 -q:v 1 out/orig/f%04d.png

  python band.py fit <H.phone candidates...>     -> how well a text-free strip matches the original (frames 140-220)
  python band.py stills <t...>                   -> out/band_<t>.png (full frame) to look at
  python band.py check                           -> text-free strip vs original over the whole reel (non-text rows)
  python band.py render                          -> out/band/*.png for every frame, then out/anim_ml.mp4

Times are seconds of the animation clip (frame i = i/30). The phone's moves must match the original exactly:
HOOK.phone = 4.9 and CLOSE.bas = 49.70 (both fitted against the original frames), CTA.at = 53.10."""
import asyncio, json, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image
from playwright.async_api import async_playwright

HERE = Path(__file__).parent
PAGE = (HERE / "stage" / "band.html").resolve().as_uri()
OUT = HERE / "out"
FF = "d:/My Agent/CAST/backend/venv/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v7.1.exe"
Y0 = 1612                      # the strip starts just under the phone (phone body ends at y 1606) ...
Y_LATE, T_LATE = 1500, 49.2    # ... and higher once the phone steps back for the close (its bottom rises to ~1474)
def y0(i): return Y_LATE if i / 30 >= T_LATE else Y0
N = 1740                       # frames in the original clip (58.0 s)
TEXT_ROWS = (1590, 1830)       # rows any subtitle / close line can touch


def data(h_phone=4.9, subs=None, text=None, cta_download=99.0):
    t = {"hookQ": "", "hookJ": "", "close": "", "cta": "", "eLab": "", "btn": "", "chip": ""}
    t.update(text or {})
    return {"END": 58.0, "EVENTS": [{"to": "w1", "type": "show", "at": h_phone}, {"to": "wend", "type": "show", "at": 49.2}], "TAPS": [], "TICKS": [], "RINGS": [],
            "TITLES": [], "SUBS": subs or [], "SUCCESS": 999, "CLOSE": {"bas": 49.70},
            "CTA": {"at": 53.10, "download": cta_download, "name": 99.0},
            "HOOK": {"q": 99.0, "join": 99.0, "phone": h_phone}, "STEPS": 5, "TEXT": t, "STEP_ON": 99.0}


async def open_page(p, d):
    (HERE / "stage" / "data.js").write_text("window.DATA = " + json.dumps(d, ensure_ascii=False) + ";\n", encoding="utf-8")
    b = await p.chromium.launch(channel="chrome", args=["--force-color-profile=srgb", "--disable-gpu-vsync"])
    pg = await (await b.new_context(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)).new_page()
    await pg.goto(PAGE, wait_until="networkidle")
    await pg.evaluate("Promise.all([document.fonts.load(\"40px 'Instrument Serif'\"), document.fonts.load(\"italic 40px 'Instrument Serif'\"),"
                      " document.fonts.load(\"40px 'Noto Serif Malayalam'\", 'മലയാളം'), document.fonts.load(\"500 40px 'Noto Serif Malayalam'\", 'മലയാളം')])")
    await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(400)
    ok = await pg.evaluate("[document.fonts.check(\"40px 'Instrument Serif'\"), document.fonts.check(\"40px 'Noto Serif Malayalam'\", 'മ')]")
    if not all(ok): raise SystemExit(f"fonts not loaded {ok}")
    return b, pg


async def strip(pg, i, top=None):
    top = y0(i) if top is None else top
    await pg.evaluate(f"render({i / 30})")
    png = await pg.screenshot(type="png", clip={"x": 0, "y": top, "width": 1080, "height": 1920 - top})
    import io
    return np.asarray(Image.open(io.BytesIO(png)).convert("RGB")).astype(np.int16)


def orig(i, top=None):
    top = y0(i) if top is None else top
    return np.asarray(Image.open(OUT / "orig" / f"f{i + 1:04d}.png").convert("RGB"))[top:].astype(np.int16)


def mask_rows(top=Y0):
    r = np.ones(1920 - top, bool); r[max(0, TEXT_ROWS[0] - top):TEXT_ROWS[1] - top] = False; return r


async def fit(cands):
    rows = mask_rows()
    async with async_playwright() as p:
        for h in cands:
            b, pg = await open_page(p, data(h)); errs = []
            for i in range(140, 222, 4):
                errs.append(np.abs(await strip(pg, i) - orig(i))[rows].mean())
            await b.close(); print(h, "mean %.2f max %.2f" % (np.mean(errs), np.max(errs)), flush=True)


async def check(h):
    rows = mask_rows(); worst = []
    async with async_playwright() as p:
        b, pg = await open_page(p, data(h))
        for i in range(0, N, 5):
            e = np.abs(await strip(pg, i) - orig(i))[mask_rows(y0(i))].mean(); worst.append((round(e, 2), i))
        await b.close()
    worst.sort(reverse=True); print("worst", worst[:12]); print("median", np.median([w[0] for w in worst]))


async def stills(d, ts):
    async with async_playwright() as p:
        b, pg = await open_page(p, d)
        for t in ts:
            i = round(float(t) * 30); s = (await strip(pg, i)).astype(np.uint8)
            full = np.asarray(Image.open(OUT / "orig" / f"f{i + 1:04d}.png").convert("RGB")).copy(); full[y0(i):] = s
            Image.fromarray(full).save(OUT / f"band_{t}.png")
        await b.close()


async def render(d, name="anim_ml"):
    ff = subprocess.Popen([FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-framerate", "30", "-i", "-",
                           "-c:v", "libx264", "-preset", "slow", "-crf", "14", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
                           str(OUT / f"{name}.mp4")], stdin=subprocess.PIPE)
    async with async_playwright() as p:
        b, pg = await open_page(p, d)
        for i in range(N):
            full = np.asarray(Image.open(OUT / "orig" / f"f{i + 1:04d}.png").convert("RGB")).copy()
            full[y0(i):] = (await strip(pg, i)).astype(np.uint8)
            ff.stdin.write(full.tobytes())
            if i % 150 == 0: print("frame", i, "/", N, flush=True)
        await b.close()
    ff.stdin.close(); ff.wait(); print("wrote", name)


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "fit": asyncio.run(fit([float(x) for x in sys.argv[2:]]))
    elif cmd == "check": asyncio.run(check(float(sys.argv[2])))
    elif cmd == "stills": asyncio.run(stills(data(), sys.argv[2:]))
