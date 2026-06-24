# 04 — Which Connectors in Claude Can Generate Images

Straight answer, because this is the part people get wrong.

## Connectors currently wired into Claude (this account)

Airtable · Canva · Gmail · Google Ads · Google Calendar · Google Drive · Pipeboard (Meta Ads) · Slack.

Of those, **only one can produce an image: Canva.**

## What Canva can and can't do

Canva's `generate-design` makes finished, branded **graphics and layouts**: posters, social posts, flyers, logos, infographics, thumbnails, cards, presentations, docs. You give it a text query and a design type, it returns design candidates, you pick one, it lands in your Canva account. It can also pull in your brand kit.

What it is **not**: a freeform image model. It won't render a clay-animation film frame of a tired man grabbing his foot at 3am. It's built to lay out designs, not to generate a photographic or cinematic scene. So for the raccoon film it's the wrong tool, even though it's technically the only image-making connector.

Use Canva when you want a graphic with text and brand styling. Don't use it when you want a film frame.

## So how were the raccoon images actually made?

None of it went through a Claude connector. The generation happened through **API keys and copy-paste**:

| Step | Tool | How it was reached |
|---|---|---|
| Storyboard panels | ChatGPT image gen | Copy-paste in the browser |
| Hero frames (stills) | Gemini 2.5 Flash Image | Direct API key (`GEMINI_API_KEY`) in a script |
| Video clips | Seedance (ByteDance) | Direct API key (Ark / BytePlus) in a script |
| Animation (manual) | Higgsfield | Copy-paste in the browser |

That's the honest map. "Claude generated the video" really means "Claude held the API key and ran the generation loop for you" — which is Route B in `03-VIDEO.md`, not a connector.

## If you want a fully-in-Claude experience

You have two real options today:

1. **Let Claude drive an external model via its API key** (Route B). Claude posts the job, polls, downloads, assembles. This is the closest thing to "Claude makes the video," and it's what produced the clips here.
2. **Use the Canva connector** for the cases where a designed graphic is actually what you want (a title card, an end card, a thumbnail for the film).

There is no Gemini, ChatGPT, Seedance, Veo, or Higgsfield *connector* installed. They're all reached by key or by hand. If one of those ships an MCP connector later, it would slot in as a new option without changing the rest of this pipeline.
