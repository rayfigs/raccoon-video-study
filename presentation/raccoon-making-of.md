---
marp: true
theme: default
paginate: true
style: |
  @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@400;600;700;800&family=Raleway:wght@100;200;300;400&family=IBM+Plex+Mono:wght@300;400;500&display=swap');

  :root {
    --accent: #ff8c1a; --accent-hover: #ffab4d;
    --dark: #050402; --card: #100b06; --border: #1c140b;
    --body: #a89e90; --label: #6f6557; --muted: #574e42; --light: #fff;
    --green: #22c55e; --red: #ef4444; --yellow: #f5a623;
  }
  section {
    background: var(--dark); color: var(--light);
    font-family: 'Raleway', sans-serif; font-weight: 200;
    padding: 52px 68px; line-height: 1.5;
  }
  h1 { font-family: 'Outfit'; font-weight: 800; font-size: 2.9em; color: var(--light); letter-spacing: -0.02em; line-height: 1.04; margin: 0 0 0.15em; }
  h2 { font-family: 'Raleway'; font-weight: 100; font-size: 1.25em; color: #9a8f80; margin: 0 0 0.5em; }
  h3 { font-family: 'Outfit'; font-weight: 700; font-size: 0.62em; color: var(--accent); text-transform: uppercase; letter-spacing: 0.22em; margin: 0 0 0.4em; }
  h4 { font-family: 'Outfit'; font-weight: 600; font-size: 0.92em; color: var(--light); margin: 8px 0 4px; }
  strong { color: var(--accent); font-weight: 400; }
  p { font-size: 0.86em; color: var(--body); }
  ul { font-size: 0.86em; color: var(--body); }
  li { margin: 4px 0; }
  a { color: var(--accent-hover); }

  section.lead { display: flex; flex-direction: column; justify-content: center; align-items: center; text-align: center; }
  section.lead h1 { font-size: 4em; }

  .divider { width: 54px; height: 3px; background: var(--accent); margin: 14px auto 18px; border-radius: 2px; }
  .divider-l { width: 54px; height: 3px; background: var(--accent); margin: 10px 0 16px; border-radius: 2px; }

  .step-num { font-family: 'Outfit'; font-weight: 800; font-size: 0.7em; color: var(--accent); letter-spacing: 0.1em; }
  .kicker { font-family: 'Outfit'; font-weight: 700; font-size: 0.6em; color: var(--label); text-transform: uppercase; letter-spacing: 0.24em; }

  .card { background: var(--card); border: 1px solid var(--border); border-radius: 12px; padding: 16px 18px; }
  .card h4 { margin-top: 0; }
  .card p { font-size: 0.78em; margin: 4px 0 0; }
  .row { display: flex; gap: 16px; }
  .col { flex: 1; }

  .tag { display: inline-block; font-family: 'Outfit'; font-weight: 600; font-size: 0.56em; letter-spacing: 0.1em; text-transform: uppercase; padding: 4px 11px; border-radius: 5px; background: #ff8c1a14; color: var(--accent); border: 1px solid #ff8c1a33; }
  .tag-row { display: flex; gap: 8px; flex-wrap: wrap; margin-top: 12px; }

  .pill { display:inline-flex; align-items:center; gap:7px; background: var(--card); border:1px solid var(--border); border-radius: 9px; padding: 8px 15px; font-size: 0.72em; color: var(--body); }
  .pill strong { font-family:'Outfit'; font-weight:700; font-size:1.35em; color: var(--light); }
  .pill-row { display:flex; gap:12px; justify-content:center; margin-top:18px; flex-wrap:wrap; }

  .frame { border-radius: 10px; border: 1px solid var(--border); display:block; }
  .num { font-family:'Outfit'; font-weight:800; color: var(--accent); font-size: 1.1em; }

  .flow { display:flex; align-items:center; gap:8px; flex-wrap:wrap; justify-content:center; margin-top:14px; }
  .flow .box { background: var(--card); border:1px solid var(--border); border-radius:8px; padding:9px 13px; font-family:'Outfit'; font-weight:600; font-size:0.62em; color:var(--light); text-align:center; }
  .flow .arr { color: var(--accent); font-weight:700; }

  table { font-size: 0.74em; color: var(--body); border-collapse: collapse; width: 100%; margin-top: 8px; background: transparent; }
  tr { background: transparent !important; }
  th { background: transparent !important; font-family:'Outfit'; font-weight:600; font-size: 0.82em; color: var(--label); text-transform: uppercase; letter-spacing: 0.08em; text-align: left; border: none; border-bottom: 1px solid var(--border); padding: 7px 10px; }
  td { background: transparent !important; padding: 7px 10px; border: none; border-bottom: 1px solid #0e0a05; color: var(--body); }
  td strong { color: var(--light); font-weight: 600; }

  .code { background: #0a0703; border: 1px solid var(--border); border-radius: 10px; padding: 13px 15px; font-family: 'IBM Plex Mono', ui-monospace, Menlo, monospace; font-size: 0.62em; line-height: 1.45; color: #b9ad9c; white-space: pre-wrap; }
  .code .c-label { display:block; font-family:'Outfit'; font-weight:700; font-size:0.92em; letter-spacing:0.12em; text-transform:uppercase; color: var(--accent); margin-bottom:7px; }
  .code .dim { color: var(--muted); }
  .code .hi { color: var(--light); }
  .steplabel { font-family:'Outfit'; font-weight:800; font-size:0.6em; color:var(--accent); letter-spacing:0.1em; text-transform:uppercase; }

  footer { color: var(--muted); font-size: 0.6em; }
footer: 'My Feet Keep Filing Complaints — Making-Of'
---

<!-- _class: lead -->
<!-- _paginate: false -->
<!-- _footer: '' -->

![bg brightness:0.28](./media/SB021.png)

<div class="kicker">A Making-Of Study</div>

# My Feet Keep<br>Filing Complaints

<div class="divider"></div>

How one tired guy, a nervous system, and a **raccoon in a hard hat** got made — start to finish.

<div class="tag-row" style="justify-content:center;">
  <span class="tag">Stop-motion clay</span>
  <span class="tag">9:16</span>
  <span class="tag">60 seconds</span>
  <span class="tag">AI pipeline</span>
</div>

---

<div style="text-align:center;">

### Start with the final output

## Watch it first

</div>

<div style="width:236px; height:420px; margin:6px auto 0; border-radius:14px; overflow:hidden; border:1px solid var(--border); background:#000;">
<video src="./media/final.mp4" controls poster="./media/SB005.png" style="width:100%; height:100%; object-fit:cover; display:block;"></video>
</div>

<p style="margin-top:12px; color: var(--muted); font-size:0.72em; text-align:center;">64s · vertical 9:16 · clay look · raccoon reveal at the halfway mark</p>

---

### What it is

## The idea in one breath

<div class="row" style="margin-top:10px;">
<div class="col">

A perpetually tired **52-year-old** narrates, deadpan, about his feet acting up at 3am.

Under his skin is a literal **city**. The power grid is run by an overwhelmed **raccoon in a yellow hard hat**, yanking levers, drowning in complaints.

That raccoon reveal is the whole reason the piece works. Everything before it is setup. Everything after is payoff.

<div class="tag-row">
  <span class="tag">Neuropathy, retold</span>
  <span class="tag">Deadpan comedy</span>
  <span class="tag">Suburban realism</span>
</div>

</div>
<div class="col" style="flex:0 0 200px;">

<img src="./media/SB021.png" class="frame" style="width:100%;" />
<p style="font-size:0.62em; color:var(--muted); text-align:center; margin-top:6px;">The hero shot: SB021</p>

</div>
</div>

---

### The whole pipeline, one picture

## Script → frames → motion → film

<div class="flow">
  <div class="box">LOCK<br>script + VO</div>
  <span class="arr">→</span>
  <div class="box">STORYBOARD<br>36 panels</div>
  <span class="arr">→</span>
  <div class="box">DESIGN BOARDS<br>7 locked refs</div>
  <span class="arr">→</span>
  <div class="box">HERO FRAMES<br>Gemini stills</div>
  <span class="arr">→</span>
  <div class="box">ANIMATE<br>frame → clip</div>
  <span class="arr">→</span>
  <div class="box">ASSEMBLE<br>VO + captions</div>
  <span class="arr">→</span>
  <div class="box">REVIEW<br>on a phone</div>
</div>

<div class="row" style="margin-top:26px;">
<div class="col card">
<h4>The one rule that makes it work</h4>
<p>Lock the script and voiceover <strong>before</strong> you generate a single image. Every time that got skipped, the visuals had to be redone when a line changed. Audio first, structure second, pretty pictures last.</p>
</div>
<div class="col card">
<h4>The second rule</h4>
<p>Continuity comes from <strong>references, not luck</strong>. One locked style block plus the design boards ride on every frame, so the man, the room, and the raccoon never drift.</p>
</div>
</div>

---

<!-- _class: lead -->
<!-- _footer: '' -->

<div class="kicker">The process, step by step</div>

# Seven steps

<div class="divider"></div>

Lock · Storyboard · Boards · Frames · Animate · Assemble · Review

---

### Step 1 of 7

## Lock the script and the voiceover

<div class="row" style="margin-top:10px;">
<div class="col">

Fourteen voiceover lines. Nothing visual happens until these are final.

- **Voice-first.** The cut is driven by the audio, not the other way around.
- Synthesized with ElevenLabs ("Brian," 0.9x pace), but any TTS works.
- The lines decide the beats. The beats decide the shots.

<div class="card" style="margin-top:14px;">
<p style="color:var(--body); font-style:italic;">"But under the skin it's a city, and the power grid's run by a raccoon."</p>
</div>

</div>
<div class="col" style="flex:0 0 260px;">
<div class="card">
<h3 style="margin-bottom:8px;">Why it matters</h3>
<p>A VO cache keyed by beat index desynced audio every time beats moved. Lock the lines, key the cache by <strong>text</strong>, and the churn stops.</p>
</div>
</div>
</div>

---

### Step 2 of 7

## Storyboard — 36 panels, batch-sheet method

<div class="row" style="margin-top:6px;">
<div class="col" style="flex:0 0 150px;">
<img src="./media/act1.jpg" class="frame" style="width:100%; margin-bottom:8px;" />
<p style="font-size:0.58em; color:var(--muted); text-align:center;">Act 1 — the wake-up</p>
</div>
<div class="col">

Built in **ChatGPT image gen**. The trick: generate a whole **sheet of 12 panels in one image**, not 12 separate ones. One render keeps the same face, room, and light across the sheet.

Three sheets of 12 = **36 panels**. Sheet 2 matches sheet 1, sheet 3 matches sheet 2.

<h4 style="margin-top:12px;">Three golden rules</h4>
<ul>
<li><strong>Continuity.</strong> Same man, same room. Lamp + clock + water camera-left, never move the bed.</li>
<li><strong>Every panel a different shot.</strong> Break human shots with inserts (just the foot, just the clock).</li>
<li><strong>No raccoon before SB021.</strong> The reveal has to be earned.</li>
</ul>

</div>
</div>

---

### Step 3 of 7

## Design boards — the continuity anchors

Seven locked reference images. These ride on **every** frame as conditioning, so nothing drifts. This is the actual secret.

<div class="row" style="margin-top:14px; gap:10px;">
  <div class="col" style="text-align:center;"><img src="./media/board-guy.png" class="frame" style="width:100%;"/><p style="font-size:0.56em; color:var(--muted); margin-top:5px;">The guy</p></div>
  <div class="col" style="text-align:center;"><img src="./media/board-raccoon.png" class="frame" style="width:100%;"/><p style="font-size:0.56em; color:var(--muted); margin-top:5px;">The raccoon</p></div>
  <div class="col" style="text-align:center;"><img src="./media/board-controlroom.png" class="frame" style="width:100%;"/><p style="font-size:0.56em; color:var(--muted); margin-top:5px;">Control room</p></div>
  <div class="col" style="text-align:center;"><img src="./media/board-nervecity.png" class="frame" style="width:100%;"/><p style="font-size:0.56em; color:var(--muted); margin-top:5px;">Nerve city</p></div>
  <div class="col" style="text-align:center;"><img src="./media/board-style.png" class="frame" style="width:100%;"/><p style="font-size:0.56em; color:var(--muted); margin-top:5px;">Style ref</p></div>
</div>

<p style="margin-top:16px;"><strong>Portrait-only.</strong> Feed the model a landscape reference and it forces a landscape output — three regens learned that the hard way.</p>

---

### Step 4 of 7

## Hero frames — one locked still per beat

<div class="row" style="margin-top:6px;">
<div class="col">

Each beat rendered as a native 9:16 still on **Gemini 2.5 Flash Image**, conditioned on the design boards. Picked because it does "same character, new shot" best.

Every prompt = the same locked blocks + the one thing that changes (the shot):

<ul>
<li><strong>Style block</strong> — clay look, fingerprints, 3am blue + amber.</li>
<li><strong>Continuity</strong> — lamp left, wife right, never move the bed.</li>
<li><strong>Negatives</strong> — no text, no glossy CGI, no Pixar polish.</li>
</ul>

<p style="margin-top:8px;">Swap models by editing one function. Prompts and batching stay put.</p>

</div>
<div class="col" style="flex:0 0 250px;">
<div class="row" style="gap:8px;">
<img src="./media/SB001.png" class="frame" style="width:48%;"/>
<img src="./media/SB017.png" class="frame" style="width:48%;"/>
</div>
<div class="row" style="gap:8px; margin-top:8px;">
<img src="./media/SB021.png" class="frame" style="width:48%;"/>
<img src="./media/SB028.png" class="frame" style="width:48%;"/>
</div>
<p style="font-size:0.58em; color:var(--muted); text-align:center; margin-top:6px;">wake-up · nerve city · raccoon · floor-is-lava</p>
</div>
</div>

---

### Step 5 of 7

## Animate — turn each still into motion

The shape is always: a **heavy start frame** (carries the whole look) + a **tiny motion prompt** (one verb, no camera move). One shot per clip, 2–4 seconds. Three ways to do it:

<div class="row" style="margin-top:14px;">
<div class="col card">
<span class="tag">Route A</span>
<h4>Higgsfield</h4>
<p>Copy and paste, no code. Drop the still as the start frame, paste the style block + an end-frame line, let it interpolate the motion. Full manual control.</p>
</div>
<div class="col card">
<span class="tag">Route B</span>
<h4>ByteDance / Seedance API</h4>
<p>Claude holds the key and drives it. Posts the job, polls, downloads, strips audio, assembles. Fully automated. ~135s and ~109k tokens per 5s clip.</p>
</div>
<div class="col card">
<span class="tag">Route C</span>
<h4>A Claude connector</h4>
<p>Only Canva generates images today, and it's for graphics, not film frames. The real "Claude makes it" path is Route B.</p>
</div>
</div>

<p style="margin-top:12px; color:var(--label); font-size:0.74em;">"Obvious claymation, not a real person" clears the model's realistic-human safety filter. AI video is dice — roll, check, roll again until usable.</p>

---

### Worked example · part 1

## The raccoon reveal — from prompt to still

<div class="row" style="margin-top:6px;">
<div class="col" style="flex:0 0 210px; text-align:center;">
<img src="./media/SB021.png" class="frame" style="width:100%;"/>
<p style="font-size:0.6em; color:var(--muted); margin-top:6px;">SB021.png — the hero still</p>
</div>
<div class="col">
<span class="steplabel">Step 1 — generate the still (Gemini, conditioned on the design boards)</span>
<div class="code" style="margin-top:8px;">
<span class="dim">[ locked style block ]</span> Stop-frame clay animation, handmade clay characters with visible fingerprints, warm practical lighting, dark blue shadows, amber practical lights, grounded suburban realism, deadpan comedy.
<span class="hi">THE RACCOON:</span> tiny clay utility worker, dark gray fur, scratched yellow hard hat, oversized utility belt, frantic, overwhelmed.
<span class="hi">SHOT:</span> Full raccoon reveal. A cramped control room inside the nervous system — consoles, gauges, a complaints board, amber light.
<span class="dim">Negative:</span> no text, no glossy CGI, no Pixar polish.
</div>
<p style="font-size:0.7em; color:var(--label); margin-top:10px;">That still is now the <strong>start frame</strong>. Next, it gets paste into Higgsfield to move. →</p>
</div>
</div>

---

### Worked example · part 2

## Paste into Higgsfield — make it move

<div class="row" style="margin-top:6px;">
<div class="col">
<span class="steplabel">Step 2 — start frame = the still · then paste this</span>
<div class="code" style="margin-top:8px;">
<span class="c-label">A · Style block (prepend every shot)</span>Native vertical 9:16, stop-frame clay animation, visible fingerprints, miniature practical sets, warm tungsten + 3am blue, 35mm film grain, amber practical lights, deadpan. THE RACCOON: dark gray fur, scratched yellow hard hat, oversized utility belt, overwhelmed. <span class="dim">Negative: no text, no glossy CGI, no Pixar polish, no neon.</span>
</div>
<div class="code" style="margin-top:10px;">
<span class="c-label">B · End-frame line (where the shot lands)</span><span class="hi">SB021-end</span> — Full raccoon reveal complete, yellow hard hat catching the amber light, utility belt swinging, overwhelmed mid-turn.
</div>
</div>
<div class="col" style="flex:0 0 200px;">
<div class="card">
<h3 style="margin-bottom:8px;">The move</h3>
<p>Drop <strong>SB021.png</strong> as the start frame. Paste <strong>A</strong>, then <strong>B</strong>. Higgsfield interpolates the gap — the raccoon turns and the hat catches the light.</p>
</div>
<p style="font-size:0.62em; color:var(--muted); margin-top:10px;">Full style block + every end-frame line live in the kit: <strong>prompts/MASTER-PROMPTS.md</strong> and <strong>03-VIDEO.md</strong>.</p>
</div>
</div>

---

### Step 6 of 7

## Assemble — VO, captions, export

<div class="row" style="margin-top:10px;">
<div class="col">

Clips go in order, the locked voiceover syncs on top, captions burn from that same VO, export 9:16.

<ul>
<li><strong>Animatic from stills first</strong>, get rhythm signed off, THEN one video pass. Stills lock structure cheaply.</li>
<li><strong>Salvage before re-roll.</strong> Trimming around an artifact costs nothing; re-generating costs tokens.</li>
<li>Sharp still + simple motion for static or detailed beats — Seedance softens detail.</li>
<li>Always export with <strong>+faststart</strong> and a new filename. Never overwrite an open file.</li>
</ul>

</div>
<div class="col" style="flex:0 0 230px;">
<div class="card">
<h3 style="margin-bottom:8px;">The proven recipe</h3>
<p>Heavy still + tiny motion prompt + portrait-only refs + "Aardman, not a real person" + a QA gate on every frame. One shot per clip.</p>
</div>
</div>
</div>

---

### Step 7 of 7

## Review — approve from a phone

<div class="row" style="margin-top:6px;">
<div class="col">

The current cut and the frames go on **one lean web page**. Open it on a phone, approve or send notes in one tap. No screen-share, no texting files.

<h4 style="margin-top:10px;">Rules that kept it working</h4>
<ul>
<li><strong>Keep it lean</strong> — one video, a few frames. An overloaded page got so heavy it loaded blank.</li>
<li><strong>Version the URL</strong> — a fresh path per cut so the phone never shows a stale version.</li>
<li><strong>No-cache headers</strong> — or the phone keeps serving the old cut.</li>
</ul>

</div>
<div class="col" style="flex:0 0 150px; text-align:center;">
<img src="./media/act2.jpg" class="frame" style="width:100%;"/>
<p style="font-size:0.58em; color:var(--muted); margin-top:6px;">Frames grouped by act so you scan continuity across a whole sheet</p>
</div>
</div>

---

<!-- _class: lead -->
<!-- _footer: '' -->

<div class="kicker">What the 33 versions taught us</div>

# Lessons learned

<div class="divider"></div>

33 cuts. 106 seconds of mush became 64 tight seconds.

The method: block a rough skeleton end to end, then layer pass after pass on top until the feel is right — the same way animation is built.

---

### Lessons learned

## The complaints that ate the most cycles

<table>
<tr><th>Complaint</th><th>Times</th><th>The fix that worked</th></tr>
<tr><td><strong>Blurry / low-res</strong></td><td><span class="num">6+</span></td><td>Start from genuinely sharp stills; sharp still + simple motion for static beats</td></tr>
<tr><td><strong>Shoes / barefoot</strong></td><td><span class="num">5</span></td><td>"Wearing shoes" + a footwear check on every clothed shot</td></tr>
<tr><td><strong>Video artifacts</strong></td><td><span class="num">4</span></td><td>Trim around the error before re-rolling</td></tr>
<tr><td><strong>Continuity breaks</strong></td><td><span class="num">4</span></td><td>Anchor every frame to a real established frame or board</td></tr>
<tr><td><strong>Anatomy errors</strong></td><td><span class="num">3</span></td><td>Extreme-simple framing; edit from a clean frame</td></tr>
<tr><td><strong>Stale cache</strong></td><td><span class="num">4</span></td><td>Versioned URLs + no-store headers</td></tr>
</table>

<p style="margin-top:14px;">Most re-do rounds were things a <strong>20-second QA check</strong> would have caught: identity, shoes, anatomy, aspect ratio, sharpness, continuity.</p>

---

### Lessons learned

## What actually moved the quality

<div class="row" style="margin-top:14px;">
<div class="col card">
<h4>Voice-first</h4>
<p>Lock the VO to the final script before touching visuals. Stopped the audio-mismatch churn cold.</p>
</div>
<div class="col card">
<h4>Stills, then one video pass</h4>
<p>Animatic from stills locks structure and rhythm cheaply. Spend video generation only where motion earns it.</p>
</div>
<div class="col card">
<h4>Salvage before re-roll</h4>
<p>A trim costs nothing. A re-roll costs tokens and time. Reach for the trim first.</p>
</div>
</div>

<div class="row" style="margin-top:14px;">
<div class="col card">
<h4>Beat the safety filter</h4>
<p>Heavy "obvious claymation, Aardman, not a real person" prompting clears the realistic-human flag.</p>
</div>
<div class="col card">
<h4>Lean, versioned review</h4>
<p>One video, a few frames, a fresh URL per cut. Feedback became one tap.</p>
</div>
<div class="col card">
<h4>References over luck</h4>
<p>Portrait-only design boards on every frame. Continuity inherited, not re-rolled.</p>
</div>
</div>

---

### The result

## From mush to tight

<div class="pill-row">
  <div class="pill"><strong>106s</strong> first rough</div>
  <span class="arr" style="color:var(--accent); font-size:1.4em;">→</span>
  <div class="pill"><strong>64s</strong> final cut</div>
  <div class="pill"><strong>33</strong> versions</div>
  <div class="pill"><strong>36</strong> panels</div>
  <div class="pill"><strong>14</strong> VO lines</div>
</div>

<div class="row" style="margin-top:24px;">
<div class="col" style="flex:0 0 180px; text-align:center;">
<img src="./media/SB032.png" class="frame" style="width:100%;"/>
<p style="font-size:0.6em; color:var(--muted); margin-top:6px;">The resigned close-up that ends it</p>
</div>
<div class="col">
<p style="font-size:0.95em; color:var(--body);">Every beat now carries a deliberate image, a deadpan rhythm, and a neuropathy-pointed ending. The raccoon does exactly one job — and does it badly, on purpose.</p>
<div class="card" style="margin-top:12px;">
<p style="font-style:italic;">"I used to be in charge of my feet. I ask them to knock it off. They won't. We just live here."</p>
</div>
</div>
</div>

---

<!-- _class: lead -->
<!-- _footer: '' -->

![bg brightness:0.2](./media/SB028.png)

<div class="kicker">Your turn</div>

# Start your own

<div class="divider"></div>

The full package — prompts, design boards, scripts, the web review page, and this deck — is yours to fork.

<div class="row" style="max-width:780px; margin-top:14px;">
<div class="col card">
<h4>What's in the kit</h4>
<p>7 setup + process docs · 36 frame prompts · the prompt bible · 4 generator scripts · 7 design boards · the review web UI · the final film.</p>
</div>
<div class="col card">
<h4>Bring your own keys</h4>
<p>Ships with <strong>no API keys</strong>. Copy <code>.env.example</code> to <code>.env</code>, add yours. <code>00-SETUP-KEYS.md</code> says where to get each one and what it costs.</p>
</div>
</div>

<p style="margin-top:18px; color:var(--label); font-size:0.74em;">Read order: 00-SETUP-KEYS → STUDY → 01-STORYBOARD → 02-IMAGES → 03-VIDEO → 04-CONNECTORS → 05-TOOLS-AND-UI</p>
