# The Raccoon Video — Study & Starter Kit

A drop-in package that shows exactly how the raccoon video was made, from one locked script to a finished 9:16 short, and gives you the prompts, the design boards, the scripts, and the web review page so you can start your own in an afternoon.

The film is **"My Feet Keep Filing Complaints"** — a 60-second stop-motion clay short. A tired 52-year-old narrates his feet at 3am. Under his skin is a literal city, and the power grid is run by an overwhelmed raccoon in a hard hat. That raccoon is the hero shot the whole piece is built around.

Watch it first: `final/raccoon-video-final.mp4`

> **Bring your own API keys.** This package ships with **no keys**. The scripts read from a local `.env` you create. Start with **`00-SETUP-KEYS.md`** — it lists every service, where to get a key, and the cost. Copy `.env.example` to `.env` and fill in your own. Nothing here will spend on anyone else's account.

---

## What's in the box

| Folder | What it is |
|---|---|
| `final/` | The finished video. |
| `assets/design-boards/` | The 7 locked reference images. These are the secret to continuity — every frame is conditioned on them so the man, the room, and the raccoon never drift. |
| `assets/hero-frames/` | Sample rendered frames, including the raccoon reveal (`SB021.png`). |
| `prompts/MASTER-PROMPTS.md` | The locked prompt "bible" — style block, characters, environments, negatives. The single source of truth. |
| `prompts/per-frame-prompts/` | All 36 ready-to-paste frame prompts (`SB001`–`SB036`). |
| `scripts/` | The two generators (image + video) plus the prompt builder. |
| `web-ui/` | The review web page used to approve frames and cuts from a phone. |
| `presentation/` | A step-by-step making-of **deck** — open `raccoon-making-of.html` to present (the film plays inline), or hand someone the `.pdf`. |

## The docs, in the order you'd actually use them

0. **`00-SETUP-KEYS.md`** — bring your own API keys. Read this first; nothing runs without it.
1. **`STUDY.md`** — the case study. What the video is, the v1→v26 journey, and the lessons that cost the most cycles. Read this to understand *why* the process is shaped the way it is.
2. **`01-STORYBOARD.md`** — how to generate a 36-panel storyboard from one script (the ChatGPT batch-sheet method).
3. **`02-IMAGES.md`** — how to turn the storyboard into locked hero frames (Gemini, conditioned on the design boards).
4. **`03-VIDEO.md`** — the three ways to animate those frames into video:
   - **Route A — Higgsfield** (copy-and-paste, no code)
   - **Route B — ByteDance / Seedance direct API** (Claude drives it)
   - **Route C — a Claude connector** (what's actually possible today)
5. **`04-CONNECTORS.md`** — straight answer on which connectors in Claude can generate images, and which can't.
6. **`05-TOOLS-AND-UI.md`** — the full tool list and how the web review page works.

---

## The pipeline in one picture

```
  LOCKED SCRIPT (14 VO lines)
        │
        ▼
  STORYBOARD            ── ChatGPT image gen, 3 batch sheets × 12 panels = 36
  (01-STORYBOARD.md)       continuity baked by generating a whole sheet at once
        │
        ▼
  DESIGN BOARDS         ── 7 locked reference images (assets/design-boards/)
        │                  the man, room, raccoon, nerve city, control room, lava, style
        ▼
  HERO FRAMES           ── Gemini 2.5 Flash Image, each frame conditioned on the boards
  (02-IMAGES.md)           native 9:16, one image per beat (assets/hero-frames/)
        │
        ▼
  ANIMATE THE FRAMES    ── start frame + tiny motion prompt → video clip
  (03-VIDEO.md)            Route A Higgsfield · Route B Seedance API · Route C connector
        │
        ▼
  ASSEMBLE + VO + CAPTIONS → final 9:16 short  (final/)
        │
        ▼
  REVIEW ON A PHONE     ── web-ui/review.html, approve or send notes
  (05-TOOLS-AND-UI.md)
```

## The one rule that makes it all work

**Lock the script and the voiceover before you generate a single image.** Every time that rule got skipped, the visuals had to be redone when a line changed. Audio first, structure second, pretty pictures last.

## The second rule

**Continuity comes from references, not luck.** Loose, independently generated images drift — the face changes, the room moves, the raccoon grows a second torso. The fix is one locked style block plus the design boards riding on every single frame. That is the whole trick.
