"""
Use Google Apps Script to create the storyboard table.
1. Open the doc's Apps Script editor
2. Paste a script that creates a proper table
3. Run it
"""
import sys, os
sys.path.insert(0, r"C:\Users\Deltoro\Desktop\Claude Important")
os.environ['PYTHONIOENCODING'] = 'utf-8'

import asyncio
from browser_toolkit import create_browser

GDOC_URL = "https://docs.google.com/document/d/11YZpyPbaen_MgHeVFU8FtLMR4lKL5InvJ0X_XxwHoWo/edit"

# The Apps Script code that will create the table
APPS_SCRIPT = r"""
function createStoryboard() {
  var doc = DocumentApp.openById('11YZpyPbaen_MgHeVFU8FtLMR4lKL5InvJ0X_XxwHoWo');
  var body = doc.getBody();
  body.clear();

  // Title
  var title = body.appendParagraph('POLEMOD TUTORIAL - STORYBOARD');
  title.setHeading(DocumentApp.ParagraphHeading.HEADING1);
  title.setAlignment(DocumentApp.HorizontalAlignment.CENTER);
  body.appendParagraph('');

  // Segments data
  var segments = [
    ['#', 'SCRIPT / NARRATION', 'VISUALS (your notes)'],
    ['1', 'INTRO - Channel Stats\n\nThese 3D animation shorts are blowing up, millions of views. Today I teach you how to create the same channel with AI.\n\n100K subs from 20 videos. Every video: 5-16M views. Biggest: 16M.\n\nMonetized on Shorts. $0.10 RPM x 150M views = $15,000 from 20 videos.\n\n3D animation + AI character voices. 4 AIs given same challenge, each answers differently.', ''],
    ['2', 'NICHE BENDING INTRO\n\nInstead of copying Polemod car dilemmas, we Niche Bend the format.\n\nTim Danilov / Art of YouTube: take proven viral format, extract skeleton, apply to different niche. Don\'t copy. Bend.', ''],
    ['3', 'POLEMOD SKELETON\n\n1. Give all 4 AIs the same challenge or task\n2. Each AI explains their strategy independently\n3. Each takes a completely different approach\n4. The last one finds a creative loophole\n\nWorks with ANY topic.', ''],
    ['4', 'FINANCE BEND\n\nBending into personal finance:\n"I gave 4 AIs $100,000 to spend ONE way to become Rich."', ''],
    ['5', 'CHARACTER RESPONSES (DISPLAY)\n[Full text on screen, voice reads ONLY first line]\n\nChatGPT: Index fund, S&P 500, 10%, million in 30 yrs\nGemini: Buy house, rent it out, real estate\nClaude: Pay for education, knowledge compounds\nGrok: Buy laundromat, $3K/month passive, own the block', ''],
    ['6', 'CHARACTER VOICE LINES\n\nChatGPT: "Index fund."\nGemini: "A house. Rent is dead money."\nClaude: "Education."\nGrok: reads FULL response', ''],
    ['7', 'SKELETON STAYS THE SAME\n\nSame skeleton, different niche, different audience.', ''],
    ['8', 'MORE NICHE BENDS\n[Show on screen, voice reads topic only]\n\nFootball team / Perfect crime / Deserted island / $0 to $10K', ''],
    ['9', 'FORMAT IS ENDLESS\n\nAbout opinions, not cars. Infinite topics.', ''],
    ['10', 'MASTER PROMPT DEMO\n\nCopy prompt -> ChatGPT/Claude -> Paste -> 5 scenarios -> "more" for more', ''],
    ['11', '--- PAUSE ---\n[Recording break]', ''],
    ['12', 'PICK & GENERATE\n\nPick number -> Full script\n1. Dilemma setup\n2. Ask 4 AIs\n3. Each responds differently\n4. Grok breaks rules', ''],
    ['13', 'VOICEOVER\n\nElevenLabs, 5 voices:\nNarrator: calm\nChatGPT: thoughtful\nGemini: confident\nClaude: soft\nGrok: casual funny', ''],
    ['14', 'VISUALS\n\nChatGPT: image prompts for 7 scenes\nImage generator -> 9:16 -> download', ''],
    ['15', 'ANIMATION\n\nKling: Image-to-Video, 9:16, 3-5 sec\nAnimate key moments + Grok payoff\nStatic shots OK with zoom', ''],
    ['16', 'CAPCUT EDITING\n\n9:16, match voiceover, keyframe zoom\nTransitions, character labels, audio sync\nAuto-captions, 45-90 sec\nDrop music for Grok', ''],
    ['17', 'FINANCE RECAP\n\nChatGPT: index fund\nGemini: house\nClaude: education\nGrok: laundromat empire', ''],
    ['18', 'OUTRO / CTA\n\n150M views, 20 videos.\nBend to any niche.\nTim Danilov / Art of YouTube on X.', '']
  ];

  // Create table
  var table = body.appendTable(segments);

  // Style header row
  var headerRow = table.getRow(0);
  for (var c = 0; c < 3; c++) {
    var cell = headerRow.getCell(c);
    cell.setBackgroundColor('#1a1a2e');
    var text = cell.editAsText();
    text.setBold(true);
    text.setForegroundColor('#ffffff');
    text.setFontSize(11);
  }

  // Style segment number column and section titles
  for (var r = 1; r < table.getNumRows(); r++) {
    var row = table.getRow(r);
    // Style segment number
    var numCell = row.getCell(0);
    var numText = numCell.editAsText();
    numText.setBold(true);
    numText.setForegroundColor('#e94560');
    numText.setFontSize(13);

    // Bold the first line (title) of the script column
    var scriptCell = row.getCell(1);
    var scriptText = scriptCell.editAsText();
    var fullText = scriptText.getText();
    var firstNewline = fullText.indexOf('\n');
    if (firstNewline > 0) {
      scriptText.setBold(0, firstNewline - 1, true);
    } else {
      scriptText.setBold(true);
    }

    // Alternate row background
    if (r % 2 === 0) {
      for (var c2 = 0; c2 < 3; c2++) {
        row.getCell(c2).setBackgroundColor('#f5f5f5');
      }
    }
  }

  // Set column widths (approximate)
  // Column 0 (#): narrow, Column 1 (Script): wide, Column 2 (Visuals): medium
  var tableWidth = 650; // approximate page width in points
  for (var r2 = 0; r2 < table.getNumRows(); r2++) {
    table.getRow(r2).getCell(0).setWidth(30);
    table.getRow(r2).getCell(1).setWidth(400);
    table.getRow(r2).getCell(2).setWidth(220);
  }

  doc.saveAndClose();
  Logger.log('Storyboard created successfully!');
}
""".strip()


