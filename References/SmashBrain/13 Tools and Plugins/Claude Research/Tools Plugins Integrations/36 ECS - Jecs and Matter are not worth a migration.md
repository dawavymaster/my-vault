---
title: "ECS - Jecs and Matter are not worth a migration"
tags: [tools, research, campaign-2026-10-25, luau, architecture, library]
date: 2026-10-25
---

# ECS - Jecs and Matter are not worth a migration

Related: [Track C index](INDEX.md) · [Top 15 candidates](00%20Top%2015%20integration%20candidates.md) · [What not to add](00%20What%20we%20should%20NOT%20add.md) · [Prior tool expansion](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md)

## What it does
- **Jecs** (Ukendio, v0.11.0, 2026-03-10) is a fast archetype entity component system (ECS). 0.11 made structural changes in `on_remove` a hard error.
- **Matter** (matter-ecs, 0.8.5, 2024-12) is the older ECS, now with slower development.

## Source, version and date seen
| Source | Version / state | Date seen |
| --- | --- | --- |
| [Ukendio/jecs](https://github.com/Ukendio/jecs) | ukendio/jecs@0.11.0 (2026-03-10) | 2026-10-25 |
| [matter-ecs/matter](https://github.com/matter-ecs/matter) | 0.8.5 (2024-12-09) | 2026-10-25 |

## Maintenance, license and cost
Both MIT and free. Jecs is very active.

## How it plugs into SMASH
SMASH today is a Studio-authored place of versioned scripts (for example `CombatAssist088`, `ClockSync150`; see [Code map](../../../08%20Scripting%20and%20APIs/SMASH%20Production/Code%20map.md)), with no Wally/Rojo package tree in production. Any library enters as a **vendored ModuleScript in a disposable place first**, never as a live rewrite. ECS pays off with thousands of similar entities (projectiles, debris, crowds). SMASH has tens of fighters plus destruction chunks.

1. **Possible future use:** [Destruction](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Destruction.md) chunk simulation or Zombies survival hordes, if profiling shows per-object script overhead.
2. **Otherwise** stay with the current modules.

## Risks
Paradigm migration cost. Jecs 0.x breaking changes.

## Verdict
**skip** (revisit only for measured many-entity bottlenecks).

## Destination witness (prove before adopting)
Only if triggered: simulate 2,000 debris chunks in a disposable place with the current code and then with Jecs. Pass when there is a matched-capture frame-time improvement.

Evidence level: primary pages were read on 2026-10-25 through web fetches by this research track (some via the Roblox store/economy APIs that feed listings). Nothing was installed, purchased, signed up for or run in Studio or Blender. Facts marked unverified were not confirmed at a primary source.
