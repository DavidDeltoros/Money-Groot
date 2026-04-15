# Edge TTS - Skill Guide

## What it does
Free, unlimited text-to-speech using Microsoft Edge's neural voices. No API key, no account, no limits.

## Free tier limits
**UNLIMITED** - No character cap, no monthly limit, no account needed. Commercial use allowed.

## Installation
```bash
pip install edge-tts
```

## Available voices for our characters
| Character | Voice ID | Description |
|-----------|----------|-------------|
| Narrator | en-US-GuyNeural | Calm, neutral male |
| ChatGPT | en-US-ChristopherNeural | Reliable, authoritative (thoughtful) |
| Gemini | en-US-AndrewNeural | Warm, confident (assertive) |
| Claude | en-GB-RyanNeural | Soft, gentle British |
| Grok | en-US-BrianNeural | Approachable, casual (funny) |

## How to use (step-by-step)
1. Install: `pip install edge-tts`
2. List all voices: `edge-tts --list-voices`
3. Generate single voice: `edge-tts --voice "en-US-GuyNeural" --text "Hello world" --write-media output.mp3`
4. Or use Python script (see below)

## Working code example
```python
import edge_tts
import asyncio

async def generate_voice(text, voice, output_file):
    communicate = edge_tts.Communicate(text, voice)
    await communicate.save(output_file)
    print(f"Saved: {output_file}")

async def main():
    voices = {
        "narrator": "en-US-GuyNeural",
        "chatgpt": "en-US-ChristopherNeural",
        "gemini": "en-US-AndrewNeural",
        "claude": "en-GB-RyanNeural",
        "grok": "en-US-BrianNeural",
    }
    
    lines = {
        "narrator": "I gave 4 AIs 100 thousand dollars and told them they could only spend it one way to become rich.",
        "chatgpt": "I'm putting it all into an index fund.",
        "gemini": "A house. No question. Rent is dead money.",
        "claude": "I'd pay for my education to learn a better profession.",
        "grok": "You guys are adorable. I'm buying a laundromat.",
    }
    
    for char, text in lines.items():
        await generate_voice(text, voices[char], f"voice_{char}.mp3")

asyncio.run(main())
```

## Tips & gotchas
- Voice quality is 8/10 - not as good as ElevenLabs but FREE and unlimited
- Some voices sound more natural than others - test several
- Speed/pitch can be adjusted with SSML tags
- Files are saved as MP3 by default
- Works offline after first run (caches voice models)
- To change speed: `edge-tts --rate "+20%" --text "faster speech" --write-media fast.mp3`

## Alternative voices worth testing
- `en-US-AndrewMultilingualNeural` - Very natural male
- `en-US-BrianMultilingualNeural` - Deep male voice
- `en-US-ChristopherNeural` - Authoritative
- `en-GB-ThomasNeural` - British intellectual

## Tested: 2026-04-13 | Status: Working
