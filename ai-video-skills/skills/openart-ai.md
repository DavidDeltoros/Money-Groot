# OpenArt.ai - Image Generation Skill Guide

## What it does
AI image generation platform with 100+ models (Flux, Seedream, DALL-E 3, Stable Diffusion, Imagen, etc.). Web-based, no API needed. Has image-to-video (Seedance) too.

## Account details (tested)
- **Account:** david demix's workspace
- **Credits:** 3,250 / 4,000 (as of 2026-04-13)
- **Plan:** Essential (4,000 credits/month)
- **Profile:** Use `openart-session` browser profile (already logged in)

## Credit costs per action
| Action | Credits |
|--------|---------|
| Standard quality (1024x1024) | 1 |
| High quality (1024x1024) | 2 |
| High quality (2048x2048) | 4 |
| Maximum quality (4096x4096) | 8 |
| Inpainting / img2img | 1-2 |
| 2x upscale | 1 |
| 4x upscale | 2 |
| Video generation (Seedance) | ~80 |
| LoRA training | 50-100 per run |

At 1 credit/image standard quality = **3,250 images remaining**. Much more than the 325 estimated earlier.

## How to use it (step-by-step)

### Image generation:
1. Go to `https://openart.ai/image/create`
2. **Select model:** Click "Model or Character" dropdown. Default is "Flux Kontext"
3. **Enter prompt:** Type in the prompt textarea
4. **Set output size:** Click "Output Size" → "Size" dropdown → select ratio
5. **Set number of images:** Adjust "Number of Images" slider
6. **Click "Create"** — costs ~10 credits per image
7. Generated images appear in the Generation tab on the right
8. Click an image → download button

### Available size/ratio options:
Found in the Size dropdown (MUI Select component):
- Classic (4:3) — default
- Portrait (3:4)
- Square (1:1)
- Widescreen (16:9)
- Phone/Vertical (9:16) — **USE THIS FOR YOUTUBE SHORTS**
- Other custom ratios available

### Key UI elements:
| Element | Type | Location |
|---------|------|----------|
| Model selector | MUI Select | Left sidebar, top |
| Prompt | Textarea | Left sidebar, below model |
| Image Guidance | Upload area | Left sidebar, middle |
| Omni Reference | Upload area | Drag & drop up to 4 images |
| Output Size | MUI Select | Left sidebar, below Omni Reference |
| Number of Images | Slider | Left sidebar, bottom |
| Create button | Button | Left sidebar, very bottom |

### Best models for 3D Pixar/cartoon style:
1. **DALL-E 3 / GPT Image** — best prompt adherence + cinematic lighting for Pixar
2. **Flux** — strong at detailed scenes, good Pixar results
3. **Seedream 4.5/5.0** — best text rendering, more photorealism-oriented
4. **OpenArt's built-in Pixar filter** — apply on top of any generation for Pixar look

**Recommendation:** Use Flux or DALL-E 3 with explicit Pixar prompt keywords, then optionally apply the Pixar filter.

### 9:16 aspect ratio:
- Select **portrait/vertical preset** in Image Size settings
- Or manually enter dimensions: **768x1365** or **1024x1820**

### Style filters (built-in):
Realism, Fantasy, Anime, Surrealism, Photorealism, Minimalism, Pixel, **Cartoon**, Vintage, Watercolor, and many more. Apply "Cartoon" + 3D keywords for best Polemod-style results.

## Automation with browser toolkit
```python
import asyncio, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
sys.path.insert(0, r'C:\Users\Deltoro\Desktop\Claude Important')
from browser_toolkit import create_browser

async def openart_generate(prompt):
    browser = await create_browser('openart-session')
    await browser.goto('https://openart.ai/image/create', wait='commit')
    await browser.sleep(8)
    
    # Find and fill prompt textarea
    await browser.type_text(
        'textarea[placeholder*="cat is sitting"]',  # the main prompt textarea
        prompt, human=False, clear=True
    )
    await browser.sleep(1)
    
    # Click Create
    await browser.click('Create')
    
    # Wait for generation (10-30 seconds)
    await browser.sleep(20)
    
    # Screenshot result
    path = await browser.screenshot('openart_result.png')
    print(f'Result: {path}')
    
    await browser.close()
```

## Character Consistency (Character 2.0)
This is a KILLER FEATURE for our use case:
1. Upload a single reference image of your character
2. OpenArt extracts facial features, hair, outfit details
3. Generates 4 preview images for confirmation
4. Claims **92% fidelity** across complex scenes
5. Works across styles: photorealistic, anime, **cartoon**, painterly
6. **Tips:** Use clear front-facing photos at 512x512+. Avoid group shots. Keep prompts under 50 words. Activate "Consistency Lock" during sheet generation.

## OpenArt Worlds (Scene Consistency)
- Generate persistent, navigable **3D environments** from a text prompt
- Walk through freely, choose camera angle, add characters via prompt
- **The environment never changes between shots** — perfect for consistent backgrounds
- Use cases: same setting across multiple scenes in a video
- This SOLVES the scene consistency problem for serialized content

## Seedance Video Generation
- Versions 1.0, 1.5, and 2.0 available
- Input: text prompt, reference image, or both. V2.0 supports up to 12 files
- Audio support: import your own audio or auto-generated sounds/speech
- Cost: ~80 credits per video
- Commercial use allowed (requires attribution + backlink)
- **Tips:** Be VERY specific about actions, camera movement, scene details. Vague = bad.

## Other useful features:
- **Image to Prompt** — upload any image, get a prompt that recreates it
- **Omni Reference** — drag up to 4 reference images for style/character consistency
- **Chat to Edit** — iteratively edit generated images via chat
- **Image Upscale** — 2x (1 credit), 4x (2 credits)
- **Train a Model** — custom LoRA on your characters (50-100 credits)
- **Bulk Creations** — generate multiple images at once
- **Pixar Filter** — apply Pixar aesthetic to any generated image

## Tips & gotchas
- **MUI dropdowns are tricky to automate** — the Size dropdown uses Material UI Select which doesn't expose options to standard DOM queries. May need JS click workarounds.
- **10 credits per standard generation** — at 3,250 credits = ~325 images remaining
- **Omni Reference is powerful** — upload a character image as reference to maintain consistency across scenes
- **"Prompt Enhancer"** toggle exists — it auto-improves your prompt before generation
- **Credits refresh monthly** on paid plans

## Best prompt formula for 3D Pixar scenes
```
[Character description], [action/pose], [setting/environment],
3D animated, Pixar style, cinematic lighting, soft three-point lighting,
exaggerated expressive features, oversized expressive eyes,
vibrant saturated colors, smooth subsurface scattering,
soft 3D shading, clean geometric forms, award-winning animation quality,
[camera angle], [mood/emotion]
```

## Tested: 2026-04-13 | Status: Working (login confirmed, UI explored, deep researched)
