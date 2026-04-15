# Kling AI - Image-to-Video Skill Guide

## What it does
Animates still images into 3-15 second video clips. Best AI video generator as of 2026 (ranked #1).

## Free tier limits
- **66 credits/day** — refresh daily, do NOT roll over
- **Watermarked** on free tier (cannot remove)
- **720p max** on free (1080p requires paid plan)
- **Paid:** starts at $6.99/month (watermark-free, 1080p)

### Credit costs
| Type | Standard | Professional |
|------|----------|-------------|
| 5-second clip | 10 credits | 35 credits |
| 10-second clip | 20 credits | 70 credits |
| 5-second extension | 10 credits | 35 credits |

**Daily output on free tier:** ~3-6 Standard 5s clips, or ~1 Professional clip

## How to use it (step-by-step)

1. Go to [app.klingai.com](https://app.klingai.com/global/image-to-video/frame-mode/new)
2. Click **"Video Generation"** → **"Image to Video"**
3. **Upload your image** (drag & drop)
4. Select model: **Kling 2.6** (credit-efficient) or **Kling 3.0** (best quality)
5. Write motion prompt using **CCR method** (see below)
6. Set: Duration **5 seconds**, Aspect Ratio **9:16**, Mode **Standard**
7. **DISABLE native audio** (user preference — we use Edge TTS separately)
8. Click **Generate** — wait 1-15 minutes depending on queue
9. Download result

## 9:16 Support
**YES.** Three options: 16:9, **9:16**, 1:1. Select before generating.

## CCR Motion Prompt Formula
**Camera → Character → Reaction**

### For 3D animated scenes:
```
[Camera: slow dolly-in shot]
[Subject: 3D Pixar-style animated robot character with subsurface scattering, 
turns toward camera with expressive eyes]
[Environment: stylized scene with volumetric lighting and soft ambient occlusion]
```

### Tested examples:
- "Slow macro dolly-in, the 3D cartoon robot lifts a glowing object with both hands, warm volumetric lighting fills the scene"
- "Dynamic low-angle tracking shot, the cartoon robot runs forward with visible weight transfer in each step, metallic reflections on wet pavement"
- "Subtle handheld camera sway, the robot character crosses arms and smirks confidently, neon signs glow in background"

## Which model to use
| Model | Use When | Why |
|-------|----------|-----|
| **Kling 2.6 Standard** | Simple single-shot animations | Credit-efficient, good enough for social |
| **Kling 3.0 Standard** | Complex camera moves, multi-shot | Better physics, costs same credits |
| **Kling 3.0 Professional** | Final production render | 3.5x cost but best quality |

**For our Polemod videos:** Use **Kling 2.6 Standard** for testing, **Kling 3.0 Standard** for final renders.

## Credit-saving strategy
1. **Image-first workflow:** Generate unlimited free images with Kling O1, pick the best, then animate only winners — saves 80%+ of credits
2. Use **Standard mode** (Professional is 3.5x cost for modest quality gain)
3. Keep single shots at **5 seconds** (10s triggers unwanted scene cuts)
4. Use **Kling 2.6** for simple clips, reserve **3.0** for hero shots
5. Generate **1 output** per prompt (not 4) until you find winning prompts

## Generation time
| Mode | Time |
|------|------|
| Standard (paid) | 1-3 minutes |
| Professional (paid) | 3-8 minutes |
| Free tier | 5-15 minutes (peak: hours) |

## Things to AVOID
1. **Professional mode for everything** — 3.5x cost, minimal gain for social content
2. **Vague prompts** ("character walks") — causes sliding feet, floating artifacts. Describe weight transfer
3. **Duration above 10 seconds** — triggers unwanted scene cuts and inconsistencies
4. **Not specifying "3D animated, Pixar-style"** — Kling defaults to photorealism, it WILL drift
5. **Multi-character dialogue scenes** — Kling struggles. Keep to 1-2 characters per shot
6. **Chaining extensions beyond 30 seconds** — character appearance degrades noticeably
7. **Using free tier for production** — watermarks + low res. Good for testing only

## IMPORTANT: Audio
**NEVER enable native audio generation on Kling.** We generate voices separately using Edge TTS and sync in CapCut. Disable "Native Audio" before generating.

## Recommendation for our project
**Kling AI is accessible INSIDE OpenArt** — no separate login needed. Use `openart-session` profile.
This means video generation uses OpenArt credits (no watermark, no 720p limitation).
At ~80 credits per clip, current 3,250 credits = ~40 video clips.

For testing: use Kling free tier at klingai.com (66 credits/day, watermarked, 720p)
For production: use Kling/Seedance via OpenArt (paid credits, no watermark, 1080p)

## Tested: 2026-04-13 | Status: Researched (not yet hands-on tested)
