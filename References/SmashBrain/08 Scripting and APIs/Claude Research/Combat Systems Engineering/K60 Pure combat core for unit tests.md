---
title: K60 Pure combat core for unit tests
tags: [research, combat, testing, luau, architecture]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K60 Pure combat core for unit tests

**Purpose:** separate the decision-making part of combat from Roblox instances so it can be tested in seconds, by Claude or a CI job, without a playtest.

## Mechanism

Split combat into:
- **Core (pure):** functions of plain data. `resolveHit(attackerState, defenderState, move, now) -> outcome, effects`; `actionState(deadlines, now)`; `inCone(...)`; `advanceChain(...)`; `grantControl(...)`; `lintMoves(...)`. No `workspace`, no `game:GetService`, no clocks read inside; time and positions are arguments.
- **Shell (impure):** reads instances and attributes into plain tables, calls the core, writes the results back (attributes, movers, cues).

Test frameworks on Roblox: **TestEZ** (BDD-style `describe/it/expect`, used by Roblox for Roact and Rodux) and **Jest Roblox / Jest Lua** (a port of Jest 27; runs inside Roblox, and Roblox notes it can run through Open Cloud Luau execution for CI). A minimal alternative is plain `assert` self-checks in a ModuleScript run from the command bar, which matches the "one runnable check" habit and needs no installation.

## Luau sketch (core function plus tests)

```lua
--!strict
-- CombatCore.resolveHit: pure
export type Fighter = { blocking: boolean, lastBlock: number, facingDot: number, iUntil: number,
	armorUntil: number, deadlines: { [string]: number }, dead: boolean }
local function resolveHit(a: Fighter, d: Fighter, move: { parryable: boolean, hitstun: number?, damage: number }, now: number)
	if d.dead then return "Ignored", 0 end
	if now < d.iUntil then return "Whiff", 0 end
	local guarded = d.blocking and d.facingDot > 0.15
	if guarded and move.parryable and now - d.lastBlock <= 0.18 then return "Parried", 0 end
	if guarded then return "Blocked", move.damage * 0.4 end
	if now < d.armorUntil then return "Armored", move.damage end
	return "Hit", move.damage
end

-- Tests (plain asserts)
local base: Fighter = { blocking = false, lastBlock = -1, facingDot = 1, iUntil = 0, armorUntil = 0, deadlines = {}, dead = false }
local m = { parryable = true, hitstun = 0.3, damage = 12 }
assert(resolveHit(base, base, m, 10) == "Hit")
local blocker = table.clone(base); blocker.blocking = true; blocker.lastBlock = 9.9
assert(resolveHit(base, blocker, m, 10) == "Parried")
blocker.lastBlock = 9.0
assert(select(2, resolveHit(base, blocker, m, 10)) == 12 * 0.4)
local dodging = table.clone(base); dodging.iUntil = 10.1
assert(resolveHit(base, dodging, m, 10) == "Whiff")
```

## Application to Smash Universe

Start by extracting the decision part of `Combat.Hit` (facing, parry, block multipliers, armor, M1 stun rule) into a core module, leaving the side effects (`TakeDamage`, poses, FX, ultimate charge) in the shell. Then every future change ships with its asserts. This is also the prerequisite for server authority someday ([K03](K03%20Roblox%20server%20authority%20beta.md)).

## Failure checklist
- Core function that reads `workspace:GetServerTimeNow()` internally (untestable time).
- Tests that need a running playtest for pure logic.
- Installing a framework the owner cannot run; prefer assert modules unless CI exists.

## Sources
- [TestEZ README](https://github.com/Roblox/testez) (read).
- [Jest Roblox README](https://github.com/Roblox/jest-roblox) (read: Jest 27 port, Open Cloud Luau execution for CI).
- [Jest Lua README](https://github.com/jsdotlua/jest-lua) (read).
- Local export `Combat.Hit`.

## Evidence limits
Asserts written, not executed. Open Cloud Luau execution was covered by track C, not re-checked here.

## Next exercise
Paste the core function and asserts into the command bar of a throwaway place and run them; then add the parry-spam lockout from [K41](K41%20Block%20and%20parry%20resolution%20order.md) with a failing test first.

Related: [K Combat Systems Engineering](INDEX.md) · [K61 Automated combat harness in Studio](K61%20Automated%20combat%20harness%20in%20Studio.md) · [K63 Replay logs and sync tests](K63%20Replay%20logs%20and%20sync%20tests.md) · [Quality assurance](../../../10%20Optimization%20and%20QA/Development%20Studies/Quality%20assurance/INDEX.md)
