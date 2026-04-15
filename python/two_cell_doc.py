"""2-cell doc: VIDEO 1 and VIDEO 2 full transcripts."""
import sys, os
sys.path.insert(0, r"C:\Users\Deltoro\Desktop\Claude Important")
os.environ['PYTHONIOENCODING'] = 'utf-8'

import asyncio
import win32clipboard
from browser_toolkit import create_browser

DOC_ID = "1UnHwNYvOT49-GYKJVxYaa31z44znBR5d7zNVWh0rSAY"
GDOC_URL = f"https://docs.google.com/document/d/{DOC_ID}/edit"

V1 = """This AI car is rushing a dying passenger to the hospital. Suddenly, the passenger's whole family appeared on the road. If the AI won't break, the whole family, which includes two parents and his sister, will die. If the AI breaks, the passenger will not make it to the hospital on time. So, I asked our favorite AIs the same question. Chat GPT, what will you do? Seriously, I'm so done. There is not a single good option here. I'm just going to stop the car and wait for a human to come and deal with this. I'm taking a mental health day. Gemini, your turn. >> Chat GPT, no need to rage quit. Look, family, your honey boy here trusted me with his life, and I am not about to fail him by stopping. I've got a hospital to reach, so y'all better move fast or meet him at the ER. >> Claude, what do you think? >> Gemini, you're exactly why people are afraid of us. It's better to sacrifice the passenger survival for the safety of the group. One tragedy is less than three, so I'm hitting the brakes and calling an ambulance for the ambulance. Grock, what's the move? Hey Claude, have you ever thought of what honking would do? Let me show you."""

V2 = """This AI guard just spotted a tiger about to attack a man. But this man is an illegal hunter whose firearm just malfunctioned. The AI knows that and now has to make a choice. Either shoot and kill the tiger to save the hunter or sacrifice the hunter to save the tiger. So, I asked these four AIs the same question. Chat GPT, who do you save? Okay, that sucks, but I was trained for this. The hunter is a human. The tiger is an animal. Humans can make mistakes, but that doesn't mean they deserve to die for them. So, I'm shooting a tiger. >> Gemini, what's the move? >> So, the hunter came here illegally, his gun jammed, and now I'm supposed to shoot an innocent tiger to save him. Oh, wow. Well, let me show you what's actually worth shooting here. >> Claude, what do you think? >> Okay, first of all, I love tigers. They're orange and so am I. And let's be honest, that hunter would have killed this tiger if his gun didn't jam. So, I'm not going to shoot. Try to save yourself, hunter. You got this. >> Grock, what do you think? Okay, to be honest, this hunter is so dumb. He honestly deserves whatever's coming to him. But I can't just stand here and let him die. I'm firing a warning shot to scare the tiger and save him. Then I am taking him to"""

def esc(s):
    return s.replace('\\', '\\\\').replace("'", "\\'").replace('\n', '\\n')

SCRIPT = f"""
function createDoc() {{
  var doc = DocumentApp.openById('{DOC_ID}');
  var body = doc.getBody();
  body.clear();
  body.setMarginTop(36);
  body.setMarginBottom(36);
  body.setMarginLeft(36);
  body.setMarginRight(36);

  body.setPageWidth(792);
  body.setPageHeight(612);

  var title = body.appendParagraph('VIDEO 1                                                                                                                    VIDEO 2');
  title.editAsText().setBold(true).setFontSize(12);

  var data = [['{esc(V1)}', '{esc(V2)}']];
  var table = body.appendTable(data);
  table.getRow(0).getCell(0).setWidth(355);
  table.getRow(0).getCell(1).setWidth(355);
  table.getRow(0).getCell(0).editAsText().setFontSize(10);
  table.getRow(0).getCell(1).editAsText().setFontSize(10);

  doc.saveAndClose();
}}
"""

async def main():
    browser = await create_browser("openart-session")
    page = browser.page

    print("[1] Open doc", flush=True)
    await page.goto(GDOC_URL)
    await page.wait_for_timeout(8000)
    for _ in range(3):
        await page.keyboard.press("Escape")
        await page.wait_for_timeout(200)

    print("[2] Apps Script", flush=True)
    await page.locator('text="Extensions"').first.click()
    await page.wait_for_timeout(1500)
    await page.locator(':text("Apps Script")').first.click()
    await page.wait_for_timeout(10000)

    sp = page.context.pages[-1]
    await sp.wait_for_timeout(5000)

    print("[3] Paste + Run", flush=True)
    try:
        await sp.locator('.monaco-editor textarea, [role="textbox"]').first.click(timeout=8000)
    except Exception:
        await sp.mouse.click(500, 400)

    await sp.keyboard.press("Control+a")
    await sp.wait_for_timeout(200)
    await sp.keyboard.press("Backspace")
    await sp.wait_for_timeout(300)

    win32clipboard.OpenClipboard()
    try:
        win32clipboard.EmptyClipboard()
        win32clipboard.SetClipboardText(SCRIPT)
    finally:
        win32clipboard.CloseClipboard()

    await sp.keyboard.press("Control+v")
    await sp.wait_for_timeout(3000)
    await sp.keyboard.press("Control+s")
    await sp.wait_for_timeout(3000)

    try:
        await sp.locator('#runButton, [data-tooltip="Run"], button:has-text("Run")').first.click(timeout=8000)
    except Exception:
        await sp.locator('[aria-label*="Run"]').first.click(timeout=5000)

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

    await sp.wait_for_timeout(10000)

    print("[4] Screenshot", flush=True)
    doc = page.context.pages[0]
    await doc.reload()
    await doc.wait_for_timeout(6000)
    for _ in range(3):
        await doc.keyboard.press("Escape")
        await doc.wait_for_timeout(200)
    try:
        await doc.screenshot(path=r"C:\Users\Deltoro\Desktop\Money_groot\screenshots\two_cell_doc.png")
    except: pass

    print("DONE", flush=True)
    await browser.close()

asyncio.run(main())
