# Voice Configuration

## Production Voice: ElevenLabs — Brian
**Brian — Deep, Resonant and Comforting** is the primary voice for ALL characters.
- Model: Eleven Multilingual v2
- Used for final production videos
- Session saved in `openart-session` browser profile

The narrator tone stays consistent — character personality comes through the SCRIPT WRITING,
not different voices. Brian's deep resonant tone works for all 4 characters because the
dilemma format relies on text overlays + character name labels to distinguish who's speaking.

## Testing Voice: Edge TTS (Free, Unlimited)

For rapid testing and iteration, use Edge TTS with different voices per character:

| Character | Voice ID | Style |
|-----------|----------|-------|
| Narrator | en-US-GuyNeural | Calm, neutral |
| ChatGPT | en-US-ChristopherNeural | Reliable, authoritative |
| Gemini | en-US-AndrewNeural | Warm, confident |
| Claude | en-GB-RyanNeural | Soft, gentle British |
| Grok | en-US-BrianNeural | Approachable, casual |

## Script Lines Template

For each video, the AI voiceover reads ONLY the first sentence of each character's full response (to keep video under 90 seconds).

```
Narrator: "[Hook - the dilemma setup]"
Narrator: "So I asked four AIs the same question."
ChatGPT: "[First sentence only]"
Gemini: "[First sentence only]"  
Claude: "[First sentence only]"
Grok: "[Full response - this character gets more time]"
```

## Display Text
The FULL response text appears on screen for viewers to read, even though the voice only reads the first sentence. This keeps pacing fast while giving full context.

Exception: Grok's FULL response is read aloud (he gets 15-25 seconds).
