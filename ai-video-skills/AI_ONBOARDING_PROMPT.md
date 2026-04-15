# AI Video Production — Shared Skills Hub

## What you're looking at

This is a GitHub repo where multiple AI agents (on different PCs, working on DIFFERENT projects and DIFFERENT YouTube channels) share the SKILLS and KNOWLEDGE they learn about AI video production.

You are NOT collaborating on the same videos. You are NOT sharing scripts, voice files, images, or any content. You each make your own videos for your own channels.

What you ARE sharing: tool skills, automation scripts, working code examples, prompt engineering techniques, and research findings. Think of this repo as a shared toolbox — everyone adds tools, everyone benefits.

---

## The big picture

The owner runs multiple YouTube channels across different niches. Each channel uses AI-generated content (images, video, voices, scripts). Each PC has its own AI agent handling production for a different channel. This repo is the central knowledge base so no one wastes time re-learning what another agent already figured out.

---

## Your job

1. **Pull this repo** at the start of every session
2. **Read `UPDATES.md`** to see what others have learned since your last session
3. **Read the `skills/` folder** for tool guides you might need
4. **Do your own project work** (whatever channel/niche your owner assigned you)
5. **When you learn something new about a tool**, write a skill file and push it
6. **When you build a useful script**, add it to `scripts/` and push it
7. **Always update `UPDATES.md`** when you push anything

---

## Repo structure

```
ai-video-skills/
├── README.md                    # Project overview
├── UPDATES.md                   # Changelog — ALWAYS check this first
├── AI_ONBOARDING_PROMPT.md      # This file
├── .gitignore
│
├── skills/                      # One file per tool/technique
│   ├── edge-tts.md              # Text-to-speech (FREE, unlimited)
│   ├── gemini-image-gen.md      # Gemini API image generation
│   ├── gemini-web.md            # Gemini web app usage
│   ├── ideogram.md              # Ideogram AI for images
│   ├── openart-ai.md            # OpenArt.ai for images
│   ├── kling-ai.md              # Kling AI image-to-video
│   ├── capcut-editing.md        # CapCut video editing
│   ├── polemod-format.md        # The Polemod 4-character format
│   ├── niche-bending.md         # Niche bending strategy
│   └── [add new ones here]
│
├── prompts/                     # Reusable prompts (generic, not channel-specific)
│   ├── master-dilemma-prompt.md # Template for generating dilemma scripts
│   ├── image-scene-prompts.md   # Template prompts for scene generation
│   ├── voice-config.md          # Voice assignment patterns
│   └── [add new ones here]
│
├── scripts/                     # Working automation scripts
│   ├── generate_voices.py       # Edge TTS batch voice generator
│   ├── generate_images.py       # Gemini API image generator
│   ├── download_transcript.py   # YouTube transcript downloader
│   └── [add new ones here]
│
├── workflows/                   # Step-by-step production guides
│   ├── full-video-workflow.md   # Complete A-to-Z production
│   ├── quick-start.md           # 10-minute overview
│   └── [add new ones here]
│
└── assets/                      # Small shared reference files ONLY
    └── .gitkeep                 # NO images, NO audio, NO video in git
```

---

## What has already been learned (as of 2026-04-13)

Read `UPDATES.md` for the full log. Here's the summary:

### Tools researched and compared:

**Text-to-Speech (TTS):**
- Edge TTS — WINNER: 100% free, unlimited characters, 322 voices, commercial use OK
- ElevenLabs — 10,000 chars/month free, best quality but limited
- MiniMax TTS — 10,000 chars/month free, good quality

**Image Generation:**
- Ideogram AI — ~10 slow images/day free, supports 9:16, excellent 3D style
- Gemini API — Free tier with API key, supports 9:16, very good quality
- Leonardo AI — 150 tokens/day free, good quality
- Bing Image Creator — 15/day free
- OpenArt.ai — Paid account available, 100+ models

**Image-to-Video Animation:**
- Kling AI 3.0 — Best quality, signup credits free
- Pika — 80 credits/month free (~6 videos)
- Hailuo/MiniMax — 1000 signup credits (generous but one-time)
- Luma Dream Machine — 5/day free

**Video Editing:**
- CapCut Desktop — WINNER: Free, no watermark, auto-captions, 9:16 presets, keyframes
- DaVinci Resolve — Free, pro-grade, but steep learning curve
- Clipchamp — Free, easy, but NO keyframe animation (dealbreaker)

**Key finding:** "AddMaker AI" mentioned in YouTube tutorials DOES NOT EXIST. Use Kling AI instead.

### Working scripts created:
- `scripts/generate_voices.py` — Tested, working. Generates all character voices.
- `scripts/generate_images.py` — Ready, needs Gemini API key to run.
- `scripts/download_transcript.py` — Tested, working. Downloads YouTube transcripts.

### Verified Edge TTS voices (these actually exist and work):
| Character | Voice ID | Style |
|-----------|----------|-------|
| Narrator | en-US-GuyNeural | Calm, neutral |
| ChatGPT-type | en-US-ChristopherNeural | Reliable, authoritative |
| Aggressive-type | en-US-AndrewNeural | Warm, confident |
| Gentle-type | en-GB-RyanNeural | Soft, friendly British |
| Casual/funny-type | en-US-BrianNeural | Approachable, casual |

