---
title: "Meshy MCP for prop and blockout generation"
tags: [tools, research, campaign-2026-10-25, mcp, ai, 3d, modeling]
date: 2026-10-25
---

# Meshy MCP for prop and blockout generation

Related: [Track C index](INDEX.md) · [Top 15 candidates](00%20Top%2015%20integration%20candidates.md) · [What not to add](00%20What%20we%20should%20NOT%20add.md) · [Prior tool expansion](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md)

## What it does
Meshy's official MCP server exposes 28 tools:
- generation: text-to-3D, image-to-3D, multi-image-to-3D, refine;
- mesh work: remesh, retexture, rig, animate, text-to-motion;
- file work: convert, resize, UV unwrap;
- images: text-to-image, image-to-image;
- task management and balance checks.

## Source, version and date seen
| Source | Version / state | Date seen |
| --- | --- | --- |
| [meshy-dev/meshy-mcp-server](https://github.com/meshy-dev/meshy-mcp-server) | npm @meshy-ai/meshy-mcp-server 0.6.5 (2026-10-22) | 2026-10-25 |
| [Meshy pricing](https://www.meshy.ai/pricing) | Free / Pro $20 / Premium $40 / Ultra $100 / Studio | 2026-10-25 |

## Maintenance, license and cost
- **License:** MIT for the server. Officially maintained.
- **API access:** needs **Pro ($20/mo, 1,000 credits)** or higher. A meshy-7.1 generation costs 20–35 credits; rig costs 5; animate costs 3.
- **Asset licensing:** free-plan assets are **CC BY 4.0** (attribution required). Paid plans are private and customer-owned; confirm the exact tier wording in the terms.
- **Retention:** API assets are kept only **3 days**.

## How it plugs into SMASH
1. **Scope:** non-hero props and arena set-dressing only. Examples are crates, debris and lobby decor in [Metropolis Crossroads](../../../06%20Maps%20and%20Worlds/SMASH%20Maps/INDEX.md). Hero characters stay hand-modelled to reference, under the `smash-blender-reference` rules.
2. **Pipeline:** Meshy produces a GLB, which goes into Blender for retopology, scale and material check, then FBX into Studio. Follow [Reference-first creation](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md).
3. **Alternative:** blender-mcp's `generate_3d` already reaches Meshy and others, so a separate MCP is needed only for remesh/retexture/UV tools.

## Risks
- **Cost:** credits are spent per call, and repeat calls bill again.
- **Licensing:** free-tier output requires attribution.
- **Quality and moderation:** AI meshes often have messy topology and baked lighting. Generated textures still pass Roblox moderation; never allow text in textures.

## Verdict
**pilot** (owner must choose to pay). Do not adopt for heroes.

## Destination witness (prove before adopting)
1. Generate one debris prop.
2. Retopologize it to under 2k triangles in Blender.
3. Import it into a disposable place.
4. Pass when it reads correctly at gameplay distance beside approved assets, passes moderation, and its license tier is recorded in the asset ledger.

Evidence level: primary pages were read on 2026-10-25 through web fetches by this research track (some via the Roblox store/economy APIs that feed listings). Nothing was installed, purchased, signed up for or run in Studio or Blender. Facts marked unverified were not confirmed at a primary source.
