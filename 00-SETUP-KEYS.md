# 00 — Setup: Bring Your Own API Keys

This package ships with **no API keys**. The scripts read keys from a local `.env` file or environment variables that you create. Nothing here will work until you add your own. That's by design — keys are tied to your billing, so you use yours, not someone else's.

## Quick start

1. Copy the template:
   ```bash
   cp .env.example .env
   ```
2. Open `.env` and paste in your own keys (see the table below for where to get each).
3. `.env` is git-ignored, so you won't accidentally commit it. **Never** share or upload your `.env`.

## What you need, and where to get it

| Service | Used for | Env var(s) | Where to get a key | Rough cost |
|---|---|---|---|---|
| **Google Gemini** | Hero frame stills (`generate_frames.py`) | `GEMINI_API_KEY` | [aistudio.google.com/apikey](https://aistudio.google.com/apikey) — free tier available | Free tier, then pay-as-you-go per image |
| **ByteDance Seedance** (via BytePlus / Volcengine Ark) | Image-to-video clips (`generate_seedance.py`) | `ARK_API_KEY`, `ARK_BASE`, `ARK_MODEL` | [console.byteplus.com](https://console.byteplus.com) → ModelArk. You must **activate the Seedance model** in the console first, or you'll get a `ModelNotOpen` error. | ~109k tokens per 5s clip; check the console meter |
| **ElevenLabs** (optional) | Voiceover synthesis | `ELEVENLABS_API_KEY`, `ELEVENLABS_VOICE_ID` | [elevenlabs.io](https://elevenlabs.io) → Profile → API key. Voice ID is on each voice's page. | Free tier, then per-character |
| **ChatGPT** | Storyboard sheets | (none — done in the browser) | [chatgpt.com](https://chatgpt.com), any plan with image generation | Plan-based |
| **Higgsfield** | Manual animation (Route A) | (none — done in the browser) | [higgsfield.ai](https://higgsfield.ai) | Plan / metered |

You only need the keys for the route you're actually using:
- **Stills only:** Gemini.
- **Automated video (Route B):** Gemini + Seedance/Ark.
- **Manual video (Route A):** Gemini for stills, then Higgsfield in the browser — no Seedance key needed.
- **Voiceover:** ElevenLabs (or use any TTS you like; the cut is driven by the audio file, not the service).

## The `.env` format

See `.env.example`. It looks like this (placeholders, not real keys):

```
GEMINI_API_KEY=your-gemini-key-here
ARK_API_KEY=your-byteplus-ark-key-here
ARK_BASE=https://ark.ap-southeast.bytepluses.com/api/v3
ARK_MODEL=your-seedance-model-id-here
ELEVENLABS_API_KEY=your-elevenlabs-key-here
ELEVENLABS_VOICE_ID=your-voice-id-here
```

`ARK_BASE` and `ARK_MODEL` come from your own BytePlus console once you activate the model — the exact host and model ID are shown there.

## Security notes

- **Never commit `.env`.** It's in `.gitignore` already. Double-check before pushing anywhere.
- **Never paste a key into a doc, screenshot, or chat.** Keys grant spend on your account.
- If you think a key leaked, rotate it immediately in that service's console.
- The scripts read keys at runtime from your environment. No key is ever written into an output file or the generated images.
