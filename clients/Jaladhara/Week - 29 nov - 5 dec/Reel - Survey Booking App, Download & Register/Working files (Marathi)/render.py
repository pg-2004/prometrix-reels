"""Render stage/opening.html frame by frame in Chrome (Playwright) -> PNG stills or an H.264 clip.
  python render_stage.py stills t1 t2 ...      -> out/st_<t>.png
  python render_stage.py video <seconds> <out>  -> out/<out>.mp4 (30 fps)"""
import asyncio, subprocess, sys
from pathlib import Path
from playwright.async_api import async_playwright
HERE = Path(__file__).parent; PAGE = (HERE / "stage" / "survey.html").resolve().as_uri()
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(channel="chrome", args=["--force-color-profile=srgb", "--disable-gpu-vsync"])
        pg = await (await b.new_context(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)).new_page()
        await pg.goto(PAGE, wait_until="networkidle")
        await pg.evaluate("Promise.all([document.fonts.load(\"italic 40px 'Instrument Serif'\"), document.fonts.load(\"40px 'Instrument Serif'\"), document.fonts.load(\"800 40px 'Plus Jakarta Sans'\"), document.fonts.load(\"600 40px 'Plus Jakarta Sans'\"), document.fonts.load(\"700 40px 'Plus Jakarta Sans'\"), document.fonts.load(\"40px 'Noto Serif Devanagari'\", 'मराठी'), document.fonts.load(\"500 40px 'Noto Serif Devanagari'\", 'मराठी')])")
        await pg.evaluate("document.fonts.ready")
        await pg.wait_for_timeout(500)
        ok = await pg.evaluate("[document.fonts.check(\"800 40px 'Plus Jakarta Sans'\"), document.fonts.check(\"italic 40px 'Instrument Serif'\"), document.fonts.check(\"40px 'Noto Serif Devanagari'\", 'क')]")
        if not all(ok): raise SystemExit(f'fonts not loaded {ok}')
        print("fonts", ok, flush=True)
        if sys.argv[1] == "stills":
            for t in sys.argv[2:]:
                await pg.evaluate(f"render({float(t)})"); await pg.screenshot(path=str(HERE / "out" / f"st_{t}.png"))
        else:
            secs, name = float(sys.argv[2]), sys.argv[3]; n = round(secs * 30)
            ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "image2pipe", "-framerate", "30", "-c:v", "png", "-i", "-",
                                   "-c:v", "libx264", "-preset", "slow", "-crf", "14", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
                                   str(HERE / "out" / f"{name}.mp4")], stdin=subprocess.PIPE)
            for i in range(n):
                await pg.evaluate(f"render({i / 30})"); ff.stdin.write(await pg.screenshot(type="png"))
                if i % 60 == 0: print("frame", i, "/", n, flush=True)
            ff.stdin.close(); ff.wait(); print("wrote", name, n)
        await b.close()
asyncio.run(main())
