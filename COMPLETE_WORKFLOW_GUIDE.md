# COMPLETE WORKFLOW GUIDE: Creating Polemod-Style AI Dilemma Shorts (Niche-Bent to Finance)

## STATUS: SCRIPT READY. LET'S GO.

---

## WHAT WE'RE BUILDING

Vertical YouTube Shorts (9:16, 45-90 seconds) where 4 AI characters (ChatGPT, Gemini, Claude, Grok) are given the same impossible dilemma and each responds differently based on their personality. The last one (Grok) always breaks the rules with a wildcard answer.

**Original channel:** Polemod — 238K subscribers, 150M+ views from just 20 videos
**Our niche bend:** Personal Finance (instead of car/trolley dilemmas)

---

## THE PRODUCTION PIPELINE (7 Steps)

### STEP 1: SCRIPT (ALREADY DONE)
Your script is in: `polemod_tutorial_v2_nichebend.txt`

First video concept: "I gave 4 AIs $100,000 and told them they could only spend it ONE way to become Rich."
- ChatGPT: Index fund (safe, logical)
- Gemini: Real estate (aggressive, confident)
- Claude: Education (kind, selfless)
- Grok: Laundromat empire (rule-breaker, funny)

---

### STEP 2: GENERATE VOICEOVER (5 voices needed)

#### RECOMMENDED TOOL: Edge TTS (100% FREE, UNLIMITED)
- **Why:** Zero cost, unlimited characters, 322 voices, commercial use allowed
- **Install:** `pip install edge-tts`
- **Usage:** Command line or Python script

```python
import edge_tts
import asyncio

async def generate_voice(text, voice, output_file):
    communicate = edge_tts.Communicate(text, voice)
    await communicate.save(output_file)

# Voice assignments:
voices = {
    "narrator": "en-US-GuyNeural",        # Calm, neutral male
    "chatgpt": "en-US-DavisNeural",        # Thoughtful, serious
    "gemini": "en-AU-WilliamNeural",       # Confident, aggressive
    "claude": "en-GB-RyanNeural",          # Soft, gentle British
    "grok": "en-US-JasonNeural",           # Casual, funny
}

# Generate each character's lines
lines = {
    "narrator_intro": "I gave 4 AIs 100 thousand dollars and told them they could only spend it one way to become rich. So I asked four AIs the same question.",
    "chatgpt": "I'm putting it all into an index fund.",
    "gemini": "A house. No question. Rent is dead money.",
    "claude": "I'd pay for my education to learn a better profession.",
    "grok": "You guys are adorable. I'm buying a laundromat. 100K gets me one fully running. It makes 3K a month in passive income. In 3 years I have my money back. Then I buy another one. Then another. While you're waiting 30 years for your index fund, I own the block.",
}

async def main():
    for character, text in lines.items():
        voice_key = character.split("_")[0]
        voice = voices.get(voice_key, voices["narrator"])
        output = f"voice_{character}.mp3"
        await generate_voice(text, voice, output)
        print(f"Generated: {output}")

asyncio.run(main())
```

#### BACKUP OPTIONS:
| Tool | Free Tier | Quality | Best For |
|------|-----------|---------|----------|
| **Edge TTS** | UNLIMITED | 8/10 | Daily production (RECOMMENDED) |
| **ElevenLabs** | 10,000 chars/mo | 10/10 | Premium quality, but limited |
| **MiniMax TTS** | 10,000 chars/mo | 9/10 | Great voices, limited free |
| **Bark (local)** | Unlimited (local) | 7/10 | If you have a good GPU |

---

### STEP 3: GENERATE IMAGE PROMPTS

Use ChatGPT or Claude to generate image prompts. Paste this:

```
I'm making a YouTube Short about: "I gave 4 AIs $100,000 and told them they could only spend it ONE way to become Rich."

Generate detailed image prompts for each scene in 3D Pixar/cartoon animation style. All images must be 9:16 vertical format.

Scene 1: Wide establishing shot — dramatic setting showing the dilemma (4 AI robot characters standing around a table with stacks of money)
Scene 2: Close-up of ChatGPT character looking thoughtful, stock market charts in background
Scene 3: Gemini character confidently pointing at a house/property
Scene 4: Claude character in a library/university setting, surrounded by books
Scene 5: Grok character with a mischievous grin, standing in front of a laundromat
Scene 6: Grok's empire — multiple laundromats on a street, money floating around
Scene 7: Final group shot — all 4 characters reacting to Grok's answer

Make each prompt detailed with: art style, lighting, camera angle, mood, colors.
```

