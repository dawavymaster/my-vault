---
title: "AI 3D generation via blender-mcp - Rodin Tripo Hunyuan licence matrix"
tags: [tools, research, campaign-2026-10-25, ai, 3d, licensing, blender]
date: 2026-10-25
---

# AI 3D generation via blender-mcp - Rodin Tripo Hunyuan licence matrix

Related: [Track C index](INDEX.md) · [Top 15 candidates](00%20Top%2015%20integration%20candidates.md) · [What not to add](00%20What%20we%20should%20NOT%20add.md) · [Prior tool expansion](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md)

## What it does
blender-mcp's `generate_3d` can route to Tripo, Hunyuan3D, Hyper3D Rodin or Meshy. This note compares their licensing and cost, so that any generated asset shipped in SMASH is legal.

## Source, version and date seen
| Source | Version / state | Date seen |
| --- | --- | --- |
| [Hyper3D Rodin pricing](https://hyper3d.ai/pricing) | Free / Creator $30 / Business $120 | 2026-10-25 |
| [Tripo MCP](https://github.com/VAST-AI-Research/tripo-mcp) | PyPI tripo-mcp 0.1.2 (2025-04-12), alpha | 2026-10-25 |
| [Hunyuan3D-2.1](https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1) | 2.1 (paper 2025-06-18), tencent-hunyuan-community licence | 2026-10-25 |
| [blender-mcp](https://github.com/ahujasid/blender-mcp) | 2.0.0 | 2026-10-25 |

## Maintenance, license and cost
| Generator | Cost | Commercial-use notes |
| --- | --- | --- |
| Hyper3D Rodin | Free: 10 private assets. Creator: $30/mo, about 60 models, "any use", no API. Business: $120/mo for the API | Free-tier commercial rights not stated |
| Tripo | Credits, about $0.01 each per an older official blog (unverified) | Its MCP is alpha and Blender-only |
| Hunyuan3D 2.1 | Open weights | Licence **excludes the EU, UK and South Korea**. Separate licence needed above 1M MAU. Outputs may not train other models. Machine-generated content must be labelled publicly |
| Meshy | See [note 09](09%20Meshy%20MCP%20for%20prop%20and%20blockout%20generation.md) | CC BY on the free plan |

## How it plugs into SMASH
1. **Asset ledger:** add an "AI provenance" column (generator, plan, date, licence) to the asset records before any generated mesh enters the game.
2. **Default to Rodin Creator or Meshy paid** if the owner chooses to pay. Avoid Hunyuan for anything shipped, because Roblox players include EU and UK users.
3. **Keys:** keep generation keys in env vars, never in the vault.

## Risks
- Licence breach.
- Credit spend without a gate: blender-mcp does not ask before billing.
- Generated content may resemble copyrighted characters, which is an IP risk for a game built on licensed-looking heroes.

## Verdict
**pilot** only for props, with the ledger. **skip** Hunyuan for shipped assets.

## Destination witness (prove before adopting)
Generate one prop with the chosen paid generator. Pass when the ledger row exists, the plan's licence text is saved next to it, and the mesh passes the same Blender-to-Studio witness as [note 09](09%20Meshy%20MCP%20for%20prop%20and%20blockout%20generation.md).

Evidence level: primary pages were read on 2026-10-25 through web fetches by this research track (some via the Roblox store/economy APIs that feed listings). Nothing was installed, purchased, signed up for or run in Studio or Blender. Facts marked unverified were not confirmed at a primary source.
