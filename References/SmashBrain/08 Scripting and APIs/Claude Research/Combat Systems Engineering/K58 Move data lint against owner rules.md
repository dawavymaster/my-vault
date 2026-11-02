---
title: K58 Move data lint against owner rules
tags: [research, combat, data, validation, luau]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K58 Move data lint against owner rules

**Purpose:** turn the owner's combat rules into an automatic check over move data, so no helper (human or Claude) can ship an X/C/V knockdown or an over-long freeze by accident.

## Mechanism

A lint walks every move record and asserts invariants. It runs in the Studio command bar, in a unit test, or at server start (warn, do not crash the live game). Each failure names the move and the rule with its date, so the fix is obvious.

## Rules encoded (current owner preferences)

| Rule | Source line | Check |
|---|---|---|
| Only G may knock down | 2026-10-12 | `knockdown` set requires `g` |
| Only G stuns, except listed short exceptions | 2026-10-12, 2026-10-17 | `hitstun` on non-G moves only for M1 (0.3) and parry (0.35) |
| X/C/V pull/grab freeze at most 0.35 s | 2026-10-17 | `freeze <= 0.35` unless `g` or a documented `exception` |
| M1 hitstun 0.3 s | 2026-10-17 | M1 `hitstun == 0.3` |
| Finisher on 4th hit | 2026-10-17 | string length 4 |
| Post-string pause 1.1 s | 2026-10-25 | constant equals 1.1 |
| Q is movement only, no damage | 2026-10-10 | Q `damage == 0` and no windows |
| Cooldowns base values; scale applied once | 2026-10-17 | no move stores a pre-multiplied cooldown flag |
| Non-mesh VFX (except Lantern constructs) | 2026-10-16/17 | `fx` entries reference emitter/beam/trail presets, mesh only for `GreenLantern` constructs |

## Luau sketch

```lua
--!strict
local function lintMoves(moves: { any }): { string }
	local problems = {}
	local function bad(m, msg) table.insert(problems, ("%s: %s"):format(m.key or "?", msg)) end
	for _, m in moves do
		if m.knockdown and not m.g then bad(m, "knockdown on non-G move (owner 2026-10-12)") end
		if m.slot ~= "G" and m.hitstun and m.slot ~= "M1" and not m.exception then
			bad(m, "control on X/C/V without listed exception (owner 2026-10-12)")
		end
		if m.freeze and m.freeze > 0.35 and not m.g and not m.exception then bad(m, "freeze > 0.35 s (owner 2026-10-17)") end
		if m.slot == "M1" and m.hitstun and math.abs(m.hitstun - 0.3) > 1e-6 then bad(m, "M1 hitstun must be 0.3 s (owner 2026-10-17)") end
		if m.slot == "Q" and ((m.damage or 0) ~= 0 or #(m.windows or {}) > 0) then bad(m, "Q dash must not damage (owner 2026-10-10)") end
	end
	return problems
end
```

Exceptions are an explicit allowlist (for example `SpiderManXCarry`, approved 2026-10-24), each linked to its owner line, so adding one is a visible decision.

## Application to Smash Universe

Run the lint whenever move data changes and include its output in the handoff. Until data is centralized, a weaker version can scan server kits for `KnockdownUntil` writes outside G code paths (grep-based audit).

## Failure checklist
- Lint warnings ignored because the server still starts.
- Exceptions added without an owner line.
- Lint encoding an outdated rule (rules change; update the table with the date).

## Sources
- [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md): lines dated 2026-10-10, 2026-10-12, 2026-10-16/17, 2026-10-24, 2026-10-25 (read).
- [Control denial audit for regular attacks](../../../07%20Game%20Design%20and%20Combat/Development%20Studies/Combat%20design/Control%20denial%20audit%20for%20regular%20attacks.md) (vault, title and summary read).

## Evidence limits
Lint not run; exception list incomplete.

## Next exercise
Grep live server scripts for `KnockdownUntil` and `PulledUntil` writes and classify each as G, documented exception, or violation.

Related: [K Combat Systems Engineering](INDEX.md) · [K57 Data-driven move definitions](K57%20Data-driven%20move%20definitions.md) · [K35 Combat state machine reference](K35%20Combat%20state%20machine%20reference.md)
