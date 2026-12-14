"""Screenshots look.html frame by frame and lays them out as storyboard.jpg."""
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw, ImageFont
H = Path(__file__).parent; N = 9
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome"); g = b.new_page(viewport={"width": 1080, "height": 1920})
    for i in range(1, N + 1):
        g.goto((H / "look.html").as_uri() + f"?n={i}"); g.evaluate("document.fonts.ready"); g.wait_for_timeout(400); g.screenshot(path=str(H / f"f{i}.png"))
    b.close()
T = ["1  0-1.7 s", "2  1.7-3.2 s", "3  3.2-5 s", "4  5-8 s", "5  8-10.8 s", "6  10.8-14 s", "7  14-18.5 s", "8  18.5-21.5 s", "9  21.5-26 s"]
W, HH = 405, 720; sh = Image.new("RGB", (5 * (W + 16) + 16, 2 * (HH + 60) + 16), "white"); d = ImageDraw.Draw(sh); f = ImageFont.truetype("arialbd.ttf", 28)
for i in range(N):
    x = 16 + (i % 5) * (W + 16); y = 52 + (i // 5) * (HH + 60); sh.paste(Image.open(H / f"f{i+1}.png").convert("RGB").resize((W, HH), Image.LANCZOS), (x, y)); d.text((x, y - 36), T[i], fill="#04247E", font=f)
sh.save(H / "storyboard.jpg", quality=90)
