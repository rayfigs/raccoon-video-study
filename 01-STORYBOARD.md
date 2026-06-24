# 01 — Generate the Storyboard

Goal: turn a locked script into 36 panels that share one consistent world, so the man, the room, and the raccoon look identical from the first frame to the last.

## The method: batch sheets, not single panels

The strongest continuity trick is to generate a **whole sheet of 12 panels in one image**, not 12 separate images. When the model draws all 12 at once it keeps the same face, the same room, the same light across the sheet, because it's one render. You do 3 sheets of 12 = 36 panels.

Then, when you generate sheet 2, you tell it to match sheet 1. Same for sheet 3.

This was done in **ChatGPT image gen** (paste one sheet brief at a time). It works in any image tool that can take reference images and hold a layout.

## The two files you paste

- `prompts/MASTER-PROMPTS.md` — the locked bible: style block, characters, environments, camera, negatives. This rides on everything.
- The full storyboard brief (in the parent project: `STORYBOARD-SPEC-FOR-CHATGPT.md`) — the panel-by-panel shot list with the voiceover each panel depicts.

## The three golden rules baked into the brief

1. **Continuity.** Same man, same face, same bedroom every frame. Lamp, red 3:00 clock, and glass of water stay camera-left. Wife asleep camera-right. Never move the bed.
2. **Every panel is a different shot.** Never repeat the same "man on the edge of the bed" pose. Break up the human shots with inserts (just the foot, just the clock). This is the single most important rule for keeping it watchable.
3. **The raccoon never appears before panel SB021.** A silhouette tease is allowed at SB020. The reveal has to be earned.

## The 3 sheets

| Sheet | Panels | Beat |
|---|---|---|
| 1 | SB001–012 | The wake-up. Dark bedroom, lamp snaps on, he grabs his foot, deadpan to camera. |
| 2 | SB013–024 | Into the body. Pulses under the skin → camera dives through → nerve city → the **raccoon reveal** → control-room chaos → power surge. |
| 3 | SB025–036 | Floor is lava, and home. He plans the trip across the floor, foot contact cracks the floorboards, the raccoon reacts, he crosses slowly, resigned close-up. |

## Caption rule

**No text inside the frames.** No labels, no subtitles baked into the art. The voiceover column in the brief only tells the model what each panel depicts. Real subtitles get added later in post from the locked voiceover.

## The continuity method if you recreate from scratch

Two ways to build the panels:

- **Parallel (one sheet at a time):** fast, continuity comes from the whole-sheet render. Good default.
- **Edit-chain (strongest):** build each frame by editing the previous accepted frame and changing only the described action, so continuity is inherited instead of re-rolled. Slower, but the most stable. Use this if a sheet starts drifting.

Either way: attach the design boards (`assets/design-boards/`) as references on every sheet, and anchor hard to the previous panel.

## Self-check before you call a sheet done

- Did the man land in the same seated pose more than twice? Redo those.
- Are there inserts that are NOT the man (foot, clock, pulses, lava floor)?
- Same face in every panel? Raccoon hidden until SB021? No text anywhere in the art?

The 36 finished panel prompts are in `prompts/per-frame-prompts/` so you can see exactly what each one says.
