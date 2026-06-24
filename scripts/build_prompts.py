#!/usr/bin/env python3
"""build_prompts.py - single source of truth for "My Feet Keep Filing Complaints".
Composes every storyboard prompt from locked bible blocks + per-frame action.
Writes prompts/storyboard_frames.json and prompts/generated/SBxxx.txt.
Run: python scripts/build_prompts.py
"""
import json, os, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
PROMPTS = ROOT / "prompts"
GEN = PROMPTS / "generated"
GEN.mkdir(parents=True, exist_ok=True)

# ---- LOCKED BLOCKS ----
CORE_RULE = ("Native vertical 9:16 cinematic frame, single full-frame final-film composition, "
    "not a storyboard sheet, not a collage, no panel borders, no labels, no text, no subtitles.")

MASTER_STYLE = ("Stop-frame clay animation, handmade clay characters with visible fingerprints, "
    "handcrafted miniature practical sets, warm practical lighting, shallow depth of field, "
    "cinematic 35mm lens feel with subtle film grain, rich tactile textures, imperfect physical "
    "materials, dark blue shadows, amber practical lights, grounded suburban realism, emotional "
    "deadpan comedy.")

GUY = ("THE GUY: a 52-year-old man, 5 foot 10, slightly soft midsection, narrow shoulders, thin "
    "forearms, oval face, drooping eyelids, crow's feet, five o'clock shadow, dark brown messy "
    "bedhead hair graying at the temples, faded charcoal t-shirt, dark navy sweatpants, bare feet, "
    "permanently tired deadpan expression.")
WIFE = ("THE WIFE: a middle-aged woman asleep on the camera-right side of the bed, peaceful, hair on "
    "the pillow, never awake, no dialogue, background presence only.")
DOG = ("THE DOG: an old golden retriever mix, cream and light gold fur, asleep and completely "
    "unbothered, seen through the doorway.")
RACCOON = ("THE RACCOON: a tiny clay raccoon utility worker, dark gray fur, scratched yellow hard hat, "
    "oversized utility belt, frantic sleep-deprived energy, overwhelmed but trying his best.")

ENV = {
 "bedroom": ("Small suburban bedroom at 3:00 AM, muted dark blue walls, wrinkled gray quilt, cheap "
    "beige bedside lamp, red digital alarm clock, cluttered nightstand with glasses and a glass of "
    "water, warm tungsten practical light, deep shadows, lived-in."),
 "kitchen": ("Small suburban kitchen late at night, warm wood cabinets, worn laminate counters, "
    "under-cabinet lighting, a half-full glass of water on the counter, quiet and empty."),
 "nerve_city": ("A miniature utility city hidden inside the human nervous system: power substations, "
    "transformers, communication towers, maintenance tunnels, copper wiring, warm amber electrical "
    "glow, overworked infrastructure barely functioning."),
 "control_room": ("A tiny cramped industrial control room inside the nervous system, cluttered "
    "consoles, analog gauges, warning lights, lever banks, paperwork, coffee cups, a complaints "
    "board, warm amber light."),
 "pain_pulse": ("Warm amber pulses of light traveling beneath the clay skin of the foot, subtle "
    "glowing pathways under the surface, a grounded metaphor for neuropathy, not magical, not sci-fi."),
 "floor_lava": ("A normal hardwood floor that looks unchanged until contact; amber fractures of light "
    "spread beneath the floorboards where the bare foot touches down, subtle and believable."),
}

CAM_HUMAN = "Camera: locked-off, eye-level, symmetrical, intimate, 35 to 50mm feel, slow push-in energy."
CAM_NERVE = "Camera: dynamic, compressed, slightly chaotic, amber electrical light, more kinetic."

CONTINUITY = ("Bedroom layout is fixed: nightstand, lamp, red digital clock and glass of water stay "
    "camera-left; the wife stays asleep camera-right; the open doorway may reveal the hallway and the "
    "sleeping dog. Do not redesign the room or move the bed between frames.")

NEGATIVE = ("Negative: no collage, no grid, no comic layout, no frame numbers, no subtitles, no "
    "captions, no text, no labels, no extra raccoon before SB020, no redesigned bedroom, no changed "
    "bed placement, no extra rooms, no glossy CGI, no Pixar polish, no medical gore, no horror blood, "
    "no neon cyberpunk.")

