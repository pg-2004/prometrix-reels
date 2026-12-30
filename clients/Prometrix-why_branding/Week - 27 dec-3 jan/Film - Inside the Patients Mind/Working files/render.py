"""Render stage/film.html frame by frame in Chrome (Playwright) -> PNG stills or an H.264 clip (1920x1080, 30 fps).
  pwenv python render.py stills t1 t2 ...        -> out/st_<t>.png
  pwenv python render.py video <seconds> <name>  -> out/<name>.mp4, also out/cues.json
  pwenv python render.py logo | button          -> brand/prometrix_wordmark_dark.png | brand/button_book_demo.png (transparent)
  pwenv python render.py thumbs                  -> stage/img/g1..g8.png (grid stills; run before video)"""
import asyncio, json, os, subprocess, sys
from pathlib import Path
from playwright.async_api import async_playwright
HERE = Path(__file__).parent; PAGE = (HERE / "stage" / "film.html").resolve().as_uri(); OUT = HERE / "out"; OUT.mkdir(exist_ok=True)
CAST = Path(os.environ.get("CAST_BACKEND", "d:/My Agent/CAST/backend"))
FF = str(next((CAST / "venv/Lib/site-packages/imageio_ffmpeg/binaries").glob("ffmpeg-win*.exe")))
FONTS = ["400 40px 'Plus Jakarta Sans'", "500 40px 'Plus Jakarta Sans'", "600 40px 'Plus Jakarta Sans'", "700 40px 'Plus Jakarta Sans'", "800 40px 'Plus Jakarta Sans'",
         "400 40px 'Cast Serif'", "italic 400 40px 'Cast Serif'"]

async def fonts(pg):
    await pg.evaluate("fs => Promise.all(fs.map(f => document.fonts.load(f)))", FONTS); await pg.evaluate("document.fonts.ready")
    await pg.wait_for_timeout(500); ok = await pg.evaluate("fs => fs.map(f => document.fonts.check(f))", FONTS); print("fonts", ok, flush=True)
    if not all(ok): raise SystemExit("fonts did not load (needs internet)")

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(channel="chrome", args=["--force-color-profile=srgb", "--disable-gpu-vsync", "--hide-scrollbars"])
        if sys.argv[1] == "logo":
            pg = await (await b.new_context(viewport={"width": 1400, "height": 400}, device_scale_factor=2)).new_page()
            await pg.goto((HERE / "stage" / "logo.html").resolve().as_uri(), wait_until="networkidle"); await fonts(pg)
            (HERE / "brand").mkdir(exist_ok=True)
            await pg.locator("#w").screenshot(path=str(HERE / "brand" / "prometrix_wordmark_dark.png"), omit_background=True); print("logo done")
            return await b.close()
        if sys.argv[1] == "button":
            pg = await (await b.new_context(viewport={"width": 1000, "height": 400}, device_scale_factor=2)).new_page()
            await pg.goto((HERE / "stage" / "button.html").resolve().as_uri(), wait_until="networkidle"); await fonts(pg)
            await pg.locator("#b").screenshot(path=str(HERE / "brand" / "button_book_demo.png"), omit_background=True); print("button done")
            return await b.close()
        pg = await (await b.new_context(viewport={"width": 1920, "height": 1080}, device_scale_factor=1)).new_page()
        pg.on("pageerror", lambda e: print("PAGE ERROR", e, flush=True))
        await pg.goto(PAGE, wait_until="networkidle"); await fonts(pg)
        if sys.argv[1] == "thumbs":                     # final-state stills of each screen for the grid
            (HERE / "stage" / "img").mkdir(exist_ok=True)
            for i, t in enumerate(await pg.evaluate("window.CUES.thumbs")):
                await pg.evaluate(f"render({t}); ['fadeT','fadeB','label','demo','grid'].forEach(id => document.getElementById(id).style.visibility = 'hidden')")
                await pg.locator("#screen").screenshot(path=str(HERE / "stage" / "img" / f"g{i + 1}.png"))
                await pg.evaluate("['fadeT','fadeB','label','demo','grid'].forEach(id => document.getElementById(id).style.visibility = '')")
            print("thumbs done"); return await b.close()
        (OUT / "cues.json").write_text(json.dumps(await pg.evaluate("window.CUES"), indent=1))
        if sys.argv[1] == "check":                      # render every 0.25 s without screenshots; report cue misses
            print(await pg.evaluate("() => { const t0 = performance.now(); for (let t = 0; t < window.CUES.len; t += .25) render(t); return [(performance.now() - t0) / (window.CUES.len * 4), window.CUE_MISS || []]; }"))
        elif sys.argv[1] == "stills":
            for t in sys.argv[2:]:
                await pg.evaluate(f"render({float(t)})"); await pg.screenshot(path=str(OUT / f"st_{t}.png"))
        else:                                           # video <seconds> <name>: 10 s chunks (JPEG frames), resumable, then joined
            secs, name = float(sys.argv[2]), sys.argv[3]; n = round(secs * 30); CH = 300; cdir = OUT / "chunks" / name; cdir.mkdir(parents=True, exist_ok=True)
            for c0 in range(0, n, CH):
                part = cdir / f"{c0 // CH:03d}.mp4"
                if part.exists(): continue
                tmp = cdir / f"{c0 // CH:03d}.tmp.mp4"
                ff = subprocess.Popen([FF, "-v", "error", "-y", "-f", "image2pipe", "-framerate", "30", "-c:v", "mjpeg", "-i", "-",
                                       "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-pix_fmt", "yuv420p", str(tmp)], stdin=subprocess.PIPE)
                for i in range(c0, min(n, c0 + CH)):
                    await pg.evaluate(f"render({i / 30})"); ff.stdin.write(await pg.screenshot(type="jpeg", quality=95))
                ff.stdin.close(); ff.wait()
                if ff.returncode: raise SystemExit(f"ffmpeg failed on chunk {c0}")
                tmp.rename(part); print("chunk", c0 // CH, "frames", c0, "-", min(n, c0 + CH), flush=True)
            lst = cdir / "list.txt"; lst.write_text("".join(f"file '{p.name}'\n" for p in sorted(cdir.glob("[0-9][0-9][0-9].mp4"))))
            subprocess.run([FF, "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", "-movflags", "+faststart", str(OUT / f"{name}.mp4")], check=True)
            print("wrote", name, n, flush=True)
        await b.close()
asyncio.run(main())