async def main():
    browser = await create_browser("openart-session")
    page = browser.page

    # Step 1: Open the doc
    print("[1] Opening Google Doc...", flush=True)
    await page.goto(GDOC_URL)
    await page.wait_for_timeout(6000)

    # Dismiss popups
    for _ in range(3):
        await page.keyboard.press("Escape")
        await page.wait_for_timeout(300)

    # Step 2: Open Apps Script via Extensions menu
    print("[2] Opening Apps Script editor...", flush=True)

    # Click Extensions menu
    extensions_menu = page.locator('text="Extensions"').first
    await extensions_menu.click()
    await page.wait_for_timeout(1500)

    # Click "Apps Script"
    apps_script = page.locator('text="Apps Script"')
    await apps_script.click()
    await page.wait_for_timeout(5000)

    # Apps Script opens in a new tab
    # Switch to the new tab
    pages = page.context.pages
    print(f"  Open tabs: {len(pages)}", flush=True)

    if len(pages) > 1:
        script_page = pages[-1]  # Last opened tab
        await script_page.wait_for_load_state('domcontentloaded')
        await script_page.wait_for_timeout(5000)
        print(f"  Script editor URL: {script_page.url[:60]}", flush=True)
    else:
        print("  ERROR: Apps Script tab did not open!", flush=True)
        await browser.close()
        return

    # Step 3: Clear existing code and paste our script
    print("[3] Pasting Apps Script code...", flush=True)

    # Screenshot the editor
    await script_page.screenshot(path=r"C:\Users\Deltoro\Desktop\Money_groot\screenshots\apps_script.png")

    # The code editor is a Monaco editor or similar
    # Try to find the code area and clear it
    await script_page.wait_for_timeout(3000)

    # Click into the code editor
    try:
        # Apps Script uses .monaco-editor or similar
        editor = script_page.locator('.monaco-editor textarea, .CodeMirror textarea, [role="textbox"]').first
        await editor.click(timeout=5000)
    except Exception:
        # Fallback: click in the center of the page
        await script_page.mouse.click(500, 400)

    await script_page.wait_for_timeout(1000)

    # Select all and delete existing code
    await script_page.keyboard.press("Control+a")
    await script_page.wait_for_timeout(300)
    await script_page.keyboard.press("Backspace")
    await script_page.wait_for_timeout(500)

    # Type the script (use clipboard for speed)
    import win32clipboard
    win32clipboard.OpenClipboard()
    try:
        win32clipboard.EmptyClipboard()
        win32clipboard.SetClipboardText(APPS_SCRIPT)
    finally:
        win32clipboard.CloseClipboard()

    await script_page.keyboard.press("Control+v")
    await script_page.wait_for_timeout(2000)

    await script_page.screenshot(path=r"C:\Users\Deltoro\Desktop\Money_groot\screenshots\apps_script_pasted.png")

    # Step 4: Save the script (Ctrl+S)
    print("[4] Saving script...", flush=True)
    await script_page.keyboard.press("Control+s")
    await script_page.wait_for_timeout(3000)

    # Step 5: Run the script
    print("[5] Running script...", flush=True)

    # Click the Run button (play icon) or use Ctrl+R
    # In new Apps Script editor, the Run button is at the top
    try:
        run_btn = script_page.locator('button:has-text("Run"), [aria-label="Run"]').first
        await run_btn.click(timeout=5000)
    except Exception:
        # Try keyboard shortcut
        await script_page.keyboard.press("Control+r")

    await script_page.wait_for_timeout(3000)

    # There might be an authorization dialog
    await script_page.screenshot(path=r"C:\Users\Deltoro\Desktop\Money_groot\screenshots\apps_script_run.png")

    # Check for authorization dialog
    try:
        review_btn = script_page.get_by_text("Review permissions")
        if await review_btn.is_visible(timeout=3000):
            print("  Authorization required, clicking Review permissions...", flush=True)
            await review_btn.click()
            await script_page.wait_for_timeout(3000)

            # A popup window might open for Google auth
            auth_pages = script_page.context.pages
            if len(auth_pages) > len(pages):
                auth_page = auth_pages[-1]
                await auth_page.wait_for_load_state('domcontentloaded')
                await auth_page.wait_for_timeout(3000)

                # Click the account to authorize
                try:
                    account = auth_page.locator('[data-email]').first
                    await account.click(timeout=5000)
                    await auth_page.wait_for_timeout(3000)
                except Exception:
                    await auth_page.screenshot(path=r"C:\Users\Deltoro\Desktop\Money_groot\screenshots\auth_page.png")

                # "Advanced" -> "Go to Untitled project (unsafe)"
                try:
                    advanced = auth_page.get_by_text("Advanced")
                    if await advanced.is_visible(timeout=3000):
                        await advanced.click()
                        await auth_page.wait_for_timeout(1000)

                        unsafe = auth_page.locator('text=/Go to.*unsafe/')
                        if await unsafe.is_visible(timeout=3000):
                            await unsafe.click()
                            await auth_page.wait_for_timeout(2000)
                except Exception:
                    pass

                # "Allow" button
                try:
                    allow = auth_page.get_by_text("Allow", exact=True)
                    if await allow.is_visible(timeout=3000):
                        await allow.click()
                        await auth_page.wait_for_timeout(3000)
                except Exception:
                    pass

    except Exception:
        pass

    # Wait for script execution
    print("  Waiting for script to finish...", flush=True)
    await script_page.wait_for_timeout(10000)

    await script_page.screenshot(path=r"C:\Users\Deltoro\Desktop\Money_groot\screenshots\apps_script_done.png")

    # Step 6: Switch back to the doc and verify
    print("[6] Verifying in document...", flush=True)
    doc_page = pages[0]
    await doc_page.reload()
    await doc_page.wait_for_timeout(5000)

    await doc_page.keyboard.press("Control+Home")
    await doc_page.wait_for_timeout(1000)
    await doc_page.screenshot(path=r"C:\Users\Deltoro\Desktop\Money_groot\screenshots\storyboard_final.png")

    # Scroll down
    for _ in range(3):
        await doc_page.keyboard.press("PageDown")
        await doc_page.wait_for_timeout(300)
    await doc_page.screenshot(path=r"C:\Users\Deltoro\Desktop\Money_groot\screenshots\storyboard_final_mid.png")

    print("DONE!", flush=True)
    await browser.close()

asyncio.run(main())
