# 02 — Turn the Storyboard into Locked Hero Frames

The storyboard sheets prove the world. Now you render each beat as a clean, native 9:16 single image — one hero frame per shot — that holds up as the start frame for the video step.

## The model

**Gemini 2.5 Flash Image** (`gemini-2.5-flash-image`). It was picked because it does "same character, new shot" better than the alternatives when you feed it reference images. Each frame is generated fresh but conditioned on the locked design boards, so the man and the room carry over.

You can swap models. The script has one function, `call_gemini()`, that you edit to point at a different image API. The prompts and the batching stay the same.

## How continuity is enforced

Every frame prompt is composed of the same locked blocks plus the one thing that changes (the shot). The blocks live in `prompts/MASTER-PROMPTS.md`:

- **Core rule** — native 9:16, single full-frame, not a storyboard sheet, no text.
- **Master style** — the clay look, fingerprints, practical sets, warm tungsten + 3am blue.
- **Characters** — the guy, the wife, the dog, the raccoon (never before SB020).
- **Environments** — bedroom, nerve city, control room, lava floor.
- **Continuity** — lamp/clock/water camera-left, wife camera-right, never move the bed.
- **Negative** — no collage, no grid, no glossy CGI, no Pixar polish, no neon.

On top of that, the design boards in `assets/design-boards/` are attached as **image references** on every call. That is what keeps the face and the room from drifting.

## The traps to bake in as defaults

These cost real regens before they became defaults:

- **Portrait-only references.** Feed it a landscape reference and it forces a landscape output. Only attach portrait refs.
- **One scene, one frame, edge to edge.** The references are identity and style only — tell the model not to copy their panel layout or add inset thumbnails.
- **Deep focus, sharp, no haze** on any detailed environment frame.
- **Wearing shoes** plus a footwear check on any outdoor or clothed shot.

The script already appends a guard line that enforces "exactly ONE photographic film frame, references are identity only, do not copy panel layout."

## Run it

```bash
# render specific frames
GEMINI_API_KEY=xxxx python3 scripts/generate_frames.py --frames 21

# render a range, in parallel
GEMINI_API_KEY=xxxx python3 scripts/generate_frames.py --frames 1-8 &
GEMINI_API_KEY=xxxx python3 scripts/generate_frames.py --frames 9-16 &

# render everything
GEMINI_API_KEY=xxxx python3 scripts/generate_frames.py --all
```

Frames land as `SB001.png … SB036.png`. Sample outputs (including the raccoon reveal `SB021.png`) are in `assets/hero-frames/`.

## How the prompts are built

`scripts/build_prompts.py` is the source of truth. It holds the locked blocks and the per-frame shot lines and emits the 36 prompt files in `prompts/per-frame-prompts/`. Edit the blocks there to change the look globally, then re-run it. `scripts/validate_prompts.py` checks every frame is 9:16, single-frame, has a reference, and has no raccoon before SB020.

## The QA gate (run before you show anyone)

Check each frame for: identity match, shoes, anatomy (no extra or duplicate parts), aspect ratio, sharpness, continuity against the anchor board. Most of the redo rounds on this project were things this 20-second check would have caught. Never declare a set consistent off a sample — look at all of them.
