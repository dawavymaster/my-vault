---
title: "AI UI Workflow Tips"
created: 2026-11-02
type: reference
status: reference
source: "Discord · millionaires club · #ui-design"
tags:
  - reference
  - ui
  - ai-workflow
  - discord
---

# AI UI Workflow Tips

> [!summary] TL;DR
> To avoid "AI slop" UI, feed Claude real references (professional UI/UX artists' portfolios, anime-game UIs) instead of generic prompts. Use subagents on a cheaper model for background work. There's also a reusable image-model prompt for game thumbnails.

## References beat prompts
- Find a game UI you like, look up its **UI/UX technical artist or motion designer**, and send their portfolio (ArtStation, Pinterest, Behance) to the model for inspiration. Source: [Diegetic UI](https://discord.com/channels/1553505173136081030/1556648346318536734), a complex *The Division*-style UI built by Claude.
- For clean, non-"stud vibrant" UI, **anime games** are a good source of high-quality UI references ([thread](https://discord.com/channels/1553505173136081030/1565996413295403038)).
- "Use references" was the top answer whenever someone asked how to make good UI.

## Pipeline examples
- **"Perfect +1" workflow** ([thread](https://discord.com/channels/1553505173136081030/1566747965383516262)): with one line ("conceptualize a fart incremental") it produced the whole UI plus icons. Icons came from image generation through the Codex CLI, and layouts went into Fig Tree (a Figma clone). The author says it's not released yet and needs more references.
- **Subagents:** in Claude Code, ask at the start of the project to use subagents on Sonnet 5.5 for background tasks, which saves usage compared with running everything on Opus.

## Thumbnail prompt (image model)
Source: [Thumbnail Prompt](https://discord.com/channels/1553505173136081030/1559916522774859886). Attach a reference thumbnail, then:

```text
Edit this image into a thumbnail for my Roblox game [Game name].
CHANGE: Replace the main object with [your game's main object],
change the text to "[your title]", use a classic Roblox avatar (not a real person),
make the colors match [your game's colors].
DO NOT CHANGE: the layout and camera angle, the bright high-contrast style.
Output a 16:9 thumbnail.
```

## Related
- [[References/Discord/UI-Design/UI-Packs-and-Resources]]
- [[References/Discord/VFX/Claude-VFX-Prompt-Workflow]]: the same "interview → spec → build" idea
