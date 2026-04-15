"""
Fix the storyboard table column widths so VISUALS column is fully visible.
Reuses browser session for everything.
"""
import sys, os
sys.path.insert(0, r"C:\Users\Deltoro\Desktop\Claude Important")
os.environ['PYTHONIOENCODING'] = 'utf-8'

import asyncio
import win32clipboard
from browser_toolkit import create_browser

GDOC_URL = "https://docs.google.com/document/d/11YZpyPbaen_MgHeVFU8FtLMR4lKL5InvJ0X_XxwHoWo/edit"

# Apps Script to fix column widths only
FIX_SCRIPT = """
function fixTableWidths() {
  var doc = DocumentApp.openById('11YZpyPbaen_MgHeVFU8FtLMR4lKL5InvJ0X_XxwHoWo');
  var body = doc.getBody();
  var tables = body.getTables();

  if (tables.length === 0) {
    Logger.log('No tables found!');
    return;
  }

  var table = tables[0];

  // Fix widths: # = narrow, Script = smaller, Visuals = bigger
  for (var r = 0; r < table.getNumRows(); r++) {
    table.getRow(r).getCell(0).setWidth(25);
    table.getRow(r).getCell(1).setWidth(330);
    table.getRow(r).getCell(2).setWidth(175);
  }

  doc.saveAndClose();
  Logger.log('Column widths fixed!');
}
""".strip()


async def safe_screenshot(pg, path):
    try:
        await pg.screenshot(path=path)
    except Exception:
        pass


async def main():
    browser = await create_browser("openart-session")
    page = browser.page

    # Open doc
    print("[1] Opening doc...", flush=True)
    await page.goto(GDOC_URL)
    await page.wait_for_timeout(8000)
    for _ in range(3):
        await page.keyboard.press("Escape")
        await page.wait_for_timeout(300)

    # Extensions > Apps Script
    print("[2] Opening Apps Script...", flush=True)
    await page.locator('text="Extensions"').first.click()
    await page.wait_for_timeout(1500)
    await page.locator(':text("Apps Script")').first.click()
    await page.wait_for_timeout(10000)

    # Switch to Apps Script tab
    all_pages = page.context.pages
    sp = all_pages[-1]
    await sp.wait_for_timeout(5000)

    # Clear and paste new script
    print("[3] Pasting fix script...", flush=True)

    # Click into code editor
    try:
        editor = sp.locator('.monaco-editor textarea, [role="textbox"]').first
        await editor.click(timeout=5000)
    except Exception:
        await sp.mouse.click(500, 400)
    await sp.wait_for_timeout(500)

    # Select all, delete, paste
    await sp.keyboard.press("Control+a")
    await sp.wait_for_timeout(300)
    await sp.keyboard.press("Backspace")
    await sp.wait_for_timeout(500)

    # Put script on clipboard and paste
    win32clipboard.OpenClipboard()
    try:
        win32clipboard.EmptyClipboard()
        win32clipboard.SetClipboardText(FIX_SCRIPT)
    finally:
        win32clipboard.CloseClipboard()

    await sp.keyboard.press("Control+v")
    await sp.wait_for_timeout(2000)

    # Save
    print("[4] Saving...", flush=True)
    await sp.keyboard.press("Control+s")
    await sp.wait_for_timeout(3000)

    # Run
    print("[5] Running...", flush=True)
    try:
        run_btn = sp.locator('#runButton, [data-tooltip="Run"], button:has-text("Run")').first
        await run_btn.click(timeout=5000)
    except Exception:
        await sp.locator('[aria-label*="Run"]').first.click(timeout=3000)

    await sp.wait_for_timeout(3000)

    # Check if auth needed (shouldn't be since we already authorized)
    try:
        review = sp.get_by_text("Review permissions")
        if await review.is_visible(timeout=2000):
            print("  Auth needed again...", flush=True)
            await review.click()
            await sp.wait_for_timeout(5000)
            auth_pages = sp.context.pages
            auth = auth_pages[-1]
            await auth.wait_for_timeout(3000)
            # Should auto-approve since we already authorized
            try:
                allow = auth.locator('button:has-text("Allow"), #submit_approve_access')
                if await allow.is_visible(timeout=5000):
                    await allow.click()
                    await sp.wait_for_timeout(3000)
            except Exception:
                pass
    except Exception:
        pass

    # Wait for execution
    print("[6] Waiting for execution...", flush=True)
    await sp.wait_for_timeout(10000)
    await safe_screenshot(sp, r"C:\Users\Deltoro\Desktop\Money_groot\screenshots\fix_done.png")

    # Reload doc (same browser, navigate first tab)
    print("[7] Checking result...", flush=True)
    doc_page = all_pages[0]
    await doc_page.reload()
    await doc_page.wait_for_timeout(6000)
    for _ in range(3):
        await doc_page.keyboard.press("Escape")
        await doc_page.wait_for_timeout(200)

    await doc_page.keyboard.press("Control+Home")
    await doc_page.wait_for_timeout(1000)
    await safe_screenshot(doc_page, r"C:\Users\Deltoro\Desktop\Money_groot\screenshots\fixed_top.png")

    for _ in range(3):
        await doc_page.keyboard.press("PageDown")
        await doc_page.wait_for_timeout(200)
    await safe_screenshot(doc_page, r"C:\Users\Deltoro\Desktop\Money_groot\screenshots\fixed_mid.png")

    print("DONE!", flush=True)
    await browser.close()

asyncio.run(main())
