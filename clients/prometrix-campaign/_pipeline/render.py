"""Render the stage frame by frame with Chrome into H.264 (WhatsApp-safe: Main profile, no B-frames).

  pwenv python render.py stills rec/take4 plan_1080x1350.json 1.0 4.0 6.5 8.5 11 15.5 18 23
  pwenv python render.py video  rec/take4 plan_1080x1350.json out/name.mp4 [crf]
"""
import asyncio, json, os, subprocess, sys
from playwright.async_api import async_playwright

FFMPEG = "D:/My Agent/CAST/backend/venv/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v7.1.exe"
HERE = os.path.dirname(os.path.abspath(__file__))
mode, D, plan_name = sys.argv[1], os.path.abspath(sys.argv[2]), sys.argv[3]
P = json.load(open(os.path.join(D, plan_name)))
W, H, FPS = P["W"], P["H"], P["FPS"]


def url():
    base = "file:///" + D.replace("\\", "/")
    stage = "file:///" + os.path.join(HERE, "stage", "ai_test.html").replace("\\", "/")
    from urllib.parse import quote
    return f"{stage}?base={quote(base, safe=':/')}&plan={quote(plan_name)}"


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(channel="chrome", args=["--allow-file-access-from-files"])
        pg = await b.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
        await pg.goto(url())
        n = await pg.evaluate("init()")
        if mode == "stills":
            QC = os.path.join(os.path.dirname(D), "qc"); os.makedirs(QC, exist_ok=True)
            for ts in sys.argv[4:]:
                i = min(n - 1, int(round(float(ts) * FPS)))
                await pg.evaluate("i => draw(i)", i)
                await pg.screenshot(path=os.path.join(QC, f"still_{W}x{H}_{float(ts):05.2f}.png"))
            print("stills done")
        else:
            out = os.path.abspath(sys.argv[4])
            crf = sys.argv[5] if len(sys.argv) > 5 else "18"
            os.makedirs(os.path.dirname(out), exist_ok=True)
            ff = subprocess.Popen([FFMPEG, "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(FPS),
                                   "-i", "-", "-c:v", "libx264", "-profile:v", "main", "-bf", "0",
                                   "-preset", "slow", "-crf", crf, "-pix_fmt", "yuv420p",
                                   "-movflags", "+faststart", "-r", str(FPS), out], stdin=subprocess.PIPE)
            for i in range(n):
                await pg.evaluate("i => draw(i)", i)
                ff.stdin.write(await pg.screenshot(type="png"))
                if i % 90 == 0:
                    print("frame", i, "/", n, flush=True)
            ff.stdin.close(); ff.wait()
            print("wrote", out, os.path.getsize(out) / 1e6, "MB")
        await b.close()

asyncio.run(main())
