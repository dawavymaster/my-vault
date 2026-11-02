---
title: "Knit is archived - keep plain ModuleScripts"
tags: [tools, research, campaign-2026-10-25, luau, architecture, library]
date: 2026-10-25
---

# Knit is archived - keep plain ModuleScripts

Related: [Track C index](INDEX.md) · [Top 15 candidates](00%20Top%2015%20integration%20candidates.md) · [What not to add](00%20What%20we%20should%20NOT%20add.md) · [Prior tool expansion](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md)

## What it does
Knit was the most popular service/controller framework for Roblox. It is **archived (2024-07-31)**, and its README says "No Longer Maintained". The author's archival note explains that Luau types and Studio autocomplete made its design age. He names **no successor**. His advice is that plain ModuleScripts already provide services, and that "writing a shallow wrapper around RemoteEvents … is trivial". Validate incoming data at runtime.

## Source, version and date seen
| Source | Version / state | Date seen |
| --- | --- | --- |
| [Sleitnick/Knit](https://github.com/Sleitnick/Knit) | sleitnick/knit@1.7.0 (2024-02-04), archived 2024-07-31 | 2026-10-25 |
| [ARCHIVAL.md](https://github.com/Sleitnick/Knit/blob/main/ARCHIVAL.md) | statement | 2026-10-25 |

## Maintenance, license and cost
MIT and free. Archived.

## How it plugs into SMASH
SMASH today is a Studio-authored place of versioned scripts (for example `CombatAssist088`, `ClockSync150`; see [Code map](../../../08%20Scripting%20and%20APIs/SMASH%20Production/Code%20map.md)), with no Wally/Rojo package tree in production. Any library enters as a **vendored ModuleScript in a disposable place first**, never as a live rewrite.

1. **Decision to record:** SMASH should **not** adopt Knit or any successor framework.
2. **What already works:** the existing server-owned module pattern, `Combat.Action`, and the validated remotes described in [Remotes and events](../../../09%20Physics%20and%20Networking/SMASH%20Production/Remotes%20and%20events.md) already follow the recommended shape.
3. **Claude workflow:** the `roblox-dev:roblox-architecture` and `smash-luau` agents should cite this note whenever someone suggests "add a framework".

## Risks
Adopting an archived framework. A framework migration would also churn every system for no player-visible gain.

## Verdict
**skip** (record as an architectural decision).

## Destination witness (prove before adopting)
None needed. A review witness: `grep_scripts` for `Knit` returns zero hits in the live place.

Evidence level: primary pages were read on 2026-10-25 through web fetches by this research track (some via the Roblox store/economy APIs that feed listings). Nothing was installed, purchased, signed up for or run in Studio or Blender. Facts marked unverified were not confirmed at a primary source.
