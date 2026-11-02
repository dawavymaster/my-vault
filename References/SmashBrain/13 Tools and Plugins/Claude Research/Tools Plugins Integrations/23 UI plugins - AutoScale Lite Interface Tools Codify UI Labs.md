---
title: "UI plugins - AutoScale Lite Interface Tools Codify UI Labs"
tags: [tools, research, campaign-2026-10-25, plugin, ui, studio]
date: 2026-10-25
---

# UI plugins - AutoScale Lite Interface Tools Codify UI Labs

Related: [Track C index](INDEX.md) · [Top 15 candidates](00%20Top%2015%20integration%20candidates.md) · [What not to add](00%20What%20we%20should%20NOT%20add.md) · [Prior tool expansion](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md)

## What it does
- **AutoScale Lite** (ZacBytes, free): converts UI between Scale and Offset and adds aspect-ratio constraints.
- **Interface Tools** (fivefactor, $4.99): all-in-one UI and UX helpers.
- **Codify** (cxmeels, $12.99): turns selected instances into Luau, React, Fusion, Vide or TSX code. It needs HTTP permission and optionally script injection.
- **UI Labs** (PepeElToro41, GPL-3.0): a storybook that previews UI components in isolation.
- **Hoarcekat** (Kampfkarren): an older, minimal storybook.

## Source, version and date seen
| Source | Version / state | Date seen |
| --- | --- | --- |
| [AutoScale Lite (1496745047)](https://create.roblox.com/store/asset/1496745047) | updated 2026-10-13 | 2026-10-25 |
| [Interface Tools (4500377880)](https://create.roblox.com/store/asset/4500377880) | updated 2026-04-13 | 2026-10-25 |
| [Codify (4749111907)](https://create.roblox.com/store/asset/4749111907) | updated 2026-08-05 | 2026-10-25 |
| [UI Labs (14293316215)](https://create.roblox.com/store/asset/14293316215) | updated 2026-08-13 | 2026-10-25 |
| [UI Labs source](https://github.com/PepeElToro41/ui-labs) | GPL-3.0 | 2026-10-25 |
| [Hoarcekat](https://github.com/Kampfkarren/hoarcekat) | store updated 2025-11-22 | 2026-10-25 |

## Maintenance, license and cost
- Mix of free and paid.
- Clone warning: free and paid "Pro+" copies of Interface Tools, AutoScale, Codify and UI Labs exist from other accounts.

## How it plugs into SMASH
1. **AutoScale Lite:** the cheapest fix for UI that breaks on phones. Run it on HUD frames after Figma handoff, then verify on the device emulator.
2. **UI Labs:** relevant only if SMASH UI becomes code-built components (Fusion or Vide, see [note 35](35%20UI%20frameworks%20-%20Fusion%20Vide%20react-lua%20and%20Charm.md)). Stories let Claude and the owner review every state: cooldown, stunned, VIP and so on.
3. **Codify:** Claude can already emit instance code through `create_ui_tree` and `execute_luau`, so skip it.
4. **Design route:** UI design still starts in Figma with the Theme089/Inked Steel language, avoiding the "AI look" borders the owner banned.

## Risks
- Codify's HTTP and script-injection permissions.
- Paid clones.
- AutoScale can distort pixel-art borders, so verify visually.

## Verdict
**adopt-candidate** AutoScale Lite. **pilot** UI Labs (only with code UI). **skip** Codify and Interface Tools.

## Destination witness (prove before adopting)
Run AutoScale on a disposable copy of the HUD. Pass when screen captures at 1920×1080, 1280×720 and a phone emulator size show no clipping or overlap, and the art matches the Figma frame.

Evidence level: primary pages were read on 2026-10-25 through web fetches by this research track (some via the Roblox store/economy APIs that feed listings). Nothing was installed, purchased, signed up for or run in Studio or Blender. Facts marked unverified were not confirmed at a primary source.