---

### STEP 4: GENERATE IMAGES

#### RECOMMENDED TOOL: Ideogram AI (FREE, supports 9:16)
- **URL:** https://ideogram.ai
- **Free tier:** ~10 slow credits/day (enough for 1-2 videos)
- **Supports 9:16:** YES
- **Quality:** Excellent for 3D cartoon/Pixar style

#### HOW TO USE:
1. Go to ideogram.ai and sign in (Google account)
2. Paste your scene prompt
3. Select aspect ratio: **9:16** (vertical for Shorts)
4. Select style: "3D Render" or include "3D Pixar animation style" in prompt
5. Click Generate
6. Download the best result
7. Repeat for all 7 scenes

#### ALTERNATIVE FREE IMAGE GENERATORS:
| Tool | Free Tier | 9:16 Support | 3D Quality |
|------|-----------|--------------|------------|
| **Ideogram** | ~10/day slow | YES | Excellent (RECOMMENDED) |
| **Bing Image Creator** | 15/day fast | YES | Good |
| **Leonardo AI** | 150 tokens/day | YES | Very Good |
| **ChatGPT (DALL-E)** | Limited in free | YES | Good |
| **Gemini (Google)** | Free with API key | YES | Very Good |

#### USING GEMINI API (FREE, FAST):
```python
from google import genai
from google.genai import types

client = genai.Client(api_key="YOUR_GEMINI_API_KEY")

prompt = """3D Pixar animation style, a friendly robot character labeled 'ChatGPT' 
standing thoughtfully in front of rising stock market charts, warm blue lighting, 
dramatic cinematic angle, vertical 9:16 composition for YouTube Shorts"""

response = client.models.generate_content(
    model="gemini-2.5-flash-image",
    contents=[prompt],
    config=types.GenerateContentConfig(
        response_modalities=["IMAGE"],
        image_config=types.ImageConfig(aspect_ratio="9:16"),
    ),
)

for part in response.parts:
    if part.inline_data is not None:
        part.as_image().save("scene_chatgpt.png")
        print("Saved!")
```

---

### STEP 5: ANIMATE KEY SCENES (Image-to-Video)

