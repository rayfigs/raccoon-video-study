# 05 — Tools and the Web Review UI

The full list of what touched this film, and how the review web page works.

## The toolchain

| Job | Tool | Notes |
|---|---|---|
| Script + voiceover lock | (writing) + ElevenLabs | VO drives the cut. ElevenLabs "Brian" voice, 0.9x pace. Lock the lines before any visuals. |
| Storyboard | ChatGPT image gen | 3 batch sheets × 12 panels. Copy-paste, one sheet at a time. |
| Hero frames | Gemini 2.5 Flash Image | Conditioned on the design boards. `scripts/generate_frames.py`. |
| Video clips | Seedance / ByteDance (Ark API) | Start frame + one-verb motion prompt. `scripts/generate_seedance.py`. |
| Video (manual) | Higgsfield | Copy-paste, start still + end-frame line. |
| Assembly, captions, motion on stills | ffmpeg | Concat clips, sync VO, burn captions, Ken Burns on stills for the animatic. |
| Branded graphics (optional) | Canva connector | Title cards, end cards, thumbnails. |
| Review | Web page (below) | Approve frames and cuts from a phone. |

## The web review page

`web-ui/review.html` plus the three act contact sheets (`act1_p01-12.jpg`, `act2_p13-24.jpg`, `act3_p25-36.jpg`).

This is the UI that made feedback fast. Instead of screen-sharing or texting files back and forth, the current cut and the frames go on one web page, you open it on your phone, and you approve or send notes in one tap.

**How it was used in the project:** the page was hosted on Vercel at a versioned URL (a new URL per cut so the phone never showed a stale version). The frames were grouped by act so you could scan all 12 panels of an act at a glance and catch continuity breaks across the whole sheet, not one frame at a time.

**The rules that kept it working (learned the hard way):**
- **Keep it lean.** One video + a few frames. An overloaded page (too much old media) got so heavy it failed to load and showed blank.
- **Version the URL** and archive old assets so it never bloats.
- **No-store / no-cache headers**, or the phone keeps showing the old cut. Stale cache was a recurring time-sink.

To host your own: drop `review.html` and the contact sheets on any static host (Vercel, Netlify, even a local server), set no-cache headers, and use a fresh path per version.

## Spend and timing (so you can budget)

- A 5s 9:16 720p Seedance clip: ~135 seconds, ~109k tokens.
- AI video is dice: budget for several re-rolls per usable shot, up to ~10 on a hard one.
- Check your token meter before any batch over ~5 clips. The free quota drains before the paid pack.
- Always export with `+faststart` and a new filename. Never overwrite a file the player may have open.
