---
title: "UI frameworks - Fusion Vide react-lua and Charm"
tags: [tools, research, campaign-2026-10-25, luau, ui, library]
date: 2026-10-25
---

# UI frameworks - Fusion Vide react-lua and Charm

Related: [Track C index](INDEX.md) · [Top 15 candidates](00%20Top%2015%20integration%20candidates.md) · [What not to add](00%20What%20we%20should%20NOT%20add.md) · [Prior tool expansion](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md)

## What it does
Declarative UI frameworks, which build UI as code and react to state:
- **Fusion** (dphfox): v0.3, 2024-08-30. Wally `elttob/fusion@0.3.0`; 0.4 is in development.
- **Vide** (centau): 0.4.1, very active.
- **react-lua** (jsdotlua): `jsdotlua/react@17.2.1`, 2024-12-04.

**Charm** (littensy, 0.11.1, 2026-10-01) is atomic state management that works with any of them.

## Source, version and date seen
| Source | Version / state | Date seen |
| --- | --- | --- |
| [Fusion](https://github.com/dphfox/Fusion) | v0.3 (2024-08-30) | 2026-10-25 |
| [Vide](https://github.com/centau/vide) | centau/vide@0.4.1 | 2026-10-25 |
| [react-lua](https://github.com/jsdotlua/react-lua) | jsdotlua/react@17.2.1 (2024-12-04) | 2026-10-25 |
| [Charm](https://github.com/littensy/charm) | littensy/charm@0.11.1 (2026-10-01) | 2026-10-25 |

## Maintenance, license and cost
All MIT and free. Charm is still 0.x and Fusion's 0.2-to-0.3 upgrade was breaking, so expect breaking changes.

## How it plugs into SMASH
SMASH today is a Studio-authored place of versioned scripts (for example `CombatAssist088`, `ClockSync150`; see [Code map](../../../08%20Scripting%20and%20APIs/SMASH%20Production/Code%20map.md)), with no Wally/Rojo package tree in production. Any library enters as a **vendored ModuleScript in a disposable place first**, never as a live rewrite. SMASH UI is instance-built from Figma handoffs ([Menus and UI](../../../11%20UI%20and%20UX/SMASH%20Production/Menus%20and%20UI.md)).

1. **No migration** of existing UI.
2. **Use only if** a new complex screen (for example a hero-select grid with skins and states) becomes a maintenance pain. Then pilot **Vide**, which is small, active and signal-based, plus UI Labs stories ([note 23](23%20UI%20plugins%20-%20AutoScale%20Lite%20Interface%20Tools%20Codify%20UI%20Labs.md)).
3. **Figma stays the design source.** The framework only renders it.

## Risks
- Framework churn.
- 0.x APIs.
- Two UI paradigms in one game.

## Verdict
**skip** now; **pilot** Vide only on a new complex screen.

## Destination witness (prove before adopting)
Rebuild one existing small panel in Vide in a disposable place. Pass when a pixel-diff overlay against the Figma frame is at least as close as the current panel, and all states render in a UI Labs story.

Evidence level: primary pages were read on 2026-10-25 through web fetches by this research track (some via the Roblox store/economy APIs that feed listings). Nothing was installed, purchased, signed up for or run in Studio or Blender. Facts marked unverified were not confirmed at a primary source.
