"""Render stage/opening.html frame by frame in Chrome (Playwright) -> PNG stills or an H.264 clip.
  python render.py stills t1 t2 ...       -> out/st_<t>.png
  python render.py video <seconds> <name>  -> out/<name>.mp4 (30 fps), also out/cues.json"""
import asyncio, json, subprocess, sys
from pathlib import Path
from playwright.async_api import async_playwright
HERE = Path(__file__).parent; PAGE = (HERE / "stage" / "index.html").resolve().as_uri()
FF = "D:/My Agent/CAST/backend/venv/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v7.1.exe"
FONTS = ["700 40px 'Cormorant Garamond'", "italic 500 40px 'Cormorant Garamond'", "700 40px 'Noto Serif SC'", "600 20px Inter"]
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(channel="chrome", args=["--force-color-profile=srgb", "--disable-gpu-vsync", "--hide-scrollbars"])
        pg = await (await b.new_context(viewport={"width": 1920, "height": 1080}, device_scale_factor=1)).new_page()
        await pg.goto(PAGE, wait_until="networkidle"); await pg.evaluate("window.READY")
        await pg.evaluate("fs => Promise.all(fs.map(f => document.fonts.load(f)))", FONTS)
        await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(600)
        print("fonts", await pg.evaluate("fs => fs.map(f => document.fonts.check(f))", FONTS), flush=True)
        (HERE / "out" / "cues.json").write_text(json.dumps(await pg.evaluate("window.CUES"), indent=1))
        if sys.argv[1] == "stills":
            for t in sys.argv[2:]:
                await pg.evaluate(f"render({float(t)})"); await pg.screenshot(path=str(HERE / "out" / f"st_{t}.png"))
        else:
            if sys.argv[1] == "range": n0, n1, name = round(float(sys.argv[2]) * 30), round(float(sys.argv[3]) * 30), sys.argv[4]   # frames of one stretch only
            else: secs, name = float(sys.argv[2]), sys.argv[3]; n0, n1 = 0, round(secs * 30)
            n = n1 - n0
            ff = subprocess.Popen([FF, "-v", "error", "-y", "-f", "image2pipe", "-framerate", "30", "-c:v", "png", "-i", "-",
                                   "-c:v", "libx264", "-preset", "slow", "-crf", "14", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
                                   str(HERE / "out" / f"{name}.mp4")], stdin=subprocess.PIPE)
            for i in range(n):
                await pg.evaluate(f"render({(n0 + i) / 30})"); ff.stdin.write(await pg.screenshot(type="png"))
                if i % 150 == 0: print("frame", i, "/", n, flush=True)
            ff.stdin.close(); ff.wait(); print("wrote", name, n)
        await b.close()
asyncio.run(main())
