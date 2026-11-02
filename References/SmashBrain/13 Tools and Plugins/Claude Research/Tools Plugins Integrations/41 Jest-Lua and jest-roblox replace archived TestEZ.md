---
title: "Jest-Lua and jest-roblox replace archived TestEZ"
tags: [tools, research, campaign-2026-10-25, testing, luau, library]
date: 2026-10-25
---

# Jest-Lua and jest-roblox replace archived TestEZ

Related: [Track C index](INDEX.md) · [Top 15 candidates](00%20Top%2015%20integration%20candidates.md) · [What not to add](00%20What%20we%20should%20NOT%20add.md) · [Prior tool expansion](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md)

## What it does
Jest-Lua is a Luau port of Jest 27.4.7 (`describe`/`it`/`expect`, mocks, snapshots). There are two repos:
- **Roblox/jest-roblox:** the official upstream, active, last push 2026-10-02.
- **jsdotlua/jest-lua:** the community fork that publishes on Wally (`jsdotlua/jest@3.10.0`, `jsdotlua/jest-globals@3.10.0`). Its last tag is v3.10.0 (2024-12-23).

It runs only inside Roblox. **TestEZ is archived** (2024-09-14), and libraries like Janitor have moved from TestEZ to Jest.

## Source, version and date seen
| Source | Version / state | Date seen |
| --- | --- | --- |
| [Roblox/jest-roblox](https://github.com/Roblox/jest-roblox) | upstream; push 2026-10-02 | 2026-10-25 |
| [jsdotlua/jest-lua](https://github.com/jsdotlua/jest-lua) | v3.10.0 (2024-12-23) | 2026-10-25 |
| [Roblox/testez (archived)](https://github.com/Roblox/testez) | archived 2024-09-14 | 2026-10-25 |

## Maintenance, license and cost
MIT and free. The upstream is active; the Wally fork is slow.

## How it plugs into SMASH
1. **Install:** vendor the Jest packages as ModuleScripts into a test-only folder of a **disposable test place**. They never ship in the live place.
2. **First specs:** pure combat-rule specs. Examples: G is the only stun/knockdown source; M1/parry and X/C/V grab limits stay within approved durations; cooldown state machines; data-migration functions from [Data and persistence](../../../09%20Physics%20and%20Networking/SMASH%20Production/Data%20and%20persistence.md).
3. **Run** in Studio via `execute_luau` for local checks, and headless via [Luau Execution](05%20Open%20Cloud%20Luau%20Execution%20as%20the%20CI%20test%20runner.md) for CI.
4. **Skill:** the `roblox-dev:roblox-testing` skill should point here instead of TestEZ.

## Risks
- Two repos can diverge.
- Snapshot tests on instance trees become brittle.
- Tests prove logic, not feel.

## Verdict
**adopt-candidate** (test-place only).

## Destination witness (prove before adopting)
Write one spec that asserts a non-G ability cannot set the Stunned state. Run it via `execute_luau` in a disposable place. Pass when it passes on the current rule, and fails after a deliberate one-line break.

Evidence level: primary pages were read on 2026-10-25 through web fetches by this research track (some via the Roblox store/economy APIs that feed listings). Nothing was installed, purchased, signed up for or run in Studio or Blender. Facts marked unverified were not confirmed at a primary source.
