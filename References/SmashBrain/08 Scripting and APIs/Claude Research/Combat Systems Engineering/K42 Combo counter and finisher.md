---
title: K42 Combo counter and finisher
tags: [research, combat, combo, m1, luau]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K42 Combo counter and finisher

**Purpose:** engineer the M1 string (4th-hit finisher, chain reset, 1.1 s post-string pause) as explicit state, so the approved feel is preserved and testable.

## Mechanism

An M1 string is a **target combo**: a fixed sequence of normals where each press continues the chain if it comes in time. The counter needs three rules: what continues the chain (timing gap, same target or any target), what resets it (gap too long, getting hit, whiff, target change), and what the last hit does (finisher with stronger push and a recovery cost).

## Current numbers and owner rules

- Owner 2026-10-17: finisher on the **4th** hit; M1 hitstun 0.3 s; no endless lock with alternating attackers.
- Owner 2026-10-25: pause after a full string **1.1 s** (1.6 too long, 0.6 too short).
- Export (older): the counter cycles `s.combo % 3 + 1` for poses, chain index reaches 5 for the finisher, gap reset 0.7 s, finisher sets `M1RecoveryUntil099 = now + 1.05`. The live code changed after this export.

## Luau sketch (pure)

```lua
--!strict
export type Chain = { count: number, lastAt: number, target: Model? }
local STRING_LENGTH, RESET_GAP, POST_PAUSE = 4, 0.7, 1.1

-- Called on a confirmed M1 hit. Returns hit index (1..4) and whether this is the finisher.
local function advance(c: Chain, target: Model, now: number): (number, boolean)
	if now - c.lastAt > RESET_GAP or c.target ~= target then c.count = 0 end
	c.count += 1
	c.lastAt, c.target = now, target
	local finisher = c.count >= STRING_LENGTH
	if finisher then c.count = 0 end
	return finisher and STRING_LENGTH or c.count, finisher
end
-- On finisher: set M1RecoveryUntil = now + POST_PAUSE and apply finisher push (no knockdown; M1 is not a G).
```

Decisions to write down (not guess):
- Does a whiff advance the pose cycle? (Export: pose cycles per press; chain only on hit.) Recommendation: animation cycles per press for rhythm, chain counts confirmed hits only.
- Does a blocked hit continue the chain? Recommendation: yes for the animation, no for the finisher (a blocked string should not end in a launcher that whiffs on guard).
- Should the post-string pause apply after a whiffed 4th press? Recommendation: yes, so whiffing a full string is punishable.

## Application

Keep the counter on the attacker for rhythm, and the control budget on the victim for fairness ([K37](K37%20Stun%20stacking%20and%20alternation%20locks.md)). Training AI and the HUD read `M1ChainCount` for the combo indicator. Finisher push uses the knockback recipe without knockdown ([K48](K48%20Knockback%20recipes%20for%20finisher%20and%20G.md)).

## Failure checklist
- Finisher index hard-coded in two places (pose list and server).
- Chain continuing across target changes in a crowd (finisher on a fresh victim).
- Post-string pause bypassed by switching to an ability and back.
- Finisher applying knockdown.

## Sources
- [Infil glossary: Target Combo, Link, Hit Confirm](https://glossary.infil.net/) (read).
- [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) 2026-10-17, 2026-10-24, 2026-10-25 lines.
- Local export `SpiderCombat.punch` and `Combat.Hit`.

## Evidence limits
Recommendations on whiff/block behavior need owner confirmation.

## Next exercise
Unit-test `advance` for: four quick hits, a 0.8 s gap reset, a target switch, and a fifth press during the post pause.

Related: [K Combat Systems Engineering](INDEX.md) · [K38 Input buffering for M1 strings](K38%20Input%20buffering%20for%20M1%20strings.md) · [A25 Combo strings and repetition control](../../../02%20R6%20Animation/Claude%20Research/R6%20Combat%20Animation/25%20Combo%20strings%20and%20repetition%20control.md)
