# The Making-Of Presentation

A step-by-step deck on how the raccoon video got made. It opens with the final film, walks the seven-step process, covers the lessons learned, and ends with how to start your own.

## Three files, pick by use

| File | Use it to | Notes |
|---|---|---|
| `raccoon-making-of.html` | **Show it.** Open in any browser, present full-screen. | The final film **plays inline** on slide 2. Keep the `media/` folder next to it. |
| `raccoon-making-of.pdf` | **Give it.** Email, print, drop in a deck folder. | Static. The video slide shows a poster frame, not playback. |
| `raccoon-making-of.md` | **Edit it.** The source. | Marp markdown. Re-export after changes (below). |

## Show it (presenter)

Open `raccoon-making-of.html` in Chrome, press `F` for full-screen, arrow keys to move. On slide 2, click the play button to run the film. The `media/` folder must travel with the HTML.

## Re-export after edits

```bash
# from this folder
npx @marp-team/marp-cli@latest raccoon-making-of.md --html --allow-local-files -o raccoon-making-of.html
npx @marp-team/marp-cli@latest raccoon-making-of.md --pdf  --allow-local-files -o raccoon-making-of.pdf
```

## What's in `media/`

The final film, the hero frames used in the deck, the seven design boards, and the three act contact sheets. All referenced by relative path, so the folder is self-contained — zip `presentation/` and it travels whole.
