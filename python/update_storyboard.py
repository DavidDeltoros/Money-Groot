"""
3-column storyboard: SCRIPT, VISUALS (empty for David), COMMENTS (change notes).
No # column.
"""
import sys, os
sys.path.insert(0, r"C:\Users\Deltoro\Desktop\Claude Important")
os.environ['PYTHONIOENCODING'] = 'utf-8'

import asyncio
import win32clipboard
from browser_toolkit import create_browser

GDOC_URL = "https://docs.google.com/document/d/11YZpyPbaen_MgHeVFU8FtLMR4lKL5InvJ0X_XxwHoWo/edit"

GREEN = '#c6efce'
BLUE = '#bdd7ee'
YELLOW = '#fff2cc'
WHITE = '#ffffff'
GRAY = '#e0e0e0'

# (script, visuals, comment, color)
ROWS = [
    ('SCRIPT / NARRATION', 'VISUALS', 'COMMENTS', None),

    ('[HOOK - 0:00-0:30]  Tim rewrites hook', '', 'WAIT FOR TIM', GRAY),
    ('These 3D animation shorts are absolutely blowing up right now, getting millions of views.', '', '', WHITE),
    ('100,000 subscribers with just 20 videos. Every video averages 5-16 million views. Biggest: 16 million.', '', '', WHITE),
    ('Monetized on Shorts. $0.10 RPM x 150M views = over $15,000 from 20 videos.', '', '', WHITE),
    ("I'll teach you how to create the exact same channel using AI. Instead of paying hundreds per video, you'll make these for free.", '', "NEW: Tim's $0 vs $150 angle", GREEN),

    ('[SELL THE IDEA - 0:30-1:00]  NEW SECTION', '', "Tim: 'Sell idea before tutorial'", BLUE),
    ('3D animation style + AI character voices. 4 AI characters given same impossible dilemma, each answers differently.', '', '', WHITE),
    ('', 'CREATE: Polemod transcript in Google Doc with color-coded comments (HOOK, SETUP, CHARACTER 1-3, WILDCARD). Alexander animates comments appearing.', "Like Art of War workshop breakdown", YELLOW),
    ("But here's where it gets interesting.", '', '', WHITE),
    ("Instead of copying Polemod's car dilemmas, we Niche Bend this format.", '', '', WHITE),

    ('[NICHE BENDING - 1:00-1:30]', '', '', GRAY),
    ("Niche Bending - strategy from Tim Danilov. Take proven viral format, extract skeleton, apply to different niche. Don't copy. Bend.", '', "CHANGED: Removed 'Art of YouTube team'", GREEN),
    ('', "CREATE: Animate skeleton being pulled out of transcript like a blueprint", '', YELLOW),
    ("1. Set up impossible choice\\n2. Ask 4 characters same question\\n3. Each answers in character\\n4. Last one breaks rules, finds third option", '', '', WHITE),
    ('Works with ANY topic where a hard decision exists.', '', '', WHITE),

    ('[FINANCE BEND - 1:30-2:00]', '', '', GRAY),
    ('Bending into personal finance - this niche has much higher RPM.', '', "NEW: RPM reason for finance", GREEN),
    ('', "CREATE: RPM comparison screenshots. Entertainment ($0.05-0.10) vs Finance ($0.15-0.50+)", '', YELLOW),
    ('"I gave 4 AIs $100,000 to spend ONE way to become rich."', '', '', WHITE),
    ('ChatGPT: "Index fund." Gemini: "A house." Claude: "Pay off education loan."', '', '', WHITE),
    ("Make every answer more controversial - sparks debates in comments. Comments drive algorithm. Algorithm drives views.", '', "NEW: Controversy = engagement", GREEN),
    ('Skeleton stays the same, niche is different, audience is different.', '', '', WHITE),

    ('[BEND IT FURTHER - 2:00-2:20]', '', '', GRAY),
    ('You can bend this into anything.', '', '', WHITE),
    ('', "CREATE: 3 MOCK CHANNEL PROFILES\\n- 'AI Football Dilemmas' (stadium)\\n- 'AI Crime Dilemmas' (noir)\\n- 'AI Survival Island' (jungle)\\nEach: avatar, name, banner, fake counts\\nAlexander animates each appearing", "Tim: NOT just text. Visual mock channels", YELLOW),
    ('AIs control football team. AIs plan perfect crime. AIs survive deserted island.', '', '', WHITE),
    ("Format is endless - not about cars, it's about opinions.", '', '', WHITE),

    ('[TRANSITION - 2:20-2:25]', '', '', GRAY),
    ("Now here's how to actually make the video.", '', '', WHITE),

    ('[STEP 1: SCRIPT - 2:25-3:00]', '', '', GRAY),
    ('Copy the master prompt from the document I prepared for you. Link in description.', '', "CHANGED: 'my document' - premium feel", GREEN),
    ('', "CREATE: Notion-style prompt doc (Nick Invests ref)\\nGate behind email form. NOT free download", "Tim: Beautiful doc + email gate", YELLOW),
    ('Open ChatGPT or Claude. Paste the prompt and send it.', '', '', WHITE),
    ("You'll get 5 dilemma scenarios. Type 'more' for more.", '', '', WHITE),
    ("Because of my master prompt, just pick one, send it - full script with all 4 responses. Ready to go.", '', "NEW: Sell the prompt", GREEN),
    ('', "CREATE: Color-coded script in Google Doc\\nRED=Dilemma BLUE=Question\\nGREEN=ChatGPT ORANGE=Gemini\\nPURPLE=Claude YELLOW=Grok\\nAnimate like workshop", "Same style as workshop", YELLOW),
    ('Script structure: dilemma, ask 4 AIs, each responds, Grok finds unexpected option.', '', '', WHITE),

    ('[STEP 2: VOICEOVER - 3:00-3:15]', '', "Tim: Don't waste time here", GRAY),
    ('5 voices - narrator + 4 AI characters.', '', '', WHITE),
    ("ElevenLabs. Free tier to start, Starter plan ~$5/month for production.", '', "CHANGED: Honest pricing added", GREEN),
    ('Pick voices matching personality. Generate each line separately.', '', "CHANGED: Simplified", GREEN),
    ('', 'RECORD: Fast-forward ElevenLabs. 10 sec MAX', '', YELLOW),

    ('[STEP 3: VISUALS - 3:15-3:50]', '', '', GRAY),
    ("Second prompt from my document - image generation prompt - paste into ChatGPT with scene description.", '', "CHANGED: References document", GREEN),
    ('Generates detailed image prompt. Repeat for every scene.', '', '', WHITE),
    ('On screen you can see all scenes you need.', '', "CHANGED: Visual only, don't narrate", GREEN),
    ('Go to Gemini. Paste, 9x16, generate, download. Repeat all scenes.', '', "CHANGED: Gemini only. No Midjourney", GREEN),

    ('[STEP 4: ANIMATION - 3:50-4:30]', '', '', GRAY),
    ('Add files to folder. Kling AI. Google Veo 3.1 model.', '', "CHANGED: Specific model", GREEN),
    ('Upload scene. 9x16. Paste prompt. 3-5 seconds. Generate.', '', '', WHITE),
    ("Animate EVERY scene. No static - separates from generic AI.", '', "CHANGED: Was 'static OK'. Now animate all", GREEN),
    ("Anti-slop: specific prompts, camera movement, lighting, mood, texture. If flat, use upscaler.", '', "NEW: Tim's anti-slop tips", BLUE),

    ('[STEP 5: EDITING - 4:30-5:05]', '', '', GRAY),
    ("Put clips side by side with Polemod. 95% same quality.", '', "NEW: Comparison moment", BLUE),
    ("Haven't spent a dollar. Polemod spends $150 per video.", '', "NEW: $0 vs $150", BLUE),
    ('', 'CREATE: Split-screen your Short vs Polemod. 5 seconds.', '', YELLOW),
    ('CapCut: clips in order, match voiceover, transitions, auto-captions.', '', "CHANGED: Simplified per Tim", GREEN),
    ('', 'RECORD: Fast-forward CapCut. 10-15 sec max.', '', YELLOW),
    ('45-90 sec. Each character 10-15 sec. Grok last, most time.', '', '', WHITE),
    ('Dramatic music during setup. Drop when Grok speaks - silence for punchline.', '', '', WHITE),

    ('[FINAL RESULT - 5:05-5:35]  NEW SECTION', '', 'Entire section from Tim', BLUE),
    ("Now let's see the final result.", '', '', BLUE),
    ('', 'CREATE: ONE completed finance Short. Plays FULL SCREEN.', 'This is the proof. Make the actual Short.', YELLOW),
    ("Very close to Polemod. Hundreds of millions of views.", '', '', BLUE),
    ('Bend into sports, history, gaming. Execute fast - own the niche.', '', '', BLUE),

    ('[CTA - 5:35-5:55]', '', '', GRAY),
    ("Thanks to Tim Danilov for Niche Bending. His Twitter in description.", '', "CHANGED: Tim credit + Twitter", GREEN),
    ("Copy-and-paste prompts. Script prompt, image prompt, all of it.", '', "NEW: Sell the document", BLUE),
    ("Document linked below. Fill out form with email, I'll send prompts.", '', "NEW: Email gate needed", BLUE),
]

