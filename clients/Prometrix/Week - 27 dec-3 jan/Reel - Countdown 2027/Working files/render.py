"""Render stage/reel.html frame by frame in Chrome (Playwright, ~/pwenv) -> PNG stills or an H.264 clip (1080x1920, 30 fps).
  pwenv python render.py stills t1 t2 ...        -> out/st_<t>.png
  pwenv python render.py video <seconds> <name>  -> out/<name>.mp4"""
import asyncio, subprocess, sys
from pathlib import Path
from playwright.async_api import async_playwright
sys.path.insert(0, str(Path(__file__).parent)); from cast_paths import FFMPEG as FF
HERE = Path(__file__).parent; PAGE = (HERE / "stage" / "reel.html").resolve().as_uri(); OUT = HERE / "out"; OUT.mkdir(exist_ok=True)
FONTS = ["40px Anton", "800 40px Inter", "600 40px Inter"]
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(channel="chrome", args=["--force-color-profile=srgb", "--hide-scrollbars"])
        pg = await (await b.new_context(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)).new_page()
        pg.on("pageerror", lambda e: print("PAGE ERROR", e, flush=True)); pg.on("console", lambda m: print("console", m.text, flush=True))
        await pg.goto(PAGE, wait_until="networkidle")
        await pg.evaluate("fs => Promise.all(fs.map(f => document.fonts.load(f)))", FONTS); await pg.evaluate("document.fonts.ready")
        ok = await pg.evaluate("fs => fs.map(f => document.fonts.check(f))", FONTS); print("fonts", ok, flush=True)
        if not all(ok): raise SystemExit("fonts did not load")
        if sys.argv[1] == "stills":
            for t in sys.argv[2:]:
                await pg.evaluate(f"render({float(t)})"); await pg.screenshot(path=str(OUT / f"st_{t}.png"))
        else:
            secs, name = float(sys.argv[2]), sys.argv[3]; n = round(secs * 30)
            ff = subprocess.Popen([FF, "-v", "error", "-y", "-f", "image2pipe", "-framerate", "30", "-c:v", "png", "-i", "-",
                                   "-c:v", "libx264", "-preset", "slow", "-crf", "14", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(OUT / f"{name}.mp4")], stdin=subprocess.PIPE)
            for i in range(n):
                await pg.evaluate(f"render({i / 30})"); ff.stdin.write(await pg.screenshot(type="png"))
                if i % 150 == 0: print("frame", i, "/", n, flush=True)
            ff.stdin.close(); ff.wait(); print("wrote", name, n)
        await b.close()
asyncio.run(main())
