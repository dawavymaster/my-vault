---
title: K40 Invincibility and armor on the server
tags: [research, combat, iframes, armor, luau]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K40 Invincibility and armor on the server

**Purpose:** precise server semantics for invincibility frames, armor and super armor, and where they plug into hit resolution.

## Mechanism

- **Invincible:** cannot be hit at all; incoming hits do nothing (no damage, no stun). Usually short and costly.
- **Armor:** absorbs a hit without entering hitstun; damage usually still applies; often limited to N hits and can be broken by specific moves or throws.
- **Super armor (common usage):** armor without a hit limit for a time.
- **Throw invulnerability / unblockable / guard break:** separate flags that override block and armor.

On the server these are deadlines and counters checked **before** block, parry and damage, in a fixed order. Under rewind, iframes should be checked at the rewound attack time as well as now, otherwise dodges lose every dispute ([K25](K25%20Favor-the-attacker%20policy%20table.md)).

## Resolution order (proposal)

1. Target dead, in lobby, or in Cinematic: ignore.
2. Invincible at attack time (rewound) or now: whiff (send `Whiff` result, optional "dodged" cue).
3. Grab vs armor: grabs ignore armor unless the armor says otherwise.
4. Parry window (defender raised block recently and faces attacker): parried ([K41](K41%20Block%20and%20parry%20resolution%20order.md)).
5. Block: reduce damage, no stun.
6. Armor: apply damage (maybe scaled), consume one armor hit, no stun, no knockback; send `Armored` cue.
7. Normal hit: damage, stun via the control budget ([K37](K37%20Stun%20stacking%20and%20alternation%20locks.md)), knockback.

## Luau sketch

```lua
--!strict
local function armorAbsorbs(target: Model, now: number): boolean
	if (target:GetAttribute("ArmorUntil") or 0) <= now then return false end
	local hits = target:GetAttribute("ArmorHits") -- nil = unlimited (super armor)
	if hits == nil then return true end
	if hits <= 0 then return false end
	target:SetAttribute("ArmorHits", hits - 1)
	return true
end

local function invincible(target: Model, atTime: number, now: number): boolean
	local untilT = target:GetAttribute("IFrameUntil") or 0
	local fromT = target:GetAttribute("IFrameFrom") or 0
	return (atTime >= fromT and atTime < untilT) or (now >= fromT and now < untilT)
end
```

## Application to Smash Universe

- The export's "M1 never cancels an activated ability" is armor against M1 during `AbilityCastUntil138`; make it explicit with `ArmorUntil` and an `armorVs = {"M1"}` filter so other moves can still interrupt if design wants.
- Q dashes: decide per hero whether they grant i-frames (currently "no damage" movement). Default: no i-frames, to keep the 2 s dash from becoming a universal escape; Flash-type speedsters may get a short window.
- G cinematics: both participants are effectively invincible to third parties for the cutscene; keep that in the Cinematic state.
- Spawn ForceField already excludes targets in some G code; route through the same `invincible` check.

## Failure checklist
- Armor that also cancels damage (becomes invincibility).
- Iframes checked only at present time with rewound attacks.
- Different kits checking ForceField, `CinematicUntil` and custom flags in different orders.
- Unlimited super armor on an X/C/V that outlasts the 0.35 s control philosophy.

## Sources
- [Infil glossary](https://glossary.infil.net/): Invincible, Armor, Throw, Guard Crush (read).
- Local export `Combat.Hit` (build 138 comment) and G radius code (ForceField check).

## Evidence limits
Proposed order needs owner review.

## Next exercise
List every place in live code that grants immunity (ForceField checks, CinematicUntil, NoKOReward089, custom flags) and map each to this order.

Related: [K Combat Systems Engineering](INDEX.md) · [K41 Block and parry resolution order](K41%20Block%20and%20parry%20resolution%20order.md) · [K35 Combat state machine reference](K35%20Combat%20state%20machine%20reference.md)
