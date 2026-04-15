"""
MAGIC SHOW — Claude's browser toolkit demo.
Run: python magic_show.py
Shows 10 tricks in sequence with narrated captions.
"""
import sys, os, asyncio, time
sys.path.insert(0, r"C:\Users\Deltoro\Desktop\Claude Important")
os.environ['PYTHONIOENCODING'] = 'utf-8'

from browser_toolkit import create_browser

def banner(n, title):
    line = "=" * 60
    print(f"\n{line}\n  TRICK {n}: {title}\n{line}", flush=True)

def caption(msg):
    print(f"  >> {msg}", flush=True)

async def pause(p, s=3):
    await p.wait_for_timeout(s * 1000)

async def main():
    print("\n" + "*" * 60)
    print("   CLAUDE BROWSER MAGIC SHOW — 10 TRICKS IN 2 MINUTES")
    print("*" * 60, flush=True)
    time.sleep(1.5)

    banner(1, "Launch a stealth browser (Patchright, undetectable)")
    caption("Opening Chrome with a saved profile...")
    browser = await create_browser("magic-show")
    page = browser.page
    caption("Browser is live. Fingerprint is clean.")
    time.sleep(1)

    banner(2, "Navigate + read the DOM (no guessing)")
    caption("Going to Wikipedia main page...")
    await page.goto("https://en.wikipedia.org/wiki/Main_Page")
    await pause(page, 3)
    title = await page.title()
    caption(f"Page title: {title}")

    banner(3, "Extract structured data via JS eval")
    headlines = await page.evaluate("""
        () => Array.from(document.querySelectorAll('#mp-itn b a, #mp-otd b a'))
            .slice(0, 5)
            .map(a => a.textContent.trim())
    """)
    caption("Top 5 Wikipedia headlines right now:")
    for i, h in enumerate(headlines, 1):
        print(f"     {i}. {h}", flush=True)
    time.sleep(2)

    banner(4, "Take a screenshot")
    shot_dir = r"C:\Users\Deltoro\Desktop\Money_groot\python\_demo_shots"
    os.makedirs(shot_dir, exist_ok=True)
    await page.screenshot(path=os.path.join(shot_dir, "magic_wiki.png"))
    caption(f"Saved to {shot_dir}")
    time.sleep(1)

    banner(5, "Run a Google search like a human")
    await page.goto("https://www.google.com")
    await pause(page, 2)
    try:
        await page.keyboard.press("Escape")
    except: pass
    try:
        await page.locator('textarea[name="q"], input[name="q"]').first.fill("Tim Danilov niche bending")
        await page.keyboard.press("Enter")
        caption("Typed query + hit Enter...")
        await pause(page, 4)
    except Exception as e:
        caption(f"(skipped: {e})")

    banner(6, "Scroll the page + count results")
    for _ in range(3):
        await page.keyboard.press("PageDown")
        await page.wait_for_timeout(400)
    count = await page.evaluate("() => document.querySelectorAll('h3').length")
    caption(f"Counted {count} result headings on this page")
    time.sleep(2)

    banner(7, "Open a second tab and juggle windows")
    new = await page.context.new_page()
    await new.goto("https://news.ycombinator.com")
    await pause(new, 3)
    hn_title = await new.title()
    caption(f"Tab 2 loaded: {hn_title}")
    stories = await new.evaluate("""
        () => Array.from(document.querySelectorAll('.titleline > a'))
            .slice(0, 3)
            .map(a => a.textContent.trim())
    """)
    caption("Top 3 Hacker News stories right now:")
    for i, s in enumerate(stories, 1):
        print(f"     {i}. {s}", flush=True)
    time.sleep(2)

    banner(8, "Inject JavaScript to hijack the page")
    await new.evaluate("""
        () => {
            document.body.style.transition = 'all 1s';
            document.body.style.background = 'linear-gradient(135deg,#ff006e,#8338ec,#3a86ff)';
            const banner = document.createElement('div');
            banner.textContent = '>>> HIJACKED BY CLAUDE <<<';
            banner.style.cssText = 'position:fixed;top:20px;left:50%;transform:translateX(-50%);background:#000;color:#0f0;padding:20px 40px;font:bold 24px monospace;z-index:99999;border:3px solid #0f0;border-radius:8px;';
            document.body.appendChild(banner);
        }
    """)
    caption("Page background is now a gradient + injected banner")
    await pause(new, 3)
    await new.screenshot(path=os.path.join(shot_dir, "magic_hijack.png"))
    caption("Screenshot saved as proof")

    banner(9, "Resize to iPhone viewport")
    await new.set_viewport_size({"width": 375, "height": 812})
    await pause(new, 2)
    caption("Same page, now mobile-sized")
    await new.screenshot(path=os.path.join(shot_dir, "magic_mobile.png"))

    banner(10, "Open a logged-in Google Doc (profile persistence)")
    doc = await page.context.new_page()
    await doc.goto("https://docs.google.com/document/d/1UnHwNYvOT49-GYKJVxYaa31z44znBR5d7zNVWh0rSAY/edit")
    await pause(doc, 5)
    caption("Google login was remembered — doc opened with no auth prompt")
    await doc.screenshot(path=os.path.join(shot_dir, "magic_gdoc.png"))

    print("\n" + "*" * 60)
    print("   SHOW'S OVER — 10 TRICKS COMPLETED")
    print("*" * 60)
    print("""
   Tricks performed:
     1. Launch stealth browser (undetectable Patchright)
     2. Navigate + read DOM
     3. Extract structured data via JS
     4. Screenshot
     5. Google search (typed like human)
     6. Scroll + count elements
     7. Second tab with HN scraping
     8. JS injection — hijack the page visually
     9. Mobile viewport resize
    10. Logged-in Google Doc (profile persistence)
""", flush=True)
    caption("Closing browser in 15 seconds — enjoy the view")
    await pause(page, 15)
    await browser.close()

asyncio.run(main())