def esc(s):
    return s.replace('\\', '\\\\').replace("'", "\\'").replace('\n', '\\n')

js_rows = "[\n"
for row in ROWS:
    script, vis, com, color = row
    c = f"'{color}'" if color else 'null'
    js_rows += f"    ['{esc(script)}', '{esc(vis)}', '{esc(com)}', {c}],\n"
js_rows += "  ]"

SCRIPT = f"""
function createStoryboard() {{
  var doc = DocumentApp.openById('11YZpyPbaen_MgHeVFU8FtLMR4lKL5InvJ0X_XxwHoWo');
  var body = doc.getBody();
  body.clear();
  body.setPageWidth(792);
  body.setPageHeight(612);
  body.setMarginTop(36);
  body.setMarginBottom(36);
  body.setMarginLeft(36);
  body.setMarginRight(36);

  var title = body.appendParagraph('POLEMOD TUTORIAL V2 (TIM) - STORYBOARD');
  title.setHeading(DocumentApp.ParagraphHeading.HEADING1);
  title.setAlignment(DocumentApp.HorizontalAlignment.CENTER);
  var legend = body.appendParagraph('GREEN = Tim fix  |  BLUE = New from Tim  |  YELLOW = Asset YOU create  |  White = Unchanged');
  legend.setFontSize(8);
  legend.setAlignment(DocumentApp.HorizontalAlignment.CENTER);
  body.appendParagraph('');

  var data = {js_rows};
  var table = body.appendTable(data.map(function(r) {{ return [r[0], r[1], r[2]]; }}));

  var hdr = table.getRow(0);
  for (var c = 0; c < 3; c++) {{
    hdr.getCell(c).setBackgroundColor('#1a1a2e');
    var t = hdr.getCell(c).editAsText();
    t.setBold(true);
    t.setForegroundColor('#ffffff');
    t.setFontSize(9);
  }}

  for (var r = 1; r < table.getNumRows(); r++) {{
    var row = table.getRow(r);
    var color = data[r][3];
    if (color) {{
      for (var c2 = 0; c2 < 3; c2++) row.getCell(c2).setBackgroundColor(color);
    }}

    var scriptT = row.getCell(0).editAsText().getText();
    // Section headers
    if (scriptT.indexOf('[') === 0) {{
      row.getCell(0).editAsText().setBold(true);
      row.getCell(0).editAsText().setFontSize(8);
    }} else {{
      row.getCell(0).editAsText().setFontSize(9);
    }}

    row.getCell(1).editAsText().setFontSize(8);
    row.getCell(2).editAsText().setFontSize(8);

    // Bold prefixes in visuals
    var visT = row.getCell(1).editAsText().getText();
    if (visT.indexOf('CREATE:') === 0) {{
      row.getCell(1).editAsText().setBold(0, 6, true);
      row.getCell(1).editAsText().setForegroundColor(0, 6, '#c45100');
    }} else if (visT.indexOf('RECORD:') === 0) {{
      row.getCell(1).editAsText().setBold(0, 6, true);
      row.getCell(1).editAsText().setForegroundColor(0, 6, '#c45100');
    }}

    // Bold prefixes in comments
    var comT = row.getCell(2).editAsText().getText();
    if (comT.indexOf('NEW:') === 0) {{
      row.getCell(2).editAsText().setBold(0, 3, true);
    }} else if (comT.indexOf('CHANGED:') === 0) {{
      row.getCell(2).editAsText().setBold(0, 7, true);
    }} else if (comT.indexOf('WAIT') === 0) {{
      row.getCell(2).editAsText().setBold(true);
      row.getCell(2).editAsText().setForegroundColor('#cc0000');
    }} else if (comT.indexOf('Tim:') === 0) {{
      row.getCell(2).editAsText().setBold(0, 3, true);
    }}
  }}

  for (var r2 = 0; r2 < table.getNumRows(); r2++) {{
    table.getRow(r2).getCell(0).setWidth(260);
    table.getRow(r2).getCell(1).setWidth(250);
    table.getRow(r2).getCell(2).setWidth(200);
  }}

  doc.saveAndClose();
}}
"""

