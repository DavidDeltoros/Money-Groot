# Gemini Web App - Image Generation Skill Guide

## What it does
Google's Gemini (gemini.google.com) generates images directly in the chat interface. Paid accounts get unlimited generations with Gemini Pro.

## Free/Paid tier limits
- **Free:** ~100 images/day with Gemini 2.5 Flash, ~3/day with Gemini 3 Pro
- **API free tier:** 500 requests/day (no credit card needed) via Google AI Studio
- **Paid (AI Plus/Pro/Ultra):** Higher limits, not publicly documented
- **Reset:** App limits refill throughout day; API resets at midnight Pacific Time
- **Resolution:** Free = 1K max, AI Plus/Pro = 2K, AI Ultra = 4K

## How to use it (step-by-step)

### Browser method:
1. Go to `https://gemini.google.com/app`
2. Sign in with Google account
3. In the chat box, type your prompt starting with "Generate an image:" or just describe what you want
4. Press Enter
5. Wait 10-30 seconds for generation
6. Image appears inline in the chat
7. Click the image to see full size
8. Right-click → "Save image as" to download

### For 9:16 vertical images:
Include "vertical 9:16 aspect ratio" in your prompt. There is NO aspect ratio UI control in the web app.

**Tested:** Prompt with "vertical 9:16 aspect ratio composition" produced a 572x1024 image. It works.

**WARNING:** Aspect ratio in the web app is INCONSISTENT. Sometimes Gemini ignores it and defaults to 1:1 or 16:9.

**Reliable workaround ("blank canvas" method):**
1. Create a blank white image at exactly 1080x1920 pixels (9:16)
2. Upload it as the LAST attachment in your prompt
3. Add: "Use the last uploaded image as the layout canvas"
4. Gemini will match the dimensions of the uploaded image

**Via API:** Aspect ratio works reliably every time. Use `aspect_ratio="9:16"` in ImageConfig.

### For 3D Pixar/cartoon animation style:
Use these keywords in your prompt:
- "3D Pixar animation style"
- "cartoon render"
- "high quality 3D render"
- "cinematic lighting"
- "dramatic lighting from above"

### Prompt structure that works:
```
Generate an image: 3D Pixar animation style, [scene description], 
[lighting description], [camera angle], [color scheme], 
vertical 9:16 aspect ratio composition for YouTube Shorts, 
high quality render
```

### Example (tested, working):
```
Generate an image: 3D Pixar animation style, four cute robot characters 
standing around a table covered in stacks of cash money, dramatic lighting 
from above, cinematic wide shot, dark blue and gold color scheme, 
vertical 9:16 aspect ratio composition for YouTube Shorts, high quality render
```
**Result:** Generated a clean 3D animated scene with 4 robot characters, dramatic spotlight, cash on table. Quality: 8.5/10.

## Automation with browser toolkit
```python
import asyncio, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
sys.path.insert(0, r'C:\Users\Deltoro\Desktop\Claude Important')
from browser_toolkit import create_browser

async def gemini_generate_image(prompt, output_screenshot=None):
    browser = await create_browser('openart-session')  # profile with Google login
    await browser.goto('https://gemini.google.com/app', wait='commit')
    await browser.sleep(8)
    
    # Dismiss any popups
    for btn in ['Close', 'Got it']:
        try:
            await browser.click(btn)
            await browser.sleep(1)
        except:
            pass
    
    # Type prompt and submit
    await browser.click('[role="textbox"]')
    await browser.sleep(1)
    await browser.type_text('[role="textbox"]', prompt, human=False, clear=True)
    await browser.sleep(1)
    await browser.press('Enter')
    
    # Wait for generation (10-30 seconds)
    await browser.sleep(25)
    
    if output_screenshot:
        await browser.screenshot(output_screenshot)
    
    # Check result
    images = await browser.scrape_images()
    large_images = [img for img in images if img.get('width', 0) > 100]
    
    await browser.close()
    return large_images
```

## Downloading images
- **ALWAYS use "Download full size"** button (hover over image) — do NOT right-click save (gives compressed preview)
- Images are blob URLs — `scrape_images()` can't download them via src

## Character consistency across multiple images
1. **Write an extremely detailed character description** (skin tone, hair, eyes, clothes, accessories)
2. **Repeat the FULL description in EVERY prompt** — Gemini doesn't reliably remember across turns
3. **Upload a reference image** + say "Use this character as reference" or "Maintain the likeness"
4. **Keep the conversation in one session** — multi-turn helps maintain context
5. **Pre-generate a reusable character spec:** Ask Gemini (text mode) to write a detailed character description, then paste it into every image prompt

## Best prompt formula
```
[Subject] + [Action/Pose] + [Environment] + [Lighting] + [Style] + [Camera] + [Mood]
```
- Write descriptive paragraphs, not keyword lists — Gemini responds better to narrative
- Use cinematic language: "85mm portrait lens", "Dutch angle", "wide-angle shot", "bokeh"
- Specify materials: "smooth plastic skin", "felt fabric clothing", "glossy eyes"
- Include mood: "whimsical", "cozy", "epic", "playful"

## Tips & gotchas
- **"Generate an image:" prefix** helps Gemini understand you want an image, not text
- **If it generates text instead of image** — rephrase: "Create a picture of..." or use the "Create image" button
- **502 errors** are common — just refresh
- **Session profile:** Use `openart-session` (has Google login saved)
- **Chat input is `div[role="textbox"]` with class `ql-editor`** — not a standard textarea
- **Content restrictions:** No real people, no copyrighted characters, no violence/gore, no explicit content
- **SynthID watermark** embedded in all generated images (invisible)
- **"4K" or "8K" in prompt** affects visual detail but NOT actual pixel dimensions

## Tested: 2026-04-13 | Status: Working
