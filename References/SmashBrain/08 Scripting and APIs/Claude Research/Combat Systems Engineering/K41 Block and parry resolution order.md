---
title: K41 Block and parry resolution order
tags: [research, combat, block, parry, networking]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K41 Block and parry resolution order

**Purpose:** engineer block and parry so they are consistent on the server and fair under latency, using the existing `Combat.Hit` logic as the base.

## Mechanism

- **Block (hold):** while guarding and facing the attacker, hits deal reduced damage (chip) and cause no hitstun. Many games add guard crush when blocking too much.
- **Parry (timed):** pressing guard just before a hit cancels it and gives the defender an advantage, typically punishing the attacker. Parries are risky by design: missing the timing should cost something. "Just defend" variants fall back to a normal block on a miss, which is safer.
- Latency: the defender's press reaches the server RTT/2 later, and the attacker's wind-up reached the defender late too ([K24](K24%20What%20remote%20viewers%20see.md)). A parry window shorter than typical RTT becomes a guess for high-ping defenders.

## The export's logic (as read)

1. Facing: the defender's look vector dotted with the direction to the attacker must exceed 0.15 (about 81 degrees either side).
2. Guarded if `Blocking` attribute is set, not locked, and facing.
3. Parry if the hit is parryable and `now - lastBlock <= ParryWindow` (export 0.18 s); attacker gets `StunnedUntil = now + ParryStun` (now 0.35 s by the 2026-10-17 rule), block is cleared on the attacker, yellow highlight, `Parry` cue.
4. Otherwise block: damage x0.4 for melee, x0.75 for abilities, except `Pierce116` hits and Isagi guard breaks.

## Recommendations

- **Measure the parry window on the server clock from the block intent's arrival**, as now, and keep it a "just defend": a missed parry still blocks. That is already the behavior; document it as intentional.
- **Do not rewind parries**; accept that low-ping players parry more reliably. If the owner wants high-ping fairness, widen the window by a capped share of the defender's ping (for example `0.18 + min(ping/2, 0.06)`) and test.
- **Facing at present time** is correct for block (continuous state).
- **Repeated parry spam:** add a short lockout after a failed parry attempt (block raised and dropped without a hit) to stop toggling Block every 0.2 s to keep the window always open. The rate limit alone does not prevent this.
- Parry stun on the attacker counts toward the attacker's control budget ([K37](K37%20Stun%20stacking%20and%20alternation%20locks.md)).

```lua
-- Parry check with spam guard (server)
local PARRY_WINDOW, PARRY_LOCKOUT = 0.18, 0.5
local function isParry(s, now: number): boolean
	if now - s.lastBlock > PARRY_WINDOW then return false end
	if s.lastParryWhiff and now - s.lastParryWhiff < PARRY_LOCKOUT then return false end
	return true
end
-- When Block is released with no hit since it was raised: s.lastParryWhiff = now
```

## Failure checklist
- Parry evaluated on the attacker's rewound time.
- Block toggling keeps a permanent parry window.
- Blocked hits still applying M1 hitstun.
- Guard facing computed from the camera rather than the root.

## Sources
- [Infil glossary](https://glossary.infil.net/): Parry, Just Defend, Chip Damage, Guard Crush, Pushblock (read).
- Local export `Combat.Hit` lines 104-128 and `Config.lua`.
- [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md): parry stun 0.35 s.

## Evidence limits
Live parry window may differ from the export's 0.18 s.

## Next exercise
Measure parry success rate for a scripted perfect-timing defender at Wired, 4G and 3G presets.

Related: [K Combat Systems Engineering](INDEX.md) · [K40 Invincibility and armor on the server](K40%20Invincibility%20and%20armor%20on%20the%20server.md) · [Block and parry outcome vocabulary](../../../07%20Game%20Design%20and%20Combat/Development%20Studies/Combat%20design/Block%20and%20parry%20outcome%20vocabulary.md) · [A21 Block guard impact and parry outcomes](../../../02%20R6%20Animation/Claude%20Research/R6%20Combat%20Animation/21%20Block%20guard%20impact%20and%20parry%20outcomes.md)
