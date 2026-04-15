# Full Video Production Workflow (A to Z)

## Time estimate: ~2 hours per video | Cost: $0

---

## Step 1: Generate Script (10 min)
1. Open ChatGPT or Claude
2. Paste the master prompt from `prompts/master-dilemma-prompt.md`
3. Replace [NICHE] with your chosen topic (e.g., "personal finance")
4. Pick your favorite scenario from the 5 generated
5. Ask AI to generate full character responses
6. Save the script

## Step 2: Generate Voices (15 min)
1. Edit `scripts/generate_voices.py` with your script lines
2. Run: `python scripts/generate_voices.py`
3. Check all 6 MP3 files in `voice_output/`
4. Listen to each one — re-generate any that sound off

## Step 3: Generate Scene Images (30 min)
**Option A: Gemini API (if you have API key)**
1. Set `GEMINI_API_KEY` environment variable
2. Edit prompts in `scripts/generate_images.py`
3. Run: `python scripts/generate_images.py`

**Option B: Ideogram AI (browser, free)**
1. Go to ideogram.ai
2. For each scene, paste the prompt from the script
3. Select aspect ratio: 9:16
4. Generate and download (10 slow credits/day)

**Option C: OpenArt.ai (browser, if you have paid account)**
1. Go to openart.ai/image/create
2. Paste scene prompts
3. Select 9:16 aspect ratio
4. Generate and download

**Option D: Gemini Web (browser, paid account)**
1. Go to gemini.google.com
2. Ask: "Generate an image: [paste scene prompt]"
3. Download the result

## Step 4: Animate Key Scenes (20 min)
Only animate 2-3 scenes (establishing shot, Grok's payoff, group reaction).
Keep character response shots as static images with zoom.

1. Go to klingai.com
2. Click "Image to Video"
3. Upload scene image
4. Set 9:16 aspect ratio
5. Set duration: 5 seconds
6. Add motion prompt: "subtle camera movement, character slightly moving"
7. Generate and download

## Step 5: Edit in CapCut (30 min)
1. Open CapCut Desktop
2. Create new project → 9:16 (1080x1920)
3. Import: all voice files, scene images, animated clips, background music

4. Timeline layout:
   - Drag narrator hook audio to timeline
   - Place establishing shot above it (match duration)
   - Add each character's voice + image in order
   - Grok gets animated clip + longest audio

5. Add animations to static images:
   - Select image → Animation → Keyframes
   - Start: Scale 100%
   - End: Scale 110% (slow zoom)

6. Add text overlays:
   - Character names: "ChatGPT:", "Gemini:", "Claude:", "Grok:"
   - Bold white font with dark outline
   - Full response text displayed on screen

7. Add auto-captions:
   - Captions → Auto Generate
   - Bold, colorful style
   - Word-by-word highlight

8. Add background music:
   - Dramatic tension music for intro + first 3 characters
   - DROP music when Grok speaks
   - Volume: -15 to -20 dB

9. Export: 1080x1920, 30fps, High quality

## Step 6: Upload (10 min)
1. Upload to YouTube as Short
2. Title: "[Hook from the dilemma]"
3. Description: Full dilemma question
4. Tags: AI, ChatGPT, Gemini, Claude, Grok, shorts
5. Thumbnail: Scene 1 or Scene 6

---

## Checklist Before Upload
- [ ] Video is 45-90 seconds
- [ ] All 4 characters respond
- [ ] Grok goes last with longest response
- [ ] Music drops during Grok's response
- [ ] Captions are readable
- [ ] Character names visible
- [ ] 9:16 format (not cropped weird)
- [ ] Audio levels balanced
