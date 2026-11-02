---
title: "Cmdr and Iris - debug console and immediate-mode debug UI"
tags: [tools, research, campaign-2026-10-25, luau, debug, library, qa]
date: 2026-10-25
---

# Cmdr and Iris - debug console and immediate-mode debug UI

Related: [Track C index](INDEX.md) · [Top 15 candidates](00%20Top%2015%20integration%20candidates.md) · [What not to add](00%20What%20we%20should%20NOT%20add.md) · [Prior tool expansion](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md)

## What it does
- **Cmdr** (evaera, v1.13.1, 2026-09-30) is an extensible admin and debug command console, with typed arguments and permission hooks.
- **Iris** (SirMallard, v2.5.1, 2026-03-27) is a Dear-ImGui-style immediate-mode debug UI for live value inspection and sliders. The canonical repo is SirMallard/Iris; Michael-48/Iris is a 0-star fork.

## Source, version and date seen
| Source | Version / state | Date seen |
| --- | --- | --- |
| [evaera/Cmdr](https://github.com/evaera/Cmdr) | evaera/cmdr@1.13.1 (2026-09-30) | 2026-10-25 |
| [SirMallard/Iris](https://github.com/SirMallard/Iris) | sirmallard/iris@2.5.1 (2026-03-27) | 2026-10-25 |

## Maintenance, license and cost
Both MIT, free and actively maintained.

## How it plugs into SMASH
SMASH today is a Studio-authored place of versioned scripts (for example `CombatAssist088`, `ClockSync150`; see [Code map](../../../08%20Scripting%20and%20APIs/SMASH%20Production/Code%20map.md)), with no Wally/Rojo package tree in production. Any library enters as a **vendored ModuleScript in a disposable place first**, never as a live rewrite.

1. **Iris:** a Studio-only tuning panel (never shipped to players) for combat feel. Use sliders for hitstop duration, knockback, camera shake and Forge emit counts, with values printed for the owner to approve. This turns "make it feel better" into recorded numbers in the hero note.
2. **Cmdr:** SMASH already has owner admin tools (`Admin134`), so Cmdr would duplicate them. Skip it unless admin tools are being rebuilt.
3. **Guard:** wrap Iris in `if RunService:IsStudio()`.

## Risks
- Shipping a debug UI to players.
- Admin command abuse; keep server authority.

## Verdict
**pilot** Iris (Studio-only). **skip** Cmdr.

## Destination witness (prove before adopting)
Build an Iris panel for one hero's M1 hitstop in a disposable place. Pass when slider changes apply live in a playtest, the chosen value is recorded, and the panel does not exist in a non-Studio test.

Evidence level: primary pages were read on 2026-10-25 through web fetches by this research track (some via the Roblox store/economy APIs that feed listings). Nothing was installed, purchased, signed up for or run in Studio or Blender. Facts marked unverified were not confirmed at a primary source.
