# Study — How the Raccoon Video Got Made

A short case study of "My Feet Keep Filing Complaints," from the first mushy test to the locked 60-second cut. The point of this doc is to save you the cycles we burned, so read the journey before you copy the process.

## The idea

One creative conceit: chronic neuropathy, told as a guy whose nervous system is a failing city, and the night-shift worker keeping the lights on is a frantic raccoon in a hard hat. Deadpan comedy, clay look, grounded suburban realism. The raccoon reveal at the halfway mark is the whole reason the piece works, so everything before it is setup and everything after is payoff.

## The result

- 60-second 9:16 stop-motion clay short.
- 14 locked voiceover lines driving the cut.
- 36 storyboard panels → 36 hero frames → animated clips → final assembly.
- Final file: `final/raccoon-video-final.mp4`.

## The journey (what each phase taught us)

The cut went through 26 versions. The short version of the arc:

- **Early tests (~106s):** one-shot text-to-video. Mushy, no weight, the raccoon came out as a bobblehead with a double torso. Lesson: text-to-video alone won't hold a character.
- **First real cut (v7, 81.8s):** locked the voiceover first, then built to it. Everything got better the moment the script stopped moving.
- **Middle (v8–v16):** tightening. Cut intro fluff, opened on line 1, split the "complain" line into a hot foot and an ice foot, moved the raccoon panic montage to the lava climax. This is where rhythm got found.
- **Polish (v17–v26):** fixing the recurring complaints below — shoes, sharpness, anatomy, continuity.

Net: 106 seconds of mush became 60 seconds where every beat carries a deliberate image.

## The complaints that ate the most time (so you can skip them)

Ranked by how many separate times they came up:

1. **Blurry / low-res (6+ times).** Three causes: low-res source panels, the video model only outputs 720p and *softens* detail, and phones upscale 720 to full width. Fix: start from genuinely sharp stills, and for static or detailed beats use a sharp still + simple motion instead of a full video render.
2. **Shoes / barefoot (5 times).** The model kept leaving him barefoot or painting his feet shoe-colored on outdoor shots. Fix: "wearing shoes" in the prompt plus a footwear check on every clothed shot.
3. **Video artifacts (4 times).** Pants morphing, brightness flashes, a character jumping too high. Fix: trim around the error before you re-roll; a re-roll costs tokens, a trim costs nothing.
4. **Continuity breaks (4 times).** An invented room, a mismatched bedroom, an off-brand wife. Fix: anchor every frame to a real established frame or board.
5. **Anatomy errors (3 times).** Double-torso raccoon, an extra pair of feet, a disembodied foot. Fix: extreme-simple framing, and edit from a clean frame instead of generating fresh.
6. **Stale cache (4 times).** The review page kept showing old cuts. Fix: versioned URLs and no-store headers.

## What actually moved the quality

- **Voice-first.** Lock the voiceover to the final script before touching visuals.
- **Animatic from stills first, then ONE video pass.** Stills lock structure and rhythm cheaply; only spend video generation where motion earns it.
- **Salvage before re-roll.** Trimming around an artifact beats re-generating.
- **Heavy "obvious claymation, not a real person" prompting** to clear the video model's safety filter (it flags realistic humans).
- **A lean, versioned review page** so feedback is one tap, not a screen-share.

## The process this leads to (do this from the start)

1. Lock script + voiceover. No image generation until the lines are final.
2. Build the storyboard (`01-STORYBOARD.md`).
3. Render hero frames conditioned on the design boards (`02-IMAGES.md`).
4. Cut an animatic from the stills, get rhythm signed off.
5. ONE video pass over the approved frames (`03-VIDEO.md`).
6. Bake the known traps into your prompts as defaults: portrait-only references, "obvious claymation," "wearing shoes," "deep focus sharp no haze."
7. QA gate every frame before showing it: identity, shoes, anatomy, aspect ratio, sharpness, continuity. Most re-do rounds were things a 20-second check would have caught.

## The proven recipe, in one line

**A heavy still (carries the whole look) + a tiny motion prompt (one verb, no camera move) + portrait-only references + "Aardman, not a real person" to clear the filter + a QA gate.** One shot per clip, 2–4 seconds each.