async def main():
    browser = await create_browser("openart-session")
    page = browser.page

    print("[1] Opening doc...", flush=True)
    await page.goto(GDOC_URL)
    await page.wait_for_timeout(8000)
    for _ in range(3):
        await page.keyboard.press("Escape")
        await page.wait_for_timeout(200)

    print("[2] Apps Script...", flush=True)
    await page.locator('text="Extensions"').first.click()
    await page.wait_for_timeout(1500)
    await page.locator(':text("Apps Script")').first.click()
    await page.wait_for_timeout(10000)

    all_pages = page.context.pages
    sp = all_pages[-1]
    await sp.wait_for_timeout(5000)

    print("[3] Paste + Save + Run...", flush=True)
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

    print("[4] Waiting...", flush=True)
    await sp.wait_for_timeout(10000)

    print("[5] Checking...", flush=True)
    doc = all_pages[0]
    await doc.reload()
    await doc.wait_for_timeout(6000)
    for _ in range(3):
        await doc.keyboard.press("Escape")
        await doc.wait_for_timeout(200)

    await doc.keyboard.press("Control+Home")
    await doc.wait_for_timeout(1000)
    try: await doc.screenshot(path=r"C:\Users\Deltoro\Desktop\Money_groot\screenshots\v2_3col_top.png")
    except: pass
    for _ in range(4):
        await doc.keyboard.press("PageDown")
        await doc.wait_for_timeout(200)
    try: await doc.screenshot(path=r"C:\Users\Deltoro\Desktop\Money_groot\screenshots\v2_3col_mid.png")
    except: pass
    await doc.keyboard.press("Control+End")
    await doc.wait_for_timeout(500)
    try: await doc.screenshot(path=r"C:\Users\Deltoro\Desktop\Money_groot\screenshots\v2_3col_end.png")
    except: pass

    print("DONE!", flush=True)
    await browser.close()

asyncio.run(main())
