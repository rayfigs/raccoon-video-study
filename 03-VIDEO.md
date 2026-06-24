# 03 — Animate the Frames into Video

You have locked hero frames. Now you turn each one into a short moving clip. The shape is always the same: **a heavy start frame (carries the whole look) + a tiny motion prompt (one verb, no camera move).** One shot per clip, 2–4 seconds.

There are three ways to do the animation step. Pick by how hands-on you want to be.

---

## Route A — Higgsfield (copy and paste, no code)

Best when you want full manual control and don't want to touch an API. This is the "do it by hand in the browser" route.

**How it works:**
1. You have your hero stills (`assets/hero-frames/`). Those are your start frames.
2. For each beat that moves, you also write an **end-frame** — a one-line description of where the shot lands. Higgsfield interpolates the gap between the start still and the end-frame, so you get real movement instead of faking it with separate stills.
3. In Higgsfield: drop the still as the **start frame**, paste the **style block first**, then the end-frame line. The style block keeps the man, the room, the clay look, and the palette identical.
4. Run it. Download the clip. Repeat per beat.

**The copy-paste pattern (every shot):**
```
[STYLE BLOCK]  ← from prompts/MASTER-PROMPTS.md, prepend every time
[END-FRAME LINE]  ← e.g. "Full raccoon reveal complete, yellow hard hat
                     catching the amber light, utility belt swinging,
                     overwhelmed mid-turn."
```
Prepending the style block on every single shot is the whole continuity trick here. Loose prompts drift; the welded style block doesn't.

**Notes from the project:**
- Higgsfield's API/MCP is metered, so the practical move was to automate up to the metered limit on your own image key, and do the rest by hand.
- Higgsfield "Soul" can hold a trained character (it held the raccoon turntable strongly; novel scenes were softer). You attach the trained ID in the Character tab to reuse it.
- A full set was planned as 36 hero stills + ~40 motion end-frames ≈ 76 frames. That count lives in the parent project's `HIGGSFIELD-PACK.md` if you want the exact end-frame list.

**Use Route A when:** you want to art-direct each shot by hand, you're comfortable in the browser, and you don't want to write or run code.

---

## Route B — ByteDance / Seedance, direct API (Claude drives it)

Best when you want it automated. This is the route where Claude calls the model directly and you don't touch a browser. Seedance is ByteDance's image-to-video model, reached through the **ModelArk / BytePlus Ark** API.

**How it works:**
1. You give Claude a start frame and a one-line motion prompt.
2. The script (`scripts/generate_seedance.py`) scales the frame to 720×1280, base64-encodes it, posts a generation task to Ark, polls until it's done, downloads the clip, and strips the native audio (voice gets synced in post).
3. Claude can batch this: submit all clips, poll them in parallel, assemble.

**Run it:**
```bash
# .env needs: ARK_API_KEY, ARK_BASE, ARK_MODEL
python3 scripts/generate_seedance.py assets/hero-frames/SB021.png \
  "The raccoon yanks a lever, gauges swing to red. Obvious claymation, stop-motion stutter, no camera move." \
  out/raccoon_lever.mp4 --dur 4
```

**The settings that matter:**
- Aspect 9:16, no sound in the render (voice-to-voice in post).
- "Stop-frame clay animation, ~12fps stutter, NOT smooth slo-mo." The model wants to smooth into glossy CGI — fight it.
- "Obvious claymation, not a real person" clears the safety filter that flags realistic humans.
- One verb per clip, no camera move. Crowding a clip with beats makes it rush.

**The real numbers from the project:**
- A 5s 9:16 720p clip takes ~135 seconds and ~109k tokens.
- AI video is dice: a usable take can take several re-rolls, up to ~10. Don't pre-burn 10 — roll, check, roll again until usable.
- **Activate the model in the Ark Console first.** A `ModelNotOpen` error means it isn't activated on your account.
- Output is only 720×1280 and softens detail. For static or highly detailed beats (a dark city, the lava floor), use a sharp still + simple motion instead of a full Seedance render.

**Use Route B when:** you want the whole thing automated, you have an Ark API key, and you want Claude to run the loop end to end.

---

## Route C — A connector inside Claude

Short answer: **there is no image-or-video generation model wired into Claude as a connector on this account today, except Canva.** Full detail in `04-CONNECTORS.md`.

What that means in practice:
- The image and video generation in this project did **not** go through a Claude connector. It went through API keys (Gemini for stills, Ark/Seedance for video) and copy-paste (ChatGPT for storyboards, Higgsfield for animation).
- The one connector that can make an image is **Canva** (`generate-design`). It's built for graphics and layouts, not clay-animation film frames, so it's the wrong tool for this specific look — but it's the honest answer to "what connector can generate images for me right now."
- If you want the fully-in-Claude experience, the path is Route B: Claude holds the API key and drives the model directly. That's as close to "Claude generates the video for me" as it gets today.

---

## After the video step

Assemble the clips in order, sync the locked voiceover, burn captions from the voiceover, export 9:16 with `+faststart` and a new filename every time (never overwrite a file a player may have open). Then review it (see `05-TOOLS-AND-UI.md`).

## Which route should you start with?

- **No code, full control:** Route A (Higgsfield).
- **Automated, Claude does the work:** Route B (Seedance API).
- **Just a graphic, not a film:** Route C (Canva connector).
