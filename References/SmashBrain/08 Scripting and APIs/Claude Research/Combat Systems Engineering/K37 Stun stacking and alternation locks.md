---
title: K37 Stun stacking and alternation locks
tags: [research, combat, state-machine, balance, luau]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K37 Stun stacking and alternation locks

**Purpose:** stop two or more attackers from chaining short stuns into a permanent lock in a free-for-all, which the owner explicitly forbade on 2026-10-17 ("no endless lock when attackers alternate").

## Mechanism

Fighting games prevent infinites with several tools: **damage scaling** (each later hit in a combo deals less), **hitstun decay** or **gravity scaling** (the victim recovers or falls faster as a combo continues), **combo breakers or bursts** (spend a resource to escape), and fixed **hard knockdowns** that end a sequence. In a 1v1 the combo counter belongs to one attacker; in a free-for-all the counter must belong to the **victim**, otherwise two attackers alternating each restart a fresh string.

A victim-side control budget works for any number of attackers:
- Each control application adds its duration to a rolling "recent control" sum over a window (for example the last 3 s).
- When the sum passes a threshold, further control is shortened or refused and the victim gets a brief immunity to new control (not to damage).
- Damage still applies, so the attackers are rewarded, but the victim can act.

## Luau sketch (server)

```lua
--!strict
local WINDOW = 3.0       -- seconds of history
local BUDGET = 1.5       -- max seconds of control inside the window (ponytail: one budget for all sources)
local IMMUNE = 0.6       -- control immunity after the budget is spent

local recent: { [Model]: { { t: number, d: number } } } = {}

-- Returns the stun duration actually allowed for this application.
local function grantControl(victim: Model, wanted: number, now: number): number
	if (victim:GetAttribute("ControlImmuneUntil") or 0) > now then return 0 end
	local list = recent[victim] or {}
	recent[victim] = list
	local used = 0
	for i = #list, 1, -1 do
		if now - list[i].t > WINDOW then table.remove(list, i) else used += list[i].d end
	end
	local allowed = math.clamp(BUDGET - used, 0, wanted)
	if allowed < wanted then victim:SetAttribute("ControlImmuneUntil", now + IMMUNE) end
	if allowed > 0 then table.insert(list, { t = now, d = allowed }) end
	return allowed
end
```

Exempt G ultimates and cinematics from the budget (they are designed control), but count them toward immunity afterwards if testing shows chain-G abuse.

## Application to Smash Universe

The export tracks the M1 chain on the **attacker** (`punchState.chainTarget`, `chainCount`), so two attackers alternating M1s each restart their own chain on the same victim. Route every M1 hitstun (0.3 s), parry stun (0.35 s) and grab freeze (0.35 s) through `grantControl`. Show control immunity with a subtle non-mesh shimmer so players understand why their hit did not stun.

Tune `BUDGET` with the owner: 1.5 s in 3 s allows a full single-attacker string (4 hits x 0.3 s = 1.2 s) but stops a second attacker from extending it indefinitely.

## Failure checklist
- Combo or lock counters stored per attacker only.
- Immunity that blocks damage (feels like a bug).
- Budget that blocks the approved single-attacker string.
- No visual explanation of immunity.

## Sources
- [Infil glossary](https://glossary.infil.net/): Damage Scaling, Gravity Scaling, Combo Breaker, Burst, Hard Knockdown, Infinite (read).
- [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md): 2026-10-17 line.
- Local export `Combat.Hit` chain fields.

## Evidence limits
Budget numbers are proposals; whether live code already fixed alternation was not checked.

## Next exercise
Script two bots alternating M1s on a dummy for 10 s (K61 harness) and chart the dummy's stunned time before and after the budget.

Related: [K Combat Systems Engineering](INDEX.md) · [K42 Combo counter and finisher](K42%20Combo%20counter%20and%20finisher.md) · [Outnumbered fights and stacked pressure](../../../07%20Game%20Design%20and%20Combat/Development%20Studies/Combat%20design/Outnumbered%20fights%20and%20stacked%20pressure.md)