# ref keys map to references/<key>.png used as image conditioning
# chars/env drive which locked text blocks get included
FRAMES = [
 ("SB001","0:00","bedroom",["wife","dog"],["main_character","house_bedroom_wife_dog"],"","Dark compact bedroom. Wife asleep camera-right. Dog asleep through the doorway. Lamp off. Red clock reads 3:00."),
 ("SB002","0:01","bedroom",["guy","wife"],["main_character"],"","Lamp snaps on. The man's eyes open. Wife stays asleep."),
 ("SB003","0:02","bedroom",["guy","wife"],["main_character"],"","He bolts upright, startled, looking down toward his feet."),
 ("SB004","0:03","bedroom",["guy","wife"],["main_character"],"My feet and I haven't spoken in years.","He grabs one foot, hunched on the edge of the bed."),
 ("SB005","0:04","bedroom",["guy","wife"],["main_character"],"Last night, they had something to say.","Deadpan stare toward camera."),
 ("SB006","0:05","bedroom",["guy","wife"],["main_character"],"I live with my nervous system.","He gestures awkwardly at his own legs like roommates."),
 ("SB007","0:06","bedroom",["guy","wife"],["main_character"],"We've never met.","Centered, defeated, hands hanging."),
 ("SB008","0:07","bedroom",["guy","wife","dog"],["main_character","house_bedroom_wife_dog"],"I get outvoted.","Medium-wide, same bedroom, wife asleep, dog through doorway, shoulders collapsed."),
 ("SB009","0:08","bedroom_insert",[],["main_character"],"Three a.m.","Insert on the red clock reading 3:00, lamp glow, glass of water beside it."),
 ("SB010","0:09","bedroom",["guy","wife"],["main_character"],"Whole house asleep.","Wide bedroom, house still, wife asleep."),
 ("SB011","0:11","bedroom",["guy"],["main_character"],"","Close on his tired eyes open in the darkness."),
 ("SB012","0:12","bedroom_insert",[],["pain_lava"],"","Bare foot under the blanket, completely still."),
 ("SB013","0:13","bedroom_insert",[],["pain_lava"],"My feet keep insisting something's wrong.","Subtle amber pulses move under the clay skin of the foot."),
 ("SB014","0:15","bedroom",["guy"],["main_character"],"They never specify what.","He stares at the ceiling, exhausted."),
 ("SB015","0:16","bedroom_insert",[],["main_character"],"","Ordinary bare feet on the hardwood, visually normal."),
 ("SB016","0:17","bedroom",["guy"],["main_character"],"But under the skin it's a city...","Close on his face as he realizes the invisible chaos."),
 ("SB017","0:18","nerve_city",[],["nerve_city"],"","Transition into the miniature nerve city: amber utility lights, wires, transformers."),
 ("SB018","0:19","nerve_city",[],["nerve_city"],"","Nerve-city overview, tiny power-grid highways and substations."),
 ("SB019","0:20","nerve_city",[],["nerve_city","control_room"],"","Sparks in the junction hub, lights flickering."),
 ("SB020","0:21","control_room",["raccoon"],["raccoon","control_room"],"","Raccoon silhouette at the control station, not the full hero yet."),
 ("SB021","0:22","control_room",["raccoon"],["raccoon","control_room"],"...and the power grid's run by a raccoon.","Full raccoon reveal: yellow hard hat, utility belt, overwhelmed."),
 ("SB022","0:23","control_room",["raccoon"],["raccoon","control_room"],"","Raccoon frantically pulls levers, warning lights flashing."),
 ("SB023","0:24","control_room",["raccoon"],["raccoon","control_room"],"","Control-room chaos: gauges, paperwork, the complaints board."),
 ("SB024","0:25","nerve_city",[],["nerve_city"],"","A power surge blasts through the nerve city."),
 ("SB025","0:26","bedroom",["guy","wife"],["main_character"],"Getting up is now a group project.","Back in the bedroom. He sits on the edge of the bed, planning."),
 ("SB026","0:27","bedroom",["guy"],["main_character"],"I scout the floor like it owes me money.","He studies the hardwood floor like an enemy."),
 ("SB027","0:28","floor",["guy"],["main_character","pain_lava"],"","His foot hovers above the normal-looking floor."),
 ("SB028","0:29","floor",["guy"],["pain_lava"],"Ground is lava. Please advise.","Foot touches down; amber cracks spread beneath the floorboards."),
 ("SB029","0:30","bedroom",["guy"],["main_character"],"","He winces, full-body pain held in deadpan restraint."),
 ("SB030","0:31","bedroom",["guy"],["main_character"],"There's no advice. You just walk through it.","Slow careful crossing of the dark room."),
 ("SB031","0:32","kitchen",["guy"],["main_character"],"I used to be in charge of my feet.","Kitchen late night, under-cabinet light, glass of water on the counter, he stands still."),
 ("SB032","0:35","bedroom",["guy","wife","dog"],["main_character","house_bedroom_wife_dog"],"I ask them to knock it off. They won't. We just live here.","Back in bed, lamp off, wife asleep, dog asleep, the man awake in the darkness."),
]

CHAR_BLOCK = {"guy": GUY, "wife": WIFE, "dog": DOG, "raccoon": RACCOON}

def env_block(loc):
    if loc.startswith("bedroom"): return ENV["bedroom"]
    if loc == "kitchen": return ENV["kitchen"]
    if loc == "nerve_city": return ENV["nerve_city"]
    if loc == "control_room": return ENV["control_room"]
    if loc == "floor": return ENV["floor_lava"]
    return ""

def compose(loc, chars, action):
    cam = CAM_NERVE if loc in ("nerve_city", "control_room") else CAM_HUMAN
    parts = [CORE_RULE, MASTER_STYLE]
    for c in chars:
        if c in CHAR_BLOCK: parts.append(CHAR_BLOCK[c])
    e = env_block(loc)
    if e: parts.append(e)
    if loc in ("bedroom_insert","floor") or "pain" in str(chars): parts.append(ENV["pain_pulse"])
    parts.append("SHOT: " + action)
    parts.append(cam)
    parts.append("Continuity: " + CONTINUITY)
    parts.append(NEGATIVE)
    return " ".join(parts)

frames = []
for fid, tc, loc, chars, refs, vo, action in FRAMES:
    prompt = compose(loc, chars, action)
    refkeys = list(refs)
    if "wife" in chars and "wife" not in refkeys:
        refkeys.append("wife")  # lock her asleep look
    frames.append({
        "id": fid, "timecode": tc, "location": loc, "characters": chars,
        "references": [f"references/{r}.png" for r in refkeys],
        "vo": vo, "camera": ("nerve" if loc in ("nerve_city","control_room") else "human"),
        "action": action, "continuity": CONTINUITY, "prompt": prompt,
    })
    (GEN / f"{fid}.txt").write_text(prompt + "\n", encoding="utf-8")

(PROMPTS / "storyboard_frames.json").write_text(json.dumps(frames, indent=2), encoding="utf-8")
print(f"Wrote {len(frames)} frames -> prompts/storyboard_frames.json and prompts/generated/*.txt")
