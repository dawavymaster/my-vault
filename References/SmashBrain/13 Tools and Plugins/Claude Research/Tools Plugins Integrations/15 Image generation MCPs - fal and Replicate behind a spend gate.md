---
title: "Image generation MCPs - fal and Replicate behind a spend gate"
tags: [tools, research, campaign-2026-10-25, mcp, ai, image]
date: 2026-10-25
---

# Image generation MCPs - fal and Replicate behind a spend gate

Related: [Track C index](INDEX.md) · [Top 15 candidates](00%20Top%2015%20integration%20candidates.md) · [What not to add](00%20What%20we%20should%20NOT%20add.md) · [Prior tool expansion](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md)

## What it does
Two official hosted MCPs give access to hundreds of image, video and audio models:
- **fal:** `https://mcp.fal.ai/mcp-relay` with 11 tools, including `search_models`, `get_pricing`, `run_model` and `submit_job`.
- **Replicate:** `mcp.replicate.com`, or `npx replicate-mcp` 0.9.0.

Stability AI has only a community MCP (tadasant, v0.2.0). Adobe Firefly has no MCP, and its IP indemnity applies to enterprise contracts only.

## Source, version and date seen
| Source | Version / state | Date seen |
| --- | --- | --- |
| [fal MCP docs](https://fal.ai/docs/mcp) | hosted | 2026-10-25 |
| [Replicate MCP](https://github.com/replicate/replicate-mcp) | npm replicate-mcp 0.9.0 (2025-06-09) | 2026-10-25 |

## Maintenance, license and cost
- Both MCPs are free; you pay per model run.
- fal states there is **no server-side approval gate**, so re-running bills again.

## How it plugs into SMASH
1. **Use case:** concept sheets and reference boards for new heroes or maps, flipbook *source* frames for VFX Forge (then hand-cleaned in Krita), and loading-art exploration.
2. **Not used for:** final UI. The owner wants Figma-designed UI in Theme089/Inked Steel, without the "AI look".
3. **Already connected:** the Figma MCP's `generate_image` and Roblox's `generate_texture`/`generate_material` cover part of this. Add fal only when a specific model is needed.

## Risks
- Uncontrolled spend.
- Copyrighted-character likeness.
- Text inside textures causing a moderation strike (memory).
- "AI look" UI that the owner has rejected.

## Verdict
**pilot** fal with a written per-session budget, or **skip** if the existing generators suffice.

## Destination witness (prove before adopting)
Call `get_pricing` before any run and log the cost. Generate one flipbook source sheet. Pass when the cleaned atlas works in Forge as a spatial, non-flat effect, and the spend matches the logged estimate.

Evidence level: primary pages were read on 2026-10-25 through web fetches by this research track (some via the Roblox store/economy APIs that feed listings). Nothing was installed, purchased, signed up for or run in Studio or Blender. Facts marked unverified were not confirmed at a primary source.
