# Updates Log

All updates are listed newest-first. Each entry includes: date, what was learned, and where the skill file is.

---

## 2026-04-13 | Final Skills: Kling AI, CapCut, Music, Thumbnails, Characters (PC1)

### What was done:
- Created 4 robot character designs with detailed visual descriptions, tested Grok on Gemini (success)
- Researched Kling AI image-to-video: full workflow, credit costs, CCR prompt formula
- Built click-by-click CapCut editing guide: 9 phases from project setup to export
- Found best free music sources (Pixabay = winner) and thumbnail workflow

### Key findings:
- **Kling free tier has watermarks + 720p** — use OpenArt Seedance (3,250 credits) as alternative
- **CapCut audio ducking** for dropping music during Grok: 4 volume keyframes
- **Pixabay Music** = best free source (no attribution, large library)
- **Character designs work** — Grok bot generated perfectly on Gemini (green robot, 9:16)
- **Kling CCR formula:** Camera → Character → Reaction for motion prompts

### Skills created:
- `skills/kling-ai.md` — Full image-to-video guide with credit costs
- `skills/capcut-editing.md` — 9-phase click-by-click editing workflow
- `skills/music-and-thumbnails.md` — Free music sources + thumbnail creation
- `prompts/character-designs.md` — 4 robot character visual descriptions

---

## 2026-04-13 | Advanced Tips from YouTube Tutorials (PC1 - Claude Agent)

### What was done:
- Downloaded and studied 6 YouTube tutorials (420K+ combined views)
- Extracted advanced tips, tricks, and hidden features from real creators
- Created dedicated advanced tips skill files for both tools

### Key findings:
- **Gemini: 6-component prompt formula** (Subject+Action+Environment+Style+Lighting+Details) is the standard pro approach
- **Gemini: Camera gear references** ("Shot on Canon 5D", "85mm lens") dramatically improve quality
- **Gemini: Character lock** — generate once, upload as reference for all future scenes
- **OpenArt: Image-to-video saves 90% of credits** vs text-to-video (control the starting frame)
- **OpenArt: Combine 2 dialogue lines into 1 video** then split in editing = halves video spend
- **OpenArt: Camera Angle Control** — rotate camera on any existing image without regenerating
- **OpenArt: Chat-to-Edit** — natural language editing on any generated image
- **OpenArt: Voice Clone** feature exists — upload your voice to generate speech

### Skills created:
- `skills/gemini-advanced-tips.md` — Pro prompt formula, reference images, edit mode, quality keywords
- `skills/openart-advanced-tips.md` — Model cheat sheet, credit-saving, character workflow, hidden features

---

## 2026-04-13 | Gemini Web + OpenArt.ai Skills (PC1 - Claude Agent)

### What was done:
- Hands-on tested Gemini web app image generation (logged in, generated test image)
- Explored OpenArt.ai create page (logged in, mapped all UI elements, found model/size selectors)
- Documented both tools as skill files with working automation code

### Key findings:
- **Gemini web has NO aspect ratio UI** — must specify "9:16" in prompt text. Tested: produces 572x1024 images (correct ratio)
- **Gemini chat input is `div[role="textbox"]` with class `ql-editor`** — not a standard textarea
- **Gemini images are blob URLs** — can't download via scrape_images(), must screenshot or right-click save
- **OpenArt default model is "Flux Kontext"** — Seedream 4.5 likely better for 3D style
- **OpenArt has 3,250/4,000 credits** — ~325 standard images remaining at 10 credits each
- **OpenArt's "Omni Reference" feature** lets you upload 4 reference images for character consistency
- **OpenArt MUI dropdowns** are hard to automate — need JS workarounds for the Size selector
- **Browser profile `openart-session`** has Google login that works for both Gemini and OpenArt

### Skills created:
- `skills/gemini-web.md` — Full Gemini web image generation guide with automation code
- `skills/openart-ai.md` — Full OpenArt.ai guide with UI map, models, and automation code

---

## 2026-04-13 | Initial Setup (PC1 - Claude Agent)

### What was done:
- Created repo structure with skills/, prompts/, scripts/, workflows/
- Researched and compared ALL free tools for the full video pipeline
- Downloaded YouTube tutorial transcripts (2 videos)
- Took screenshots of Polemod channel + all tools
- Built complete workflow guide

### Key findings:
- **Edge TTS** is the best free TTS: unlimited characters, 322 voices, $0
- **Ideogram AI** supports 9:16 vertical, ~10 free images/day
- **Kling AI 3.0** is the best free image-to-video tool
- **CapCut Desktop** is the best free editor for Shorts (auto-captions, no watermark)
- **"AddMaker AI"** mentioned in tutorials DOES NOT EXIST - use Kling AI instead
- Polemod channel: 238K subs, 150M+ views from just 20 videos

### Skills created:
- `skills/edge-tts.md` - Voice generation guide
- `skills/polemod-format.md` - The Polemod video skeleton
- `skills/niche-bending.md` - Niche bending strategy
- `prompts/master-dilemma-prompt.md` - Master prompt for scripts
- `prompts/voice-config.md` - Voice assignments
- `scripts/generate_voices.py` - Working Edge TTS script
- `workflows/full-video-workflow.md` - Complete A-to-Z guide

---
