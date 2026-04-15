import sys, os, asyncio
sys.path.insert(0, r"C:\Users\Deltoro\Desktop\Claude Important")
os.environ['PYTHONIOENCODING'] = 'utf-8'
from browser_toolkit import create_browser

async def main():
    b = await create_browser("openart-session")
    p = b.page
    await p.goto("https://docs.google.com/document/d/1UnHwNYvOT49-GYKJVxYaa31z44znBR5d7zNVWh0rSAY/edit")
    await p.wait_for_timeout(6000)
    for _ in range(3):
        await p.keyboard.press("Escape")
        await p.wait_for_timeout(200)
    await p.screenshot(path=r"C:\Users\Deltoro\Desktop\Money_groot\screenshots\check_doc.png")
    await b.close()

asyncio.run(main())
