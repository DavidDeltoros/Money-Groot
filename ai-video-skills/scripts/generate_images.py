"""
Gemini API Image Generator for Polemod-Style Scenes
Usage: python generate_images.py
Requires: GEMINI_API_KEY environment variable or .env file
"""

import os
import sys

try:
    from google import genai
    from google.genai import types
except ImportError:
    print("Install google-genai: pip install google-genai")
    sys.exit(1)

# Get API key from environment or .env file
API_KEY = os.environ.get("GEMINI_API_KEY", "")

if not API_KEY:
    env_path = os.path.join(os.path.dirname(__file__), "..", ".env")
    if os.path.exists(env_path):
        with open(env_path) as f:
            for line in f:
                if line.startswith("GEMINI_API_KEY="):
                    API_KEY = line.strip().split("=", 1)[1].strip('"').strip("'")

if not API_KEY:
    print("Set GEMINI_API_KEY environment variable or create .env file")
    sys.exit(1)


# Scene prompts for the Finance dilemma video
SCENE_PROMPTS = {
    "scene_01_establishing": (
        "3D Pixar animation style, four cute robot characters standing around a large table "
        "covered in stacks of cash money, dramatic lighting from above, cinematic wide shot, "
        "dark blue and gold color scheme, vertical 9:16 composition for YouTube Shorts, "
        "high quality render, dramatic atmosphere"
    ),
    "scene_02_chatgpt": (
        "3D Pixar animation style, a friendly blue robot character labeled 'ChatGPT' "
        "standing thoughtfully with hand on chin, rising stock market charts and graphs "
        "glowing in the background, warm blue lighting, medium close-up shot, "
        "vertical 9:16 composition, high quality render"
    ),
    "scene_03_gemini": (
        "3D Pixar animation style, a confident red robot character labeled 'Gemini' "
        "pointing assertively at a beautiful house with a 'SOLD' sign, golden sunset lighting, "
        "aggressive pose, medium shot, vertical 9:16 composition, high quality render"
    ),
    "scene_04_claude": (
        "3D Pixar animation style, a gentle purple robot character labeled 'Claude' "
        "sitting peacefully in a library surrounded by glowing books and graduation caps, "
        "warm soft lighting, calm atmosphere, medium shot, vertical 9:16 composition, "
        "high quality render"
    ),
    "scene_05_grok": (
        "3D Pixar animation style, a mischievous green robot character labeled 'Grok' "
        "with a huge grin standing in front of a shiny laundromat storefront, neon signs glowing, "
        "money floating in the air around him, dramatic low angle shot, vertical 9:16 composition, "
        "high quality render, energetic vibe"
    ),
    "scene_06_grok_empire": (
        "3D Pixar animation style, a green robot character standing on a rooftop overlooking "
        "a street full of laundromat businesses all with his logo, money raining from the sky, "
        "triumphant pose, dramatic sunset golden hour lighting, epic wide shot, "
        "vertical 9:16 composition, high quality render"
    ),
    "scene_07_group_reaction": (
        "3D Pixar animation style, four robot characters - blue, red, purple, and green - "
        "standing together, the blue red and purple ones looking shocked with open mouths "
        "while the green one crosses arms smugly, comedic exaggerated expressions, "
        "dramatic spotlight lighting, vertical 9:16 composition, high quality render"
    ),
}


def generate_scene(prompt: str, output_path: str):
    """Generate a single scene image using Gemini."""
    client = genai.Client(api_key=API_KEY)

    response = client.models.generate_content(
        model="gemini-2.5-flash-image",
        contents=[prompt],
        config=types.GenerateContentConfig(
            response_modalities=["IMAGE"],
            image_config=types.ImageConfig(
                aspect_ratio="9:16",
            ),
        ),
    )

    for part in response.parts:
        if part.inline_data is not None:
            image = part.as_image()
            image.save(output_path)
            print(f"  Saved: {output_path}")
            return True
        elif part.text is not None:
            print(f"  Model response: {part.text}")

    return False


def generate_all_scenes(output_dir: str = "scene_output"):
    """Generate all scene images."""
    os.makedirs(output_dir, exist_ok=True)

    print(f"Generating {len(SCENE_PROMPTS)} scene images...")
    print(f"Output directory: {os.path.abspath(output_dir)}")
    print()

    for name, prompt in SCENE_PROMPTS.items():
        output_path = os.path.join(output_dir, f"{name}.png")
        print(f"[{name}]")
        try:
            generate_scene(prompt, output_path)
        except Exception as e:
            print(f"  Error: {e}")

    print(f"\nDone!")


if __name__ == "__main__":
    output_dir = sys.argv[1] if len(sys.argv) > 1 else "scene_output"
    generate_all_scenes(output_dir)
