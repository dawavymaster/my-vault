---
title: "Nevermore npm packages - reference library not a dependency"
tags: [tools, research, campaign-2026-10-25, luau, library]
date: 2026-10-25
---

# Nevermore npm packages - reference library not a dependency

Related: [Track C index](INDEX.md) · [Top 15 candidates](00%20Top%2015%20integration%20candidates.md) · [What not to add](00%20What%20we%20should%20NOT%20add.md) · [Prior tool expansion](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md)

## What it does
Quenty's **NevermoreEngine** is a monorepo of about 278 packages published on npm under `@quenty/*`. They cover camera, ragdoll, input, cooldowns, signals, UI and more, and are synced into Studio with Rojo. The repo was very active, with a push on 2026-10-25.

## Source, version and date seen
| Source | Version / state | Date seen |
| --- | --- | --- |
| [NevermoreEngine](https://github.com/Quenty/NevermoreEngine) | @quenty/loader@10.11.3 and siblings | 2026-10-25 |

## Maintenance, license and cost
MIT and free. Needs npm plus Rojo, and pulls in a large dependency graph.

## How it plugs into SMASH
SMASH today is a Studio-authored place of versioned scripts (for example `CombatAssist088`, `ClockSync150`; see [Code map](../../../08%20Scripting%20and%20APIs/SMASH%20Production/Code%20map.md)), with no Wally/Rojo package tree in production. Any library enters as a **vendored ModuleScript in a disposable place first**, never as a live rewrite.

1. **Use as a reading library.** When designing camera shake, cooldown or input buffering, have Claude read the corresponding `@quenty` source for edge cases (for example camera stack priorities), then write a small original module.
2. **Don't add the dependency tree** to a Studio-authored place.

## Risks
Large transitive dependency tree. A build-pipeline change.

## Verdict
**skip** as a dependency. Use it as a reference.

## Destination witness (prove before adopting)
None needed. When used as a reference, cite the package version and file in the design note.

Evidence level: primary pages were read on 2026-10-25 through web fetches by this research track (some via the Roblox store/economy APIs that feed listings). Nothing was installed, purchased, signed up for or run in Studio or Blender. Facts marked unverified were not confirmed at a primary source.
