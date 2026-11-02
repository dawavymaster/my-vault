---
title: "MCP servers beyond track C - decisions"
tags: [tools, mcp, servers, evaluation, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# MCP servers beyond track C: decisions

## Purpose
Look at MCP servers that track C didn't cover, found by following the awesome-mcp-servers README and the official MCP registry. Give each one a verdict for SMASH that respects the owner's rules: no installs without approval, no paid generation by default, and supply-chain caution.

## Candidates
| Server | What it does (README) | Verdict | Why |
| --- | --- | --- | --- |
| **WEPPY Roblox AI Toolkit** (`hope1026/weppy-roblox-mcp`, npm `@weppy/roblox-mcp@latest`) | a Studio plugin plus MCP: scripts, instances, terrain, lighting, assets; up to 5 Studio windows; Open Cloud image upload; a dashboard; automated playtests | **skip** | duplicates the built-in Studio MCP, which already has `studio_id` multi-instance routing. Its installer is `irm ... \| iex` (remote code), it installs a Studio plugin and an agent plugin, and it uses `@latest`. More plugins mean more risk ([C26 plugin trust](../Tools%20Plugins%20Integrations/26%20Plugin%20trust%20-%20paid%20clones%20and%20fake%20anti-backdoor%20scanners.md)) |
| **media-mcp-server** (`Adityaaery20/media-mcp`, `uvx media-mcp-server`) | resize, convert, compress, crop, filter, metadata; video through ffmpeg | **skip** | Pillow already does all of this here, with tested scripts ([56](56%20PIL%20clothing%20template%20validator%20and%20seam%20report.md) to [59](59%20Capture%20change%20detection%20and%20contact%20sheets.md)). ffmpeg isn't installed |
| **loudcheck** (`chaoz23/loudcheck`, CLI and MCP) | gives a loudness verdict against EBU R128 or ATSC A/85 from ffmpeg measurements, with a gain fix | **pilot later** | useful for consistent SFX and voice levels, but needs ffmpeg 5 or newer, and broadcast targets aren't game targets ([62](62%20Audio%20loudness%20check%20recipe.md)) |
| **aseprite-mcp** (`diivi/aseprite-mcp`, Python) | 123 tools driving Aseprite for pixel art and animated sprites | **skip** | SMASH isn't pixel art. Aseprite is a paid app that isn't installed. Flipbook frames come from Figma or Blender |
| **Playwright MCP** (`microsoft/playwright-mcp`, `npx @playwright/mcp@latest`) | browser automation through accessibility snapshots; `--headless`, `--caps vision,pdf`, screenshots | **skip** | this session already has the built-in browser pane and Claude in Chrome. Web tools don't test native Roblox (prior expansion correction) |
| **Ludo, SpriteCook, Retro Diffusion, PixelEngine, GenSprite** (registry `ai.*` entries) | AI game-asset generation (sprites, 3D, SFX, music) | **skip** | paid generation and licence questions ([C10](../Tools%20Plugins%20Integrations/10%20AI%203D%20generation%20via%20blender-mcp%20-%20Rodin%20Tripo%20Hunyuan%20licence%20matrix.md), [C15](../Tools%20Plugins%20Integrations/15%20Image%20generation%20MCPs%20-%20fal%20and%20Replicate%20behind%20a%20spend%20gate.md)). Owner taste requires authored art |
| **ui-color-palette plugin servers** (already configured: framer, figma-desktop, penpot, sketch, gitlab, github) | palette generation, WCAG and APCA audits, token export | **use what connects** | figma-desktop and sketch failed with ECONNREFUSED. Penpot and gitlab have invalid config. The core `ui-color-palette` tools (extract dominant colours, harmony, audit) are exposed and fit rarity-colour sampling ([53](53%20Figma%20components%20variants%20and%20variables%20for%20Theme089.md)) |

## Decision rule (carried from track C, sharpened)
Add an MCP server only if all of these hold:
1. It does something no connected tool or local script already does.
2. It is pinned to a version, not `@latest`.
3. Its install doesn't run remote scripts or add Studio plugins without owner review.
4. It passes a destination witness: one small task with a checked artifact.

## Applying it to SMASH
Nothing above is installed. The useful outcome is a **negative list**. When a helper suggests one of these, point it here.

## Failure checklist
- Adding a second Studio MCP. Three are already exposed.
- An image MCP for jobs Pillow handles.
- Generators that create licence debt.
- `@latest` servers.
- Mistaking web automation for Roblox testing.

## Sources
- [awesome-mcp-servers README](https://github.com/punkpeye/awesome-mcp-servers) (raw, 1.6 MB), grepped 2026-10-25 for roblox, blender, figma, aseprite, ffmpeg and similar terms. **Community list: leads.**
- READMEs read raw on 2026-10-25: weppy-roblox-mcp, media-mcp, loudcheck, aseprite-mcp and microsoft/playwright-mcp.
- [Official MCP registry API](https://registry.modelcontextprotocol.io/v0/servers): 6,000 entries across 60 pages listed and filtered (the listing stopped at the page cap, so coverage is partial).
- Session connection notices (palette server failures).

## Evidence limits
No server was installed or run. The registry scan was partial, and READMEs are self-descriptions.

## Next exercise
None. Revisit if a real gap appears, for example an audio loudness need once SFX production starts.

Related: [Track P index](INDEX.md) · [C49 MCP hygiene](../Tools%20Plugins%20Integrations/49%20MCP%20hygiene%20-%20registry%20lag%20and%20reference%20servers%20we%20already%20have.md) · [C00 what not to add](../Tools%20Plugins%20Integrations/00%20What%20we%20should%20NOT%20add.md) · [63 browsing within budget](63%20Browsing%20MCP%20registry%20and%20awesome%20lists%20within%20budget.md)
