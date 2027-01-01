"""Render the 3D stage (stage/index.html, Three.js) frame by frame in Chrome (Playwright), served over local http.
  pwenv python render.py info                              -> prints the chosen maze (seed, branches, leg speeds)
  pwenv python render.py stills t1 t2 ...                  -> out/st_<t>.jpg
  pwenv python render.py cover <t>                         -> ../../cover.jpg
  pwenv python render.py video <seconds> <name> [start]    -> out/<name>.mp4 (1080x1920, 30 fps, 10 s resumable chunks)
pwenv = C:/Users/Admin/Desktop/CLIENT/_tools/pwenv/Scripts/python.exe (playwright; uses the system Chrome)."""
import asyncio, functools, json, os, subprocess, sys, threading, time
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from playwright.async_api import async_playwright
HERE = Path(__file__).parent; OUT = HERE / "out"; OUT.mkdir(exist_ok=True)
CAST = Path(os.environ.get("CAST_BACKEND", "d:/My Agent/CAST/backend"))
FF = str(next((CAST / "venv/Lib/site-packages/imageio_ffmpeg/binaries").glob("ffmpeg-win*.exe")))
FPS = 30


class Quiet(SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
    def guess_type(self, path):
        return "text/javascript" if str(path).endswith(".js") else super().guess_type(path)


srv = ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(HERE / "stage")))
threading.Thread(target=srv.serve_forever, daemon=True).start()
PAGE = f"http://127.0.0.1:{srv.server_address[1]}/index.html"


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(channel="chrome", args=["--force-color-profile=srgb", "--hide-scrollbars", "--ignore-gpu-blocklist",
                                                            "--enable-gpu", "--use-angle=d3d11", "--enable-unsafe-swiftshader"])
        pg = await (await b.new_context(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)).new_page()
        pg.on("pageerror", lambda e: print("PAGE ERROR", e, flush=True))
        pg.on("console", lambda m: print("console", m.type, m.text, flush=True) if m.type in ("error", "warning") else None)
        await pg.goto(PAGE, wait_until="networkidle")
        await pg.wait_for_function("window.READY === true", timeout=120000)
        info = await pg.evaluate("window.INFO")
        gl = await pg.evaluate("(() => { const g = document.querySelector('canvas').getContext('webgl2'); const e = g.getExtension('WEBGL_debug_renderer_info'); return e ? g.getParameter(e.UNMASKED_RENDERER_WEBGL) : '?'; })()")
        print("GPU", gl, flush=True)
        if sys.argv[1] == "info":
            print(json.dumps(info, indent=1))
        elif sys.argv[1] == "cover":
            await pg.evaluate(f"render({float(sys.argv[2])})")
            await pg.screenshot(path=str(HERE.parent.parent / "cover.jpg"), type="jpeg", quality=92); print("cover done")
        elif sys.argv[1] == "stills":
            for t in sys.argv[2:]:
                t0 = time.time(); await pg.evaluate(f"render({float(t)})")
                await pg.screenshot(path=str(OUT / f"st_{t}.jpg"), type="jpeg", quality=90); print("still", t, f"{time.time() - t0:.2f}s", flush=True)
        else:
            secs, name = float(sys.argv[2]), sys.argv[3]; start = float(sys.argv[4]) if len(sys.argv) > 4 else 0
            n = round(secs * FPS); CH = 300; cdir = OUT / "chunks" / name; cdir.mkdir(parents=True, exist_ok=True)
            for c0 in range(0, n, CH):
                part = cdir / f"{c0 // CH:03d}.mp4"
                if part.exists(): continue
                tmp = cdir / f"{c0 // CH:03d}.tmp.mp4"; t0 = time.time()
                ff = subprocess.Popen([FF, "-v", "error", "-y", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-",
                                       "-c:v", "libx264", "-preset", "slow", "-crf", "17", "-pix_fmt", "yuv420p", str(tmp)], stdin=subprocess.PIPE)
                for i in range(c0, min(n, c0 + CH)):
                    await pg.evaluate(f"render({start + i / FPS})"); ff.stdin.write(await pg.screenshot(type="jpeg", quality=94))
                ff.stdin.close(); ff.wait()
                if ff.returncode: raise SystemExit(f"ffmpeg failed on chunk {c0}")
                tmp.rename(part); print("chunk", c0 // CH, "frames", c0, "-", min(n, c0 + CH), f"{time.time() - t0:.0f}s", flush=True)
            lst = cdir / "list.txt"; lst.write_text("".join(f"file '{q.name}'\n" for q in sorted(cdir.glob("[0-9][0-9][0-9].mp4"))))
            subprocess.run([FF, "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", "-movflags", "+faststart", str(OUT / f"{name}.mp4")], check=True)
            print("wrote", name, n, flush=True)
        await b.close()

asyncio.run(main())
