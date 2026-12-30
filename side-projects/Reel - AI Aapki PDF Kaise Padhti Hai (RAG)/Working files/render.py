"""Render stage/index.html frame by frame in Chrome (Playwright) -> stills or an H.264 clip (1080x1920, 30 fps). Needs internet (Google Fonts).
  pwenv python render.py check                      -> renders every 0.25 s without screenshots, lists cue misses / page errors
  pwenv python render.py stills t1 t2 ...           -> out/st_<t>.jpg
  pwenv python render.py sheet t0 t1 n name         -> out/<name>.jpg contact sheet of n frames between t0 and t1
  pwenv python render.py video <t0> <t1> <name>     -> out/<name>.mp4 (10 s chunks in out/chunks/<name>/, resumable)"""
import asyncio, os, subprocess, sys
from pathlib import Path
from playwright.async_api import async_playwright
HERE = Path(__file__).parent; STAGE = os.environ.get("STAGE", "index.html"); PAGE = (HERE / "stage" / STAGE).resolve().as_uri(); OUT = HERE / "out"; OUT.mkdir(exist_ok=True)
CAST = Path(os.environ.get("CAST_BACKEND", "d:/My Agent/CAST/backend"))
FF = str(next((CAST / "venv/Lib/site-packages/imageio_ffmpeg/binaries").glob("ffmpeg-win*.exe")))
FONTS = ["400 40px Anton", "500 40px Inter", "700 40px Inter", "800 40px Inter", "500 40px 'JetBrains Mono'", "700 40px 'JetBrains Mono'", "800 40px 'JetBrains Mono'"]
FONTS = ["400 40px 'Permanent Marker'", "400 40px Kalam", "700 40px Kalam"] if STAGE.startswith("whiteboard") else FONTS
FPS = int(os.environ.get("FPS", "30"))   # FPS=60 for a 60 fps render


async def fonts(pg):
    await pg.evaluate("fs => Promise.all(fs.map(f => document.fonts.load(f)))", FONTS); await pg.evaluate("document.fonts.ready")
    await pg.wait_for_timeout(400); ok = await pg.evaluate("fs => fs.map(f => document.fonts.check(f))", FONTS)
    if not all(ok): raise SystemExit(f"fonts did not load (needs internet): {ok}")


async def main():
    mode = sys.argv[1]
    async with async_playwright() as p:
        b = await p.chromium.launch(channel="chrome", args=["--force-color-profile=srgb", "--hide-scrollbars"])
        pg = await (await b.new_context(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)).new_page()
        errs = []; pg.on("pageerror", lambda e: (errs.append(str(e)), print("PAGE ERROR", e, flush=True)))
        await pg.goto(PAGE, wait_until="networkidle"); await fonts(pg)
        if mode == "check":
            print(await pg.evaluate("() => { for (let t = 0; t < window.CUES.len; t += .25) render(t); return window.CUE_MISS; }"), "errors:", len(errs))
        elif mode == "stills":
            for t in sys.argv[2:]:
                await pg.evaluate(f"render({float(t)})"); await pg.screenshot(path=str(OUT / f"st_{t}.jpg"), type="jpeg", quality=90)
        elif mode == "sheet":
            t0, t1, n, name = float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
            d = OUT / "sheet_tmp"; d.mkdir(exist_ok=True); [f.unlink() for f in d.glob("*.jpg")]
            for i in range(n):
                t = t0 + (t1 - t0) * i / max(1, n - 1); await pg.evaluate(f"render({t})")
                await pg.screenshot(path=str(d / f"{i:03d}.jpg"), type="jpeg", quality=85)
            cols = 5 if n > 8 else n
            subprocess.run([FF, "-v", "error", "-y", "-framerate", "1", "-i", str(d / "%03d.jpg"), "-vf",
                            f"scale=270:480,drawtext=text='%{{n}}':x=8:y=8:fontsize=22:fontcolor=white:box=1:boxcolor=black@0.5,tile={cols}x{(n + cols - 1) // cols}:padding=6",
                            "-frames:v", "1", str(OUT / f"{name}.jpg")], check=True)
            print("sheet", [round(t0 + (t1 - t0) * i / max(1, n - 1), 2) for i in range(n)])
        else:
            t0, t1, name = float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
            f0, f1 = round(t0 * FPS), round(t1 * FPS); CH = 300; cdir = OUT / "chunks" / name; cdir.mkdir(parents=True, exist_ok=True)
            for c0 in range(f0, f1, CH):
                part = cdir / f"{(c0 - f0) // CH:03d}.mp4"
                if part.exists(): continue
                tmp = cdir / f"{(c0 - f0) // CH:03d}.tmp.mp4"
                ff = subprocess.Popen([FF, "-v", "error", "-y", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-",
                                       "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", str(tmp)], stdin=subprocess.PIPE)
                for i in range(c0, min(f1, c0 + CH)):
                    await pg.evaluate(f"render({i / FPS})"); ff.stdin.write(await pg.screenshot(type="jpeg", quality=93))
                ff.stdin.close(); ff.wait()
                if ff.returncode: raise SystemExit(f"ffmpeg failed on chunk {c0}")
                tmp.rename(part); print("chunk", (c0 - f0) // CH, "frames", c0, "-", min(f1, c0 + CH), flush=True)
            lst = cdir / "list.txt"; lst.write_text("".join(f"file '{q.name}'\n" for q in sorted(cdir.glob("[0-9][0-9][0-9].mp4"))))
            subprocess.run([FF, "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", "-movflags", "+faststart", str(OUT / f"{name}.mp4")], check=True)
            print("wrote", name, f1 - f0, "frames", flush=True)
        if errs: print("page errors:", len(errs))
        await b.close()
asyncio.run(main())
