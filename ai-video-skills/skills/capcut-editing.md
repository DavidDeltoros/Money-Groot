# CapCut Desktop - Editing Skill Guide (Click-by-Click)

## What it does
Free video editor with auto-captions, keyframe animation, 9:16 presets. Best option for YouTube Shorts.

## Free tier
- Full editor, no watermark, 1080p export
- Auto-captions (free, AI-powered)
- 15-minute video limit (irrelevant for 45-90s Shorts)

---

## STEP 1: PROJECT SETUP (9:16)

1. Launch CapCut Desktop → **"New Project"**
2. In preview panel, click **"Ratio"** dropdown
3. Select **9:16**
4. Canvas snaps to 1080x1920

---

## STEP 2: IMPORT MEDIA

1. Click **"Import"** (top-left) or drag files into media panel
2. Import all at once: MP3 voices, PNG images, video clips, music
3. Files appear in Media Library on the left

---

## STEP 3: TIMELINE ASSEMBLY (Voiceover First)

**Voiceover is your timing anchor — lay it down first:**

1. Drag narrator MP3 onto **Audio Track 1**
2. Press **Space** to play, press **M** to drop markers at scene breaks
3. Drag first scene image onto **Video Track 1**, align to voiceover start
4. Stretch image right edge to match first marker
5. Drag next image/clip, snap to end of previous
6. Repeat for all scenes
7. Press **N** to toggle auto-snapping

### Timeline layout for our video:
```
Audio 1: [narrator_hook][transition][chatgpt][gemini][claude][grok________]
Audio 2: [---dramatic music---|volume drop to 0%---|music back up--]
Video 1: [scene1_anim][scene2_img][scene3_img][scene4_img][scene5_anim][scene6_anim][scene7]
Text:    [           ]["ChatGPT:"]["Gemini:" ]["Claude:" ]["Grok:"              ]
```

---

## STEP 4: KEYFRAME ZOOM (Ken Burns Effect)

**This makes still images cinematic:**

1. **Select** the PNG image on timeline
2. Right panel → **"Video"** tab → **"Basic"**
3. Move playhead to **START** of image clip
4. Click **diamond icon** next to Scale → set **100%** (Keyframe 1)
5. Move playhead to **END** of image clip
6. Click diamond again → set **115-130%** (Keyframe 2)
7. Optional: adjust **Position X/Y** at either keyframe for pan effect

**For smooth motion:**
8. Right-click clip → **"Show Keyframe Animation"**
9. Right-click keyframe diamond → **"Graphs"** → select **"Ease In/Out"**

**Shortcuts:** Alt+K = show keyframe panel, Shift+Plus = add keyframe

---

## STEP 5: TEXT OVERLAYS (Character Names)

1. Click **"Text"** in top toolbar → **"Add text"**
2. Type character name (e.g., "ChatGPT:")
3. Right panel settings:
   - **Font:** Montserrat Bold or Bebas Neue
   - **Size:** 40-60pt
   - **Color:** White or yellow
   - **Stroke:** Dark outline, 2-4px
   - **Drop shadow:** ON for contrast
4. **Position:** drag on preview to lower-third area
5. On timeline, drag text edges to match character's speaking time
6. **Ctrl+D** to duplicate, then edit name for next character

---

## STEP 6: AUTO-CAPTIONS

1. Click **"Text"** → **"Auto captions"**
2. Select language → click **"Generate"**
3. Wait for AI processing
4. Captions appear as text blocks on timeline

**Styling for Shorts:**
5. Select all caption blocks
6. Right panel → **"Styles"** tab
7. Browse: "Glow", "Trending", or "Aesthetic"
8. Or click **"Style captions with AI"**

**Best settings:**
- Font: Bold Open Sans or Montserrat Bold
- Color: Bright yellow on black, OR white with thick black outline
- Size: 48-64pt (must be readable on mobile)
- Position: Bottom-center, raised ~15% (avoid platform UI overlap — like/share buttons cover bottom ~80px)
- Word-by-word highlight animation = best performing style

---

## STEP 7: BACKGROUND MUSIC (-15 to -20 dB)

1. Click **"Audio"** → browse **"Music"** or **"Import"** your track
2. Drag music to **Audio Track 2** (below voiceover)
3. Click music clip → right panel → **"Volume"** slider
4. Set to **10-15%** (≈ -15 to -20 dB)
5. Shortcuts: **Ctrl+Period** = volume up, **Ctrl+Comma** = volume down

---

## STEP 8: DROP MUSIC FOR GROK'S RESPONSE

**Uses volume keyframes (audio ducking):**

1. Select music clip on Audio Track 2
2. Right panel → **"Volume"** parameter
3. Move playhead to **just before Grok starts speaking**
4. Click **diamond keyframe icon** → Volume at 15% (Keyframe 1)
5. Move **2-5 frames forward** (Right Arrow)
6. Add keyframe → drag Volume to **0%** (Keyframe 2)
7. Move playhead to **just before Grok stops speaking**
8. Add keyframe at 0% (Keyframe 3)
9. Move **2-5 frames forward**
10. Add keyframe → Volume back to **15%** (Keyframe 4)

**Tip:** Make the dip quick but NOT instant — a tiny ramp sounds natural, a sudden cut sounds like a mistake.

---

## STEP 9: EXPORT

1. Click **"Export"** (top-right)
2. Settings:
   - **Resolution:** 1080 x 1920
   - **Format:** MP4
   - **Frame Rate:** 30 fps
   - **Codec:** H.264
   - **Bitrate:** High quality / 15-20 Mbps
3. Click **"Export"**

---

## KEYBOARD SHORTCUTS (Essential)

| Action | Shortcut |
|--------|----------|
| Split clip | **Ctrl+B** |
| Delete left of playhead | **Q** |
| Delete right of playhead | **W** |
| Duplicate clip | **Ctrl+D** |
| Undo | **Ctrl+Z** |
| Add marker | **M** |
| Play/pause | **Space** |
| Frame step | **Left/Right Arrow** |
| Jump to next cut | **Down/Up Arrow** |
| Zoom timeline | **Ctrl + Plus/Minus** |
| Fit timeline to view | **Shift+Z** |
| Volume up/down | **Ctrl + Period/Comma** |
| Show keyframe panel | **Alt+K** |
| Auto snapping | **N** |
| Group clips | **Ctrl+G** |

---

## HIDDEN FEATURES

1. **Speed Curve** — clip → Speed → Curve → presets: Bullet, Montage, Hero Time
2. **Beat Detection** — auto-detects beats in music, places markers for rhythm-based cuts
3. **Noise Reducer** — Audio settings, reduces background hiss on voiceover
4. **Compound Clips** — select multiple clips → **Alt+G** to group into one
5. **Auto Reframe** — AI auto-reframes 16:9 to 9:16 keeping subject centered

---

## COMMON MISTAKES

1. Wrong aspect ratio — set 9:16 FIRST, before importing anything
2. Overusing fancy transitions — stick to Cut and Quick Fade
3. Captions too low — platform buttons cover bottom 80px
4. No audio ducking — music competing with voiceover
5. Low bitrate export — causes pixelation, use 15+ Mbps
6. Not using markers — press M at scene changes before editing
7. Not saving — enable Auto Backup in settings, save frequently

## Tested: 2026-04-13 | Status: Researched (comprehensive click-by-click)