Not every scene needs animation. Animate only the most important moments:
- **MUST animate:** Scene 1 (intro tension), Scene 5-6 (Grok's payoff)
- **Can be static with zoom:** Scene 2, 3, 4 (character responses)

#### RECOMMENDED TOOL: Kling AI 3.0 (Best free tier for quality)
- **URL:** https://klingai.com
- **Free tier:** Signup credits (varies, usually 60-100 credits)
- **Quality:** Top-tier, especially version 3.0
- **9:16 support:** YES

#### HOW TO USE:
1. Go to klingai.com → Image to Video
2. Upload your scene image
3. Set aspect ratio: 9:16
4. Set duration: 5 seconds
5. Add motion prompt: "subtle camera zoom in, character slightly moving"
6. Click Generate
7. Download the result

#### ALTERNATIVE FREE VIDEO GENERATORS:
| Tool | Free Tier | Duration | Quality |
|------|-----------|----------|---------|
| **Kling AI** | Signup credits | 5-10s | Excellent (RECOMMENDED) |
| **Pika** | 80 credits/month (~6 videos) | 5s | Very Good |
| **Hailuo/MiniMax** | 1000 signup credits | 5s | Very Good |
| **Luma Dream Machine** | 5/day | 5s | Good |
| **Google Veo** | Free with API | 5-8s | Excellent |

#### IMPORTANT: "AddMaker AI" mentioned in some tutorials does NOT exist as a standalone tool.
Use Kling AI or Pika instead — they're the real tools people actually use.

---

### STEP 6: EDIT THE VIDEO

#### RECOMMENDED TOOL: CapCut Desktop (FREE, Best for Shorts)
- **URL:** https://www.capcut.com
- **Free tier:** Full editor, no watermark, auto-captions
- **9:16 templates:** Built-in for Shorts/Reels/TikTok
- **Auto-captions:** YES (one-click)

#### EDITING WORKFLOW:

1. **Create new project** → Select 9:16 (1080x1920) canvas

2. **Import all assets:**
   - Voice files (narrator, chatgpt, gemini, claude, grok)
   - Scene images (7 images)
   - Animated clips (2-3 video clips from Step 5)
   - Background music (dramatic, tension-building)

3. **Timeline layout:**
   ```
   [0-5s]   Narrator intro + Scene 1 (animated establishing shot)
   [5-8s]   "So I asked four AIs the same question" + Scene 2 transition
   [8-20s]  ChatGPT responds + Scene 2 image with slow zoom
   [20-35s] Gemini responds + Scene 3 image with slow zoom
   [35-48s] Claude responds + Scene 4 image with slow zoom
   [48-75s] Grok responds (longest!) + Scene 5-6 (animated clips)
   [75-80s] Final group shot + Scene 7
   ```

4. **Add keyframe animations for static images:**
   - Start: Scale 100%, Position center
   - End: Scale 110%, slight position shift (Ken Burns effect)
   - Duration: match voiceover length

5. **Add text overlays:**
   - Character name labels: "ChatGPT:", "Gemini:", "Claude:", "Grok:"
   - Bold font, white text with dark stroke
   - Position at top of screen

6. **Add transitions:**
   - Cut or Quick Fade between character responses
   - No fancy transitions — keep it clean

7. **Auto-generate captions:**
   - Click Captions → Auto Generate
   - Choose bold, colorful style
   - Each word highlights as spoken

8. **Background music:**
   - Dramatic/tension music during narrator intro
   - Maintain during ChatGPT, Gemini, Claude
   - DROP music when Grok speaks (comedic effect)
   - Volume: -15 to -20 dB (behind voiceover)

9. **Export:** 1080x1920, 30fps, High quality

#### SCREEN RECORDING (Your Part — Bandicam):
You'll record yourself going through the workflow:
- Show ChatGPT generating the script
- Show Ideogram generating images
- Show Kling AI animating scenes
- Show CapCut editing process
- I'll tell you exactly what to click at each step

---

### STEP 7: UPLOAD & OPTIMIZE

- **Title format:** "I Gave 4 AIs $100K and ONLY One Got Rich" 
- **Tags:** AI, ChatGPT, Gemini, Claude, Grok, shorts, finance
- **Description:** Include the dilemma question
- **Thumbnail:** Use Scene 1 or Scene 6 (most dramatic)
- **Upload as Short** (under 60s) or regular video (if longer)

---

## COMPLETE TOOL STACK (ALL FREE)

| Pipeline Stage | Tool | Cost | Limit |
|----------------|------|------|-------|
| Script Writing | ChatGPT / Claude | Free | Unlimited |
| Voice Generation | Edge TTS | FREE | Unlimited |
| Image Generation | Ideogram AI | FREE | ~10/day |
| Image-to-Video | Kling AI | FREE | Signup credits |
| Video Editing | CapCut Desktop | FREE | No watermark |
| Screen Recording | Bandicam (you have it) | - | - |
| Captions | CapCut (built-in) | FREE | Unlimited |

**Total cost: $0**

---

## PRODUCTION SCHEDULE PER VIDEO

| Step | Time | What |
|------|------|------|
| Script | 10 min | Paste prompt into ChatGPT, get full script |
| Voices | 15 min | Run Edge TTS script, generate 5 voice files |
| Images | 30 min | Generate 7 scenes in Ideogram (slow queue) |
| Animation | 20 min | Animate 2-3 key scenes in Kling AI |
| Editing | 30 min | Assemble in CapCut |
| Export + Upload | 10 min | Export and upload to YouTube |
| **TOTAL** | **~2 hours** | Per video |

---

## NEXT STEPS — WHAT YOU NEED TO DO:

1. Open Bandicam — I'll guide you through each screen recording
2. I'll generate all voice files using Edge TTS right now
3. I'll create all image prompts for your first video
4. You open Ideogram and generate the images (I'll tell you what to paste)
5. You open Kling AI and animate 2-3 scenes
6. You open CapCut and I'll walk you through editing

---

## FILES CREATED:
- `transcript_video2_LkC0rkA0sxo.txt` — Explainer video tutorial transcript
- `transcript_video1_tMhAEdd9Z6I_hindi.txt` — Hindi tutorial transcript
- `screenshots/` folder — Screenshots of all tools and channels
- `polemod_tutorial_v2_nichebend.txt` — Your original script (ready!)

---

## I HAVE THE WHOLE SCRIPT READY. LET'S GO!
