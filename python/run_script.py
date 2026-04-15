"""
Open Google Doc -> Extensions -> Apps Script -> Run -> Handle Auth.
"""
import sys, os
sys.path.insert(0, r"C:\Users\Deltoro\Desktop\Claude Important")
os.environ['PYTHONIOENCODING'] = 'utf-8'

import asyncio
from browser_toolkit import create_browser

GDOC_URL = "https://docs.google.com/document/d/11YZpyPbaen_MgHeVFU8FtLMR4lKL5InvJ0X_XxwHoWo/edit"


async def safe_screenshot(pg, path):
    try:
        await pg.screenshot(path=path)
    except Exception:
        pass


async def main():
    browser = await create_browser("openart-session")
    page = browser.page

    print("[1] Opening doc...", flush=True)
    await page.goto(GDOC_URL)
    await page.wait_for_timeout(8000)
    for _ in range(3):
        await page.keyboard.press("Escape")
        await page.wait_for_timeout(300)

    print("[2] Extensions > Apps Script...", flush=True)
    await page.locator('text="Extensions"').first.click()
    await page.wait_for_timeout(1500)
    await page.locator(':text("Apps Script")').first.click()
    await page.wait_for_timeout(10000)

    all_pages = page.context.pages
    sp = all_pages[-1] if len(all_pages) > 1 else page
    await sp.wait_for_timeout(5000)
    await safe_screenshot(sp, r"C:\Users\Deltoro\Desktop\Money_groot\screenshots\step2.png")

    print("[3] Clicking Run...", flush=True)
    try:
        await sp.locator('#runButton, [data-tooltip="Run"], button:has-text("Run")').first.click(timeout=5000)
    except Exception:
        try:
            await sp.locator('[aria-label*="Run"]').first.click(timeout=3000)
        except Exception:
            print("  Can't find Run button!", flush=True)
            await safe_screenshot(sp, r"C:\Users\Deltoro\Desktop\Money_groot\screenshots\no_run.png")
            await browser.close()
            return

    await sp.wait_for_timeout(3000)

    print("[4] Auth flow...", flush=True)
    review_visible = False
    try:
        review_btn = sp.get_by_text("Review permissions")
        review_visible = await review_btn.is_visible(timeout=3000)
    except Exception:
        pass

    if review_visible:
        print("  Clicking Review permissions...", flush=True)
        await review_btn.click()
        await sp.wait_for_timeout(5000)

        all_pages = sp.context.pages
        auth = all_pages[-1] if len(all_pages) > 2 else None

        if auth and auth != sp:
            await auth.wait_for_load_state('domcontentloaded', timeout=15000)
            await auth.wait_for_timeout(3000)
            print(f"  Auth URL: {auth.url[:80]}", flush=True)
            await safe_screenshot(auth, r"C:\Users\Deltoro\Desktop\Money_groot\screenshots\auth1.png")

            # This is the OAuth warning page — no account selection needed
            # Look for "Advanced" directly
            try:
                adv = auth.locator('#details-button, :text("Advanced")')
                if await adv.is_visible(timeout=3000):
                    print("  Clicking Advanced...", flush=True)
                    await adv.click()
                    await auth.wait_for_timeout(2000)
                    await safe_screenshot(auth, r"C:\Users\Deltoro\Desktop\Money_groot\screenshots\auth2.png")

                    # Click "Go to ..." link
                    go_link = auth.locator('a[id*="proceed"]')
                    try:
                        await go_link.click(timeout=5000)
                    except Exception:
                        # Try finding by text
                        links = await auth.locator('a').all()
                        for link in links:
                            try:
                                text = await link.text_content()
                                if text and 'go to' in text.lower():
                                    await link.click()
                                    break
                            except Exception:
                                continue

                    print("  Clicked Go To link.", flush=True)
                    await auth.wait_for_timeout(5000)
            except Exception as e:
                print(f"  Advanced error: {e}", flush=True)

            # Check if we're now on the consent/allow page
            try:
                await safe_screenshot(auth, r"C:\Users\Deltoro\Desktop\Money_groot\screenshots\auth3.png")
                print(f"  Current auth URL: {auth.url[:80]}", flush=True)

                # Look for Allow button
                allow = auth.locator('button:has-text("Allow"), #submit_approve_access')
                if await allow.is_visible(timeout=5000):
                    print("  Clicking Allow...", flush=True)
                    await allow.click()
                    await sp.wait_for_timeout(5000)
                    print("  AUTHORIZED!", flush=True)
                else:
                    print("  No Allow button found.", flush=True)
            except Exception:
                # Auth page may have closed — that could mean success
                print("  Auth page closed (may be OK).", flush=True)
    else:
        print("  No auth needed — running...", flush=True)

    # Wait for script execution
    print("[5] Waiting for execution (25s)...", flush=True)
    await sp.wait_for_timeout(25000)
    await safe_screenshot(sp, r"C:\Users\Deltoro\Desktop\Money_groot\screenshots\execution.png")

    # Read execution log
    try:
        log = await sp.evaluate("""
            () => {
                const els = document.querySelectorAll('[class*="output"], [class*="log"], [class*="execution"]');
                let t = '';
                els.forEach(el => t += el.textContent.substring(0, 200) + ' | ');
                return t || 'no output found';
            }
        """)
        print(f"  Log: {log[:300]}", flush=True)
    except Exception:
        print("  Could not read log.", flush=True)

    # Check the document
    print("[6] Checking document...", flush=True)
    doc_page = page  # First tab
    await doc_page.reload()
    await doc_page.wait_for_timeout(6000)
    for _ in range(3):
        await doc_page.keyboard.press("Escape")
        await doc_page.wait_for_timeout(200)

    await doc_page.keyboard.press("Control+Home")
    await doc_page.wait_for_timeout(1000)
    await safe_screenshot(doc_page, r"C:\Users\Deltoro\Desktop\Money_groot\screenshots\final1.png")

    for _ in range(3):
        await doc_page.keyboard.press("PageDown")
        await doc_page.wait_for_timeout(200)
    await safe_screenshot(doc_page, r"C:\Users\Deltoro\Desktop\Money_groot\screenshots\final2.png")

    await doc_page.keyboard.press("Control+End")
    await doc_page.wait_for_timeout(500)
    await safe_screenshot(doc_page, r"C:\Users\Deltoro\Desktop\Money_groot\screenshots\final3.png")

    print("DONE!", flush=True)
    await browser.close()

asyncio.run(main())
