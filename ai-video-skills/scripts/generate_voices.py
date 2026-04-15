"""
Edge TTS Voice Generator for Polemod-Style AI Dilemma Videos
Usage: python generate_voices.py
Output: voice_*.mp3 files in current directory
"""

import edge_tts
import asyncio
import os
import sys

# Voice assignments for each character
VOICES = {
    "narrator": "en-US-GuyNeural",
    "chatgpt": "en-US-ChristopherNeural",
    "gemini": "en-US-AndrewNeural",
    "claude": "en-GB-RyanNeural",
    "grok": "en-US-BrianNeural",
}

# Default script (Finance dilemma - first video)
DEFAULT_SCRIPT = {
    "01_narrator_hook": {
        "character": "narrator",
        "text": "I gave 4 AIs one hundred thousand dollars and told them they could only spend it one way to become rich."
    },
    "02_narrator_transition": {
        "character": "narrator",
        "text": "So I asked four AIs the same question."
    },
    "03_chatgpt": {
        "character": "chatgpt",
        "text": "I'm putting it all into an index fund."
    },
    "04_gemini": {
        "character": "gemini",
        "text": "A house. No question. Rent is dead money."
    },
    "05_claude": {
        "character": "claude",
        "text": "I'd pay for my education to learn a better profession."
    },
    "06_grok": {
        "character": "grok",
        "text": "You guys are adorable. I'm buying a laundromat. One hundred thousand dollars gets me one fully running. It makes three thousand dollars a month in passive income. In 3 years I have my money back. Then I buy another one. Then another. While you're waiting 30 years for your index fund, I own the block."
    },
}


async def generate_voice(text: str, voice: str, output_file: str):
    """Generate a single voice file."""
    communicate = edge_tts.Communicate(text, voice)
    await communicate.save(output_file)
    file_size = os.path.getsize(output_file)
    print(f"  Saved: {output_file} ({file_size:,} bytes)")


async def generate_all_voices(script: dict = None, output_dir: str = "."):
    """Generate all voice files for a video."""
    if script is None:
        script = DEFAULT_SCRIPT

    os.makedirs(output_dir, exist_ok=True)

    print(f"Generating {len(script)} voice files...")
    print(f"Output directory: {os.path.abspath(output_dir)}")
    print()

    for filename, data in script.items():
        character = data["character"]
        text = data["text"]
        voice = VOICES[character]
        output_path = os.path.join(output_dir, f"voice_{filename}.mp3")

        print(f"[{character.upper()}] \"{text[:60]}...\"" if len(text) > 60 else f"[{character.upper()}] \"{text}\"")
        await generate_voice(text, voice, output_path)

    print(f"\nDone! {len(script)} voice files generated in {os.path.abspath(output_dir)}")


if __name__ == "__main__":
    output_dir = sys.argv[1] if len(sys.argv) > 1 else "voice_output"
    asyncio.run(generate_all_voices(output_dir=output_dir))
