---
title: "Promise and t - async cancellation and remote validation"
tags: [tools, research, campaign-2026-10-25, luau, library, security]
date: 2026-10-25
---

# Promise and t - async cancellation and remote validation

Related: [Track C index](INDEX.md) · [Top 15 candidates](00%20Top%2015%20integration%20candidates.md) · [What not to add](00%20What%20we%20should%20NOT%20add.md) · [Prior tool expansion](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md)

## What it does
- **Promise** (evaera) gives JavaScript-style promises with cancellation, useful for "wait for animation marker, else time out".
- **t** (osyrisrblx) is a runtime type checker, commonly used to validate data arriving over remotes.

## Source, version and date seen
| Source | Version / state | Date seen |
| --- | --- | --- |
| [evaera/roblox-lua-promise](https://github.com/evaera/roblox-lua-promise) | evaera/promise@4.0.0 (2022-03-03) | 2026-10-25 |
| [osyrisrblx/t](https://github.com/osyrisrblx/t) | osyrisrblx/t@3.1.1; push 2025-03-11 | 2026-10-25 |

## Maintenance, license and cost
Both MIT and free. Both are stable, with infrequent releases.

## How it plugs into SMASH
SMASH today is a Studio-authored place of versioned scripts (for example `CombatAssist088`, `ClockSync150`; see [Code map](../../../08%20Scripting%20and%20APIs/SMASH%20Production/Code%20map.md)), with no Wally/Rojo package tree in production. Any library enters as a **vendored ModuleScript in a disposable place first**, never as a live rewrite.

1. **t:** SMASH's code map shows server-validated intents. Replacing hand-written checks with `t` schemas would make the remote contract readable to the `smash-security` agent. Pilot it on **one** new remote only.
2. **Promise:** cutscene sequencing (waiting on Eclipse markers, Forge Finished handles and camera handback) is where cancellation bugs appear. Promise's cancel semantics prevent orphaned threads after a player dies mid-ultimate. Evaluate it against plain `task.cancel` first, since that may be enough.

## Risks
- Promise's cancellation semantics are subtle and can swallow errors.
- t only checks types, not ranges or permissions.

## Verdict
**pilot** t on one new remote. **skip** Promise unless `task.cancel` proves insufficient.

## Destination witness (prove before adopting)
Fire malformed payloads (wrong type, NaN, huge strings) at a t-guarded test remote. Pass when every one is rejected server-side, logged, and causes no error spam.

Evidence level: primary pages were read on 2026-10-25 through web fetches by this research track (some via the Roblox store/economy APIs that feed listings). Nothing was installed, purchased, signed up for or run in Studio or Blender. Facts marked unverified were not confirmed at a primary source.
