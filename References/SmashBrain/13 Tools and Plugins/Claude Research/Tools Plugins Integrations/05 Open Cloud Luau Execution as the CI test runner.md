---
title: "Open Cloud Luau Execution as the CI test runner"
tags: [tools, research, campaign-2026-10-25, open-cloud, ci, testing, roblox]
date: 2026-10-25
---

# Open Cloud Luau Execution as the CI test runner

Related: [Track C index](INDEX.md) · [Top 15 candidates](00%20Top%2015%20integration%20candidates.md) · [What not to add](00%20What%20we%20should%20NOT%20add.md) · [Prior tool expansion](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md)

## What it does
Open Cloud's **Luau Execution** API runs a Luau script inside a real Roblox server instance of a chosen place, or a specific place version, and returns its results and logs. All five endpoints are marked **Stable**:
- create a binary input;
- create a task, either for the place or for a specific version;
- get a task;
- list a task's logs.

This is the modern, Roblox-supported replacement for the old `run-in-roblox` approach, which the prior research flagged as needing a compatibility gate.

## Source, version and date seen
| Source | Version / state | Date seen |
| --- | --- | --- |
| [Luau Execution reference (markdown)](https://create.roblox.com/docs/cloud/reference/features/luau-execution.md) | 5 endpoints, Stable | 2026-10-25 |
| [Luau Execution reference](https://create.roblox.com/docs/cloud/reference/features/luau-execution) | Stable | 2026-10-25 |

## Maintenance, license and cost
Maintained by Roblox and free to use under Open Cloud rate limits. Limits quoted from the docs:
- **Size and runtime:** scripts up to 4 MB, running up to 5 minutes (also the default timeout). Return values up to 4 MB after JSON serialization. 450 KB of logs retained.
- **Concurrency and retention:** at most 10 incomplete tasks per place (HTTP 429 beyond that). Task information is kept for 24 hours.
- **Rate limits per API-key owner:** create 5/min, get 200/min, logs 45/min.
- **Scopes:** `universe.place.luau-execution-session:write`, plus `:read` for polling.
- **Behaviour:** physics simulation does **not** run, and server and local scripts do **not** run automatically.

## How it plugs into SMASH
1. **Test universe:** create a separate test universe and place that is never the live SMASH universe. Publishing it is an owner action.
2. **API key:** have the owner create a key with only the luau-execution scope for that universe, with IP restriction and expiry, stored as a GitHub secret or local env var and never in the vault.
3. **Test runner:** a Lune script, or `rbxcloud luau execute`, uploads a runner that `require`s Jest-Lua specs from ReplicatedStorage, runs them, and returns a JSON summary. See [Jest-Lua](41%20Jest-Lua%20and%20jest-roblox%20replace%20archived%20TestEZ.md) and [rbxcloud](06%20rbxcloud%20CLI%20for%20scripted%20Open%20Cloud%20calls.md).
4. **CI wiring:** GitHub Actions runs this after Selene, StyLua and Luau analysis. See the prior [GitHub Actions note](../../../10%20Optimization%20and%20QA/Tool%20Research/Production%20Testing%20and%20Services/C08%20GitHub%20Actions%20for%20scoped%20repeatable%20checks.md).
5. **Scope:** good for pure logic (damage maths, cooldown state machines, G-only control-denial rules, data migrations). It cannot check hitbox physics or animation feel.

## Risks
- Engine APIs inside a task can read or modify **live cloud data**, including DataStores. That is why a dedicated test universe is mandatory.
- An API key leak would allow code execution on that universe.
- Publishing a place version is a separate gated action; see [Open Cloud publishing](../../../10%20Optimization%20and%20QA/Tool%20Research/Production%20Testing%20and%20Services/C09%20Roblox%20Open%20Cloud%20publishing%20as%20a%20gated%20delivery%20boundary.md).

## Verdict
**adopt-candidate** (after owner creates test universe and key). It closes the main gap in the prior plan: headless Roblox-native tests.

## Destination witness (prove before adopting)
1. Submit a task whose script returns `{ok = (1 + 1 == 2), place = game.PlaceId}`.
2. Poll the task, then read its logs.
3. Pass when it returns the test place id within 5 minutes, logs are retrievable, and a deliberately failing assert produces a failed task state.

Evidence level: primary pages were read on 2026-10-25 through web fetches by this research track (some via the Roblox store/economy APIs that feed listings). Nothing was installed, purchased, signed up for or run in Studio or Blender. Facts marked unverified were not confirmed at a primary source.