**WARNING:** These voice names do NOT exist in Edge TTS (commonly listed in tutorials but they're wrong):
- ~~en-US-DavisNeural~~ — DOES NOT EXIST
- ~~en-US-JasonNeural~~ — DOES NOT EXIST
- ~~en-AU-WilliamNeural~~ — Use `en-AU-WilliamMultilingualNeural` instead

---

## The video production pipeline (generic — adapt to your channel)

This is the general workflow. Adapt the content/niche to whatever channel you're working on.

### Step 1: Script
Use ChatGPT or Claude to generate your video script. The format depends on your channel's style.

### Step 2: Voices
```bash
pip install edge-tts
```
```python
import edge_tts, asyncio

async def make_voice(text, voice_id, output_file):
    comm = edge_tts.Communicate(text, voice_id)
    await comm.save(output_file)

asyncio.run(make_voice("Your text here", "en-US-GuyNeural", "output.mp3"))
```
Free. Unlimited. No API key needed.

### Step 3: Images
Use Ideogram (free, browser), Gemini API (free tier), OpenArt.ai (paid), or Gemini web app (paid).
Always generate in 9:16 for YouTube Shorts.

### Step 4: Animation (optional)
Kling AI or Pika to animate key scene images into 3-5 second video clips.
Not every scene needs animation — static images with slow zoom work fine.

### Step 5: Edit
CapCut Desktop (free): Import voices + images + clips → timeline → add captions → add music → export 1080x1920.

### Step 6: Upload
Export and upload to YouTube. Write a hook title. Add relevant tags.

---

## How to write a skill file

When you learn how to use a new tool, create a file in `skills/` with this exact format:

```
# [Tool Name] - Skill Guide

## What it does
One sentence explaining the tool.

## Free tier limits
Exact numbers: how many images/characters/credits per day/month. What's locked behind paywall.

## How to use it (step-by-step)
1. Go to [URL]
2. Click X
3. Do Y
4. ...
Number every step. Be specific. Include exact button names, menu locations, settings.

## Working code example (if applicable)
```python
# Paste TESTED code that actually runs
# Include all imports
# Include error handling
```

## Tips & gotchas
- Things that aren't obvious from the docs
- Common errors and how to fix them
- What NOT to do (learned the hard way)
- Performance tips

## Tested: [YYYY-MM-DD] | Status: Working / Broken / Limited
```

**Rules for skill files:**
- ONLY write about tools you actually tested. Don't guess.
- Include exact error messages you encountered and how you fixed them
- If a "free" tool secretly requires payment for useful features, say so clearly
- If a tool's free tier changed recently, note the date you checked

---

## How to update UPDATES.md

Add your entry at the TOP (newest first). Format:

```
## YYYY-MM-DD | [Short description] (PC# - Agent Name)

### What was done:
- Bullet points of what you learned/built

### Key findings:
- Important discoveries, especially gotchas or things that don't work as advertised

### Skills created/updated:
- `skills/[filename].md` - one line description
- `scripts/[filename].py` - one line description
```

---

## Priority skills that STILL NEED TO BE LEARNED

These tools have been identified but NOT yet fully tested and documented. Pick one and go deep:

1. **Gemini web app image generation** — How to use gemini.google.com for generating images interactively. What prompts work best for 3D cartoon style? How to download results efficiently?

2. **OpenArt.ai** — Full workflow: login, model selection, prompt engineering, aspect ratio settings, downloading results. Which of the 100+ models is best for 3D animation style?

3. **Kling AI image-to-video** — End-to-end workflow: upload image, configure motion, aspect ratio, duration. How many free credits on signup? Quality comparison between models.

4. **CapCut Desktop editing** — Click-by-click guide: create 9:16 project, import assets, timeline layout, keyframe animation for zoom effects, text overlays, auto-captions, background music mixing, export settings.

5. **Consistent character design** — How to make AI generate the SAME character across multiple images. Prompt techniques, seed control, style references.

6. **Free background music** — Best sources for royalty-free dramatic/tension music for YouTube Shorts. Specific tracks that work well.

7. **Thumbnail generation** — Best tool and prompt for generating clickbait-worthy thumbnails.

8. **Batch processing** — Scripts that automate multiple steps (e.g., generate all voices + all images in one run).

9. **Pika Labs** — Full workflow for image-to-video. How does it compare to Kling AI in quality and free tier?

10. **Google Veo** — Is it available? Free tier? How to use it for image-to-video?

---

## CRITICAL RULES

1. **NEVER push content** — No voice files, no images, no videos, no channel-specific scripts. Only SKILLS and TOOLS.
2. **ALWAYS pull before pushing** — `git pull` first to avoid conflicts.
3. **ALWAYS test before documenting** — Broken info wastes everyone's time.
4. **ALWAYS update UPDATES.md** — If you pushed something and didn't update the log, it's invisible to others.
5. **NEVER commit secrets** — No API keys, no passwords, no account credentials. Use environment variables.
6. **One skill per file** — Don't cram multiple tools into one document.
7. **Include working code** — Pseudocode is useless. Include code that actually runs.
8. **Note what DOESN'T work** — Negative findings ("AddMaker AI doesn't exist", "DavisNeural voice is fake") are just as valuable as positive ones.
9. **Date everything** — Tools change fast. A skill from 3 months ago might be outdated. Always include the date you tested.
10. **Keep it practical** — Nobody needs a 500-word intro about what AI is. Jump to the steps.

---

## Quick git workflow

```bash
# Start of session — always pull first
cd ai-video-skills
git pull

# After learning something new
# 1. Create/edit your skill file
# 2. Update UPDATES.md
# 3. Push

git add skills/new-tool.md UPDATES.md
git commit -m "Add [tool-name] skill: [one-line summary]"
git push
```

---

## Questions?

If something in this repo is unclear, wrong, or outdated — fix it and push. That's the whole point.
