"""
Fix storyboard: make script column narrow, visuals column WIDE.
"""
import sys, os
sys.path.insert(0, r"C:\Users\Deltoro\Desktop\Claude Important")
os.environ['PYTHONIOENCODING'] = 'utf-8'

import asyncio
import win32clipboard
from browser_toolkit import create_browser

GDOC_URL = "https://docs.google.com/document/d/11YZpyPbaen_MgHeVFU8FtLMR4lKL5InvJ0X_XxwHoWo/edit"

FIX_SCRIPT = r"""
function fixWidths() {
  var doc = DocumentApp.openById('11YZpyPbaen_MgHeVFU8FtLMR4lKL5InvJ0X_XxwHoWo');
  var body = doc.getBody();

  // Change page to LANDSCAPE for more horizontal space
  body.setPageWidth(792);   // 11 inches in points (landscape)
  body.setPageHeight(612);  // 8.5 inches in points

  // Set margins smaller
  body.setMarginTop(36);
  body.setMarginBottom(36);
  body.setMarginLeft(36);
  body.setMarginRight(36);

  var tables = body.getTables();
  if (tables.length === 0) return;
  var table = tables[0];

  // New widths: # = tiny, Script = compact, Visuals = BIG
  for (var r = 0; r < table.getNumRows(); r++) {
    table.getRow(r).getCell(0).setWidth(20);   // #
    table.getRow(r).getCell(1).setWidth(270);  // script - compact
    table.getRow(r).getCell(2).setWidth(420);  // visuals - WIDE

    // Make script text smaller
    if (r > 0) {
      var scriptText = table.getRow(r).getCell(1).editAsText();
      scriptText.setFontSize(9);
    }
  }

  doc.saveAndClose();
  Logger.log('Fixed! Landscape + wide visuals column');
}
""".strip()

async def main():
    browser = await create_browser("openart-session")
    page = browser.page

    print("[1] Opening doc...", flush=True)
    await page.goto(GDOC_URL)
    await page.wait_for_timeout(8000)
    for _ in range(3):
        await page.keyboard.press("Escape")
        await page.wait_for_timeout(200)

    print("[2] Opening Apps Script...", flush=True)
    await page.locator('text="Extensions"').first.click()
    await page.wait_for_timeout(1500)
    await page.locator(':text("Apps Script")').first.click()
    await page.wait_for_timeout(10000)

    all_pages = page.context.pages
    sp = all_pages[-1]
    await sp.wait_for_timeout(5000)

    print("[3] Pasting fix...", flush=True)
    try:
        await sp.locator('.monaco-editor textarea, [role="textbox"]').first.click(timeout=8000)
    except Exception:
        await sp.mouse.click(500, 400)
    await sp.wait_for_timeout(300)

    await sp.keyboard.press("Control+a")
    await sp.wait_for_timeout(200)
    await sp.keyboard.press("Backspace")
    await sp.wait_for_timeout(300)

    win32clipboard.OpenClipboard()
    try:
        win32clipboard.EmptyClipboard()
        win32clipboard.SetClipboardText(FIX_SCRIPT)
    finally:
        win32clipboard.CloseClipboard()

    await sp.keyboard.press("Control+v")
    await sp.wait_for_timeout(2000)

    print("[4] Save + Run...", flush=True)
    await sp.keyboard.press("Control+s")
    await sp.wait_for_timeout(3000)

    try:
        await sp.locator('#runButton, [data-tooltip="Run"], button:has-text("Run")').first.click(timeout=8000)
    except Exception:
        await sp.locator('[aria-label*="Run"]').first.click(timeout=5000)

    # Handle auth if needed
    await sp.wait_for_timeout(3000)
    try:
        review = sp.get_by_text("Review permissions")
        if await review.is_visible(timeout=2000):
            await review.click()
            await sp.wait_for_timeout(5000)
            auth = sp.context.pages[-1]
            await auth.wait_for_timeout(3000)
            try:
                await auth.locator('#details-button, :text("Advanced")').click(timeout=5000)
                await auth.wait_for_timeout(1000)
                await auth.locator('a[id*="proceed"], a:has-text("Go to")').click(timeout=5000)
                await auth.wait_for_timeout(3000)
                await auth.locator('button:has-text("Allow"), #submit_approve_access').click(timeout=5000)
                await sp.wait_for_timeout(3000)
            except Exception:
                pass
    except Exception:
        pass

    print("[5] Waiting...", flush=True)
    await sp.wait_for_timeout(10000)

    print("[6] Checking doc...", flush=True)
    doc = all_pages[0]
    await doc.reload()
    await doc.wait_for_timeout(6000)
    for _ in range(3):
        await doc.keyboard.press("Escape")
        await doc.wait_for_timeout(200)

    await doc.keyboard.press("Control+Home")
    await doc.wait_for_timeout(1000)
    try:
        await doc.screenshot(path=r"C:\Users\Deltoro\Desktop\Money_groot\screenshots\wide_top.png")
    except Exception:
        pass

    for _ in range(3):
        await doc.keyboard.press("PageDown")
        await doc.wait_for_timeout(200)
    try:
        await doc.screenshot(path=r"C:\Users\Deltoro\Desktop\Money_groot\screenshots\wide_mid.png")
    except Exception:
        pass

    print("DONE!", flush=True)
    await browser.close()

asyncio.run(main())
