# OpenArt.ai - Advanced Tips (From YouTube Tutorials)

Source: 3 tutorials (160K+ combined views), transcripts analyzed

## Model Cheat Sheet (Use The Right One)
| Model | Best For | Notes |
|-------|----------|-------|
| Nano Banana 2 / Pro | Ultra-realistic photos | Camera-like quality |
| Sea Dream 4.5 | Artistic/stylized looks | Good for 3D cartoon |
| Cling 01 | Narrative consistency | Keeps characters consistent across scenes |
| Flux Context Max | Best lighting for character scenes | Outperforms others for costume/outfit detail |
| Hyo | Cheapest video model | Good for abstract/artistic video |
| Cling 2.1 / 3 | Best realistic video motion | Most natural movement |
| VO3 | Only model with audio/dialogue | Costs more credits |
| Wan 12.5 | Budget video with audio | Most cost-effective for dialogue |

## Credit-Saving Strategies (Critical)
1. **Image-to-video, not text-to-video** — generate the still image first, THEN animate. You control the starting frame = no wasted re-rolls
2. **Combine 2 dialogue lines into 1 video** (10 seconds) then split in editing → halves video credit spend
3. **Generate 2 variations max** per image (not 4+) to pick the best
4. **Turn off auto-enhance** when your prompt is already detailed — burns extra credits on unnecessary refinement
5. **Use camera angle control** on existing images instead of regenerating from scratch
6. **Use Wan 12.5 instead of VO3** for dialogue shots when budget is tight

## Character Consistency Workflow (Step-by-Step)
1. Create character from text prompt OR a single reference image (no need for dozens)
2. Save character to your library
3. Also save **Objects** and **Backgrounds** to library for reuse
4. When generating: select saved character + object + background together in one prompt
5. **Fix-then-save trick:** Generate → Chat-to-Edit to fix issues → save the cleaned version as your new character reference

## Hidden Features Most People Miss
- **Camera Angle Control:** rotate camera on ANY existing image (left/right/up/down in degrees, closeup, wide angle, top-down, low angle) without regenerating
- **Chat-to-Edit:** type natural language changes on any image ("remove black bars", "zoom out more", "change gaze direction")
- **Prompt from Image:** upload any image → OpenArt reverse-engineers the prompt
- **Element tool:** composite multiple characters/objects into one scene using separate cutout images
- **Voice Clone:** upload your own voice audio + write new script → generates speech in your voice
- **Built-in video editor:** drag clips, trim, adjust speed, add music — no external software needed
- **Skin Enhancement upscale:** specifically designed for facial detail in portraits

## Image-to-Video Best Practices
1. **Always use start frame + end frame** for maximum control over camera movement
2. Add **voice prompt description** to keep voice consistent across clips
3. For dialogue: describe physical actions too ("holds phone in place while looking around in exasperation")
4. Be **precise with physical directions** — "holds phone away" vs "holds phone in place" = very different results
5. Add "subtle handheld camera motion" for natural-looking footage
6. Set resolution to **1080p**, duration to **5 seconds** for standard clips

## Prompt Formula (Prevents Wasted Generations)
**Subject + Action + Environment + Lighting + Camera Angle**

Example: "young woman with long brown hair wearing flowing white dress walks through misty forest with tall pines. Soft morning sunlight filters through canopy creating dramatic shadows. Camera tracks forward following her from behind."

- Use **Enhanced Prompt button** to expand basic ideas into full cinematic descriptions
- When referencing saved characters: use @charactername or "image one" / "image two" syntax

## Things To AVOID
- **Vague prompts** like "a woman in a forest" — biggest credit waster
- **Wrong aspect ratio** — always set BEFORE generating, not after
- **Text-to-video for consistent content** — use image-to-video instead
- **Auto-enhance ON** when prompt is already detailed — wastes credits
- **ALL CAPS in voice prompts** — causes weird pronunciation ("YOU" becomes "yo-YOU")
- **Expecting audio in storyboard start/end frame models** — use image-to-video directly for audio

## Editing Workflow
1. Use storyboard builder to organize shots visually before generating
2. Use OpenArt's built-in editor for rough cuts (drag, trim, speed, music)
3. Slow down short reaction clips to stretch for pacing
4. Import music from external tools (Suno etc.) via upload
5. Final polish: export to CapCut / DaVinci Resolve

## Tested: 2026-04-13 | Status: Documented from video tutorials
