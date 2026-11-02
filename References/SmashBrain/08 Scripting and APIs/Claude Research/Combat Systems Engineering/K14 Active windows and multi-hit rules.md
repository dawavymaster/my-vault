---
title: K14 Active windows and multi-hit rules
tags: [research, combat, hitbox, frame-data, rules]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K14 Active windows and multi-hit rules

**Purpose:** define exactly when a move can hit, how many times, and how often per target, so multi-hit abilities (tornadoes, barrages, beams) and single strikes follow one rule set.

## Mechanism

Fighting games split an attack into **startup** (wind-up, cannot hit), **active** (hitbox live) and **recovery** (follow-through, vulnerable). Hitstop pauses happen outside these counts. A move can have several active windows (a three-hit kick), and each window has a **hit policy**.

An engineering rule set:
- **Activation id:** every move instance gets a server-generated id. A target's hit record is keyed by `(activationId, windowIndex)`.
- **Once per window:** default for strikes; a target can be hit once per window.
- **Tick rate:** for sustained hitboxes (tornado, flamethrower, beam), a target can be hit again only after `tickInterval` seconds, with an optional `maxTicks`.
- **Stop on first hit:** single-target strikes close the window after one confirmed hit (the export's `if Hit == "Hit" then break`).
- **Close on interrupt:** parry, stun, death or cancel closes every open window of that activation.

## Luau sketch

```lua
--!strict
type HitLedger = { [Model]: { last: number, count: number } }

local function mayHit(ledger: HitLedger, target: Model, now: number, tickInterval: number?, maxTicks: number?): boolean
	local rec = ledger[target]
	if not rec then ledger[target] = { last = now, count = 1 } return true end
	if not tickInterval then return false end -- once per window
	if maxTicks and rec.count >= maxTicks then return false end
	if now - rec.last < tickInterval then return false end
	rec.last, rec.count = now, rec.count + 1
	return true
end
```

## Application to Smash Universe

- Spider-Man's Tornado (export: `TornadoDuration=2`, `TornadoDamage=4`, radius 13) is a sustained window: declare `tickInterval` and `maxTicks` in data so total damage is predictable (2 s at 0.25 s ticks = at most 8 ticks = 32 before block scaling).
- Under the G-only rule, a multi-hit X/C/V must not refresh stun each tick into a lock; tick hits deal damage and slow, but control denial follows [K37](K37%20Stun%20stacking%20and%20alternation%20locks.md).
- Show the policy in the move sheet so balance passes (cooldown x1.38, -10% ability damage) can compute damage per use.

## Failure checklist
- Sustained hitbox with no tick interval (damage scales with server frame rate).
- Hit record keyed by attacker instead of activation, so a second cast cannot hit.
- Windows that stay open after the caster dies.
- A barrage whose visible hits outnumber its server ticks.

## Sources
- [Infil glossary](https://glossary.infil.net/): Startup, Active, Recovery, Hitstop definitions.
- Local export `Config.lua` (tornado values) and `SpiderCombat.punch` window loop.
- [ClientCast README](https://github.com/PysephWasntAvailable/ClientCast): once-per-target-per-activation semantics.

## Evidence limits
Tick values are illustrative.

## Next exercise
List every sustained hitbox in one hero pack and record its effective tick rate from code.

Related: [K Combat Systems Engineering](INDEX.md) · [K57 Data-driven move definitions](K57%20Data-driven%20move%20definitions.md) · [K11 Box overlap melee hitbox](K11%20Box%20overlap%20melee%20hitbox.md) · [Attack timelines as an evidence table](../../../07%20Game%20Design%20and%20Combat/Development%20Studies/Combat%20design/Attack%20timelines%20as%20an%20evidence%20table.md)
