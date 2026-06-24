#!/usr/bin/env python3
"""validate_prompts.py - guardrail every frame prompt before generation."""
import json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[1]
frames = json.loads((ROOT / "prompts" / "storyboard_frames.json").read_text())
errors = []
for f in frames:
    p = f["prompt"]
    if "Native vertical 9:16" not in p:
        errors.append(f"{f['id']}: missing 'Native vertical 9:16'")
    if "single full-frame" not in p:
        errors.append(f"{f['id']}: missing 'single full-frame'")
    # a positive ask for a sheet is forbidden; "not a storyboard sheet" is the required rule
    head = p.split("Negative:")[0].replace("not a storyboard sheet", "")
    if "storyboard sheet" in head or "storyboard panels" in head:
        errors.append(f"{f['id']}: positive ask for a storyboard sheet leaked in")
    if f["id"] != "SB001":
        # raccoon must not appear before SB020
        if int(f["id"][2:]) < 20 and "RACCOON:" in p:
            errors.append(f"{f['id']}: raccoon described before SB020")
    if not f["references"]:
        errors.append(f"{f['id']}: no reference image attached")
if errors:
    print("VALIDATION FAILED:")
    for e in errors: print("  -", e)
    sys.exit(1)
print(f"OK: {len(frames)} frames valid.")
