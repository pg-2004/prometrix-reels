"""Renders the HTML stage (stage/full.html) frame by frame in Chrome: the package cards and the end card.
Run with the Playwright venv:  C:/Users/Admin/Desktop/CLIENT/_tools/pwenv/Scripts/python.exe stage.py <narr> [stills t t ...]
  -> out/stage_pk_<narr>.mp4                (opaque, P.packages .. P.promise)
  -> out/stage_wipe_<narr>/f###.png         (with alpha: the yellow/blue bars wiping over the creators shot, endcard-0.62 .. endcard)
  -> out/stage_end_<narr>.mp4               (opaque, endcard .. end)
Times come from out/plan_<narr>_full.json (mix.py <narr> full)."""
import asyncio, io, json, subprocess, sys, wave
from pathlib import Path
import numpy as np
from PIL import Image
from playwright.async_api import async_playwright

HERE = Path(__file__).parent; OUT = HERE / "out"; STAGE = HERE / "stage"
FF = "d:/My Agent/CAST/backend/venv/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v7.1.exe"
PLACE, PHONE = "Ramprastha, Ghaziabad", "98990 91521"          # OPEN: both from their posts, to be confirmed by the client
f30 = lambda t: int(round(t * 30))


def levels(narr, plan):
    """The CTA voice's level per reel frame (drives the end card's little equalizer)."""
    import mix
    f, s0 = mix.REST[narr]["cta"][0], mix.REST[narr]["cta"][1]
    x = mix.load(mix.VO / f"{f}.mp3"); at = plan["full"]["cta_vo"] - s0; n = f30(plan["end"]) + 2; lv = [0.0] * n; hop = mix.SR // 30
    for i in range(len(x) // hop):
        k = f30(at) + i
        if 0 <= k < n:
            r = np.sqrt(np.mean(x[i * hop:(i + 1) * hop] ** 2) + 1e-12); lv[k] = float(np.clip((20 * np.log10(r) + 42) / 34, 0, 1))
    return [round(v, 3) for v in lv]


def writer(path):
    return subprocess.Popen([FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", "30", "-i", "-",
                             "-c:v", "libx264", "-crf", "12", "-preset", "slow", "-pix_fmt", "yuv420p", str(path)], stdin=subprocess.PIPE)


async def main(narr, stills=None):
    plan = json.loads((OUT / f"plan_{narr}_full.json").read_text()); P = plan["full"]
    data = {"P": P, "LEVELS": levels(narr, plan), "PLACE": PLACE, "PHONE": PHONE}
    (STAGE / "data.js").write_text("window.DATA = " + json.dumps(data) + ";\n", encoding="utf-8")
    async with async_playwright() as p:
        b = await p.chromium.launch(channel="chrome", args=["--force-color-profile=srgb"])
        pg = await (await b.new_context(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)).new_page()
        await pg.goto((STAGE / "full.html").resolve().as_uri(), wait_until="networkidle")
        await pg.evaluate("Promise.all([document.fonts.load(\"40px Anton\"), document.fonts.load(\"700 40px Caveat\"), document.fonts.load(\"500 40px Inter\"),"
                          " document.fonts.load(\"800 40px Inter\")])")
        await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(300)
        ok = await pg.evaluate("[document.fonts.check('40px Anton'), document.fonts.check('700 40px Caveat'), document.fonts.check('500 40px Inter')]")
        if not all(ok): raise SystemExit(f"fonts not loaded {ok}")

        async def shot(t, alpha=False):
            await pg.evaluate(f"render({t})")
            png = await pg.screenshot(type="png", omit_background=alpha)
            return Image.open(io.BytesIO(png))

        if stills:
            for t in stills: (await shot(t)).convert("RGB").save(OUT / "qc" / f"stage_{narr}_{t:.2f}.png"); print("still", t)
            await b.close(); return
        w = writer(OUT / f"stage_pk_{narr}.mp4"); n = 0
        for i in range(f30(P["packages"]), f30(P["promise"])):
            w.stdin.write((await shot(i / 30)).convert("RGB").tobytes()); n += 1
        w.stdin.close(); w.wait(); print("pk frames", n)
        wd = OUT / f"stage_wipe_{narr}"; wd.mkdir(exist_ok=True)
        for old in wd.glob("*.png"): old.unlink()
        for i in range(f30(P["endcard"] - 0.62), f30(P["endcard"])):
            (await shot(i / 30, alpha=True)).save(wd / f"f{i:04d}.png")
        w = writer(OUT / f"stage_end_{narr}.mp4"); n = 0
        for i in range(f30(P["endcard"]), f30(plan["end"])):
            w.stdin.write((await shot(i / 30)).convert("RGB").tobytes()); n += 1
        w.stdin.close(); w.wait(); print("end frames", n)
        await b.close()


if __name__ == "__main__":
    narr = sys.argv[1]
    st = [float(v) for v in sys.argv[3:]] if len(sys.argv) > 2 and sys.argv[2] == "stills" else None
    asyncio.run(main(narr, st))
