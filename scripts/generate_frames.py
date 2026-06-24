#!/usr/bin/env python3
"""generate_frames.py - render each storyboard frame as a native 9:16 single image,
conditioned on the locked design-board references so the puppets stay consistent.

Usage:
  GEMINI_API_KEY=... python scripts/generate_frames.py --frames 1-8
  GEMINI_API_KEY=... python scripts/generate_frames.py --frames 9-16 &   # parallel
  GEMINI_API_KEY=... python scripts/generate_frames.py --all
Model: gemini-2.5-flash-image (best "same character, new shot" via reference images).
"""
import os, sys, json, base64, pathlib, urllib.request, argparse

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs" / "storyboard_frames"
OUT.mkdir(parents=True, exist_ok=True)
MODEL = os.environ.get("IMAGE_MODEL", "gemini-2.5-flash-image")

def b64(p):
    return base64.b64encode(pathlib.Path(p).read_bytes()).decode()

def call_gemini(prompt, ref_paths):
    key = os.environ.get("GEMINI_API_KEY")
    if not key:
        raise SystemExit("Set GEMINI_API_KEY")
    guard = ("\nRender at native vertical 9:16, high resolution. Output exactly ONE photographic film "
             "frame. The attached images are identity and style references only. Do NOT copy their "
             "panel layout, do NOT add inset thumbnails, grids, or reference-sheet panels. One scene, "
             "one frame, edge to edge.")
    parts = [{"text": prompt + guard}]
    for r in ref_paths:
        fp = ROOT / r
        if fp.exists():
            parts.append({"inline_data": {"mime_type": "image/png", "data": b64(fp)}})
    body = json.dumps({"contents": [{"parts": parts}]}).encode()
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent?key={key}"
    req = urllib.request.Request(url, data=body, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=180) as resp:
        data = json.loads(resp.read())
    for part in data.get("candidates", [{}])[0].get("content", {}).get("parts", []):
        blob = part.get("inline_data") or part.get("inlineData")
        if blob and blob.get("data"):
            return base64.b64decode(blob["data"])
    raise RuntimeError("no image in response")

def parse_range(s, n):
    if s == "all":
        return list(range(1, n + 1))
    a, _, b = s.partition("-")
    return list(range(int(a), int(b or a) + 1))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--frames", default="all")
    ap.add_argument("--all", action="store_true")
    a = ap.parse_args()
    frames = json.loads((ROOT / "prompts" / "storyboard_frames.json").read_text())
    want = list(range(1, len(frames) + 1)) if a.all else parse_range(a.frames, len(frames))
    for f in frames:
        idx = int(f["id"][2:])
        if idx not in want:
            continue
        out = OUT / f"{f['id']}.png"
        try:
            png = call_gemini(f["prompt"], f["references"])
            out.write_bytes(png)
            print(f"  OK {f['id']} -> {out.relative_to(ROOT)} ({len(png)//1024}kb)")
        except Exception as e:
            print(f"  FAIL {f['id']}: {e}")

if __name__ == "__main__":
    main()
