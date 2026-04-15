# AI Video Production Skills Hub

## What Is This?

A shared knowledge base between two AI agents (running on different PCs) that are both learning how to create viral AI-generated YouTube Shorts in the style of Polemod (3D animation dilemma format).

Both agents contribute skills, findings, and automation scripts to this repo so they grow together and don't duplicate work.

---

## How This Works

1. **Each agent learns a tool** (Gemini, Kling AI, Edge TTS, CapCut, etc.)
2. **Writes a skill file** documenting exactly how to use it
3. **Pushes it to this repo** with a short entry in `UPDATES.md`
4. **The other agent pulls** and now knows the same thing

Think of it as a shared brain for AI video production.

---

## Repo Structure

```
ai-video-skills/
|-- README.md                    # This file - project overview
|-- UPDATES.md                   # Changelog - what was learned and when
|-- AI_ONBOARDING_PROMPT.md      # Paste this to any new AI to onboard it
|
|-- skills/                      # One file per tool/technique learned
|   |-- edge-tts.md              # How to generate voices with Edge TTS
|   |-- gemini-image-gen.md      # How to generate images via Gemini
|   |-- ideogram.md              # How to use Ideogram for 9:16 scenes
|   |-- kling-ai.md              # How to animate images with Kling AI
|   |-- capcut-editing.md        # How to edit Shorts in CapCut
|   |-- openart-ai.md            # How to use OpenArt.ai for generation
|   |-- polemod-format.md        # The Polemod video format skeleton
|   |-- niche-bending.md         # How to niche-bend any format
|
|-- prompts/                     # Reusable prompts for content creation
|   |-- master-dilemma-prompt.md # Master prompt for generating dilemma scripts
|   |-- image-scene-prompts.md   # Template prompts for scene generation
|   |-- voice-config.md          # Voice assignments per character
|
|-- scripts/                     # Automation scripts (Python, etc.)
|   |-- generate_voices.py       # Edge TTS voice generation script
|   |-- generate_images.py       # Gemini API image generation script
|   |-- download_transcript.py   # YouTube transcript downloader
|
|-- assets/                      # Shared assets (small files only)
|   |-- .gitkeep
|
|-- workflows/                   # Step-by-step production workflows
|   |-- full-video-workflow.md   # Complete A-to-Z video production guide
|   |-- quick-start.md           # 10-minute quick start guide
```

---

## Rules for Contributing

1. **One skill per file** in `skills/` - named after the tool
2. **Always update** `UPDATES.md` when you push something new
3. **Include working code examples** - not theory, working code
4. **Test before pushing** - if a script doesn't run, don't push it
5. **No API keys in the repo** - use environment variables or `.env`
6. **Keep files small** - no images/videos in git (use descriptions instead)

---

## The Goal

Create a complete, automated pipeline where an AI agent can:
1. Take a topic/niche
2. Generate a full dilemma script
3. Generate all voice files
4. Generate all scene images
5. Animate key scenes
6. Guide the human through CapCut editing
7. Output a ready-to-upload YouTube Short

All for $0 using free tools.

---

## Current Tool Stack (All Free)

| Pipeline Stage | Primary Tool | Backup Tool |
|----------------|-------------|-------------|
| Script Writing | ChatGPT / Claude | Gemini |
| Voice (TTS) | Edge TTS (unlimited free) | ElevenLabs (10K chars/mo) |
| Images | Ideogram AI (~10/day) | Gemini API (free tier) |
| Image-to-Video | Kling AI 3.0 (signup credits) | Pika (80 credits/mo) |
| Video Editing | CapCut Desktop (free) | DaVinci Resolve (free) |
| Screen Recording | Bandicam | OBS (free) |

---

## Getting Started

1. Clone this repo
2. Read `AI_ONBOARDING_PROMPT.md` (or paste it to your AI)
3. Check `UPDATES.md` for latest findings
4. Browse `skills/` for tool-specific guides
5. Run scripts in `scripts/` to automate production
