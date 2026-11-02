---
title: "Figma-to-Roblox importers - RoImport and alternatives"
tags: [tools, research, campaign-2026-10-25, plugin, ui, figma]
date: 2026-10-25
---

# Figma-to-Roblox importers - RoImport and alternatives

Related: [Track C index](INDEX.md) · [Top 15 candidates](00%20Top%2015%20integration%20candidates.md) · [What not to add](00%20What%20we%20should%20NOT%20add.md) · [Prior tool expansion](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md)

## What it does
There is no official Figma-to-Roblox importer. Community options:
- **RoImport** (Stux group): updated 2026-10-16, has a DevForum thread.
- **Figma Importer Assistant** (iGottic): updated 2026-07-02.
- **Figma to Roblox** (Rawblocky): updated 2025-11-12.

Many 2026 uploads with 0 votes also exist (Orbit, FigBridge, Pixel Perfect at $7.99 and others).

## Source, version and date seen
| Source | Version / state | Date seen |
| --- | --- | --- |
| [RoImport (117468887465055)](https://create.roblox.com/store/asset/117468887465055) | updated 2026-10-16 | 2026-10-25 |
| [RoImport thread](https://devforum.roblox.com/t/4731967) | DevForum | 2026-10-25 |
| [Figma Importer Assistant (17426771250)](https://create.roblox.com/store/asset/17426771250) | updated 2026-07-02 | 2026-10-25 |
| [Figma to Roblox (10801502587)](https://create.roblox.com/store/asset/10801502587) | updated 2025-11-12 | 2026-10-25 |

## Maintenance, license and cost
- All free and community-made.
- They likely need HTTP access or a companion Figma plugin; this is unverified.

## How it plugs into SMASH
1. **Current route:** Figma MCP `get_design_context` and `get_screenshot`, then Claude builds the instance tree with `create_ui_tree`. Claude reads Figma directly, so an importer adds a second transform layer.
2. **Pilot only if** that route misplaces elements repeatedly. Compare RoImport output against the Claude-built tree for one frame.

## Risks
- These importers send design data through third-party code.
- Unvetted plugins with HTTP permission.
- Unknown authors.

## Verdict
**skip** (existing Figma MCP route covers it). Pilot RoImport only on documented failures.

## Destination witness (prove before adopting)
Import the same Figma frame both ways into a disposable place. Pass when the importer's result is closer to the Figma screenshot, by pixel-diff overlay, than Claude's tree.

Evidence level: primary pages were read on 2026-10-25 through web fetches by this research track (some via the Roblox store/economy APIs that feed listings). Nothing was installed, purchased, signed up for or run in Studio or Blender. Facts marked unverified were not confirmed at a primary source.
