import asyncio
from pathlib import Path
from playwright.async_api import async_playwright
HERE = Path(__file__).parent
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(channel="chrome")
        pg = await (await b.new_context(viewport={"width": 1080, "height": 1920})).new_page()
        await pg.goto((HERE / "stage" / "survey.html").resolve().as_uri(), wait_until="networkidle")
        await pg.evaluate("Promise.all([document.fonts.load(\"italic 40px 'Instrument Serif'\"), document.fonts.load(\"800 40px 'Plus Jakarta Sans'\"), document.fonts.load(\"600 40px 'Plus Jakarta Sans'\")])")
        await pg.evaluate("render(4.8); document.getElementById('sub').style.visibility='hidden'")
        await pg.screenshot(path=str(HERE / "out" / "cover.png")); await b.close()
asyncio.run(main())
