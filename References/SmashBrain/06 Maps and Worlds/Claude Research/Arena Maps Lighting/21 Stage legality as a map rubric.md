---
title: Stage legality as a map rubric
tags: [maps, smash, competitive, rubric, review, research, track-n]
date: 2026-10-25
---
# Stage legality as a map rubric

## Purpose
Reuse twenty years of Smash tournament experience as a quick rubric for whether a SMASH map is fair enough for ranked or competitive modes, and what to fix if it isn't.

## Mechanism (own words)
Tournament communities sort stages into three groups:
- **Neutral (starter):** no meaningful character advantage; allowed in game 1.
- **Counterpick:** a slight edge for some characters; allowed after game 1.
- **Banned.**

Common ban reasons collected on SmashWiki:
1. Extreme matchup skew, such as camping havens or infinite chain throws.
2. Intrusive hazards that KO or force players to give up advantage.
3. Glitch abuse.
4. "Caves of life" where fighters survive far too long.
5. Permanent walk-offs or walls that create camping and zero-to-death combos (temporary ones are tolerated).
6. Gimmicks that change the game's basic strategies.
7. Frame-rate drops on the system.

Other recorded reasons include poor lighting, too-high platforms, a different camera angle, a slightly lower ceiling, and dense grass hiding traps. Even banned stages can be played by mutual agreement (the "gentleman" rule).

## Application to Smash Universe
**SMASH map rubric (proposal).** Score each map 0 (fine), 1 (counterpick-level concern) or 2 (ban-level, must fix).

| Criterion | Smash origin | SMASH check |
|---|---|---|
| Camping haven | camping bans | any spot from the [13 audit](13%20Camping%20spots%20and%20dominant%20positions%20audit.md) still rated "fix" |
| Infinite / wall loop | chain-throw and wall bans | two-wall corners where knockback combos loop |
| Hazard intrusion | hazard bans | hazards breaking the [11 rules](11%20Stage%20hazards%20that%20stay%20fair.md) |
| Survival cave | caves of life | places where knockback never lands (pillars that absorb launches) |
| Edge abuse | walk-off bans | barrier too close to fight space, or pinning against it |
| Gimmick | gimmick bans | mechanics that override hero kits (low gravity zones) |
| Frame rate | frame-rate bans | the map drops below target fps on the baseline device ([57](57%20Map%20performance%20measurement%20protocol.md)) |
| Lighting | "poor lighting" note | any pocket where a dark costume loses its silhouette ([33](33%20Value%20structure%20fighter%20versus%20background.md)) |
| Camera | camera-angle ban | camera pop-in hot spots ([04](04%20Camera%20clearance%20for%20over-the-shoulder%20fighting.md)) |
| Concealment | grass-trap ban | foliage, steam or particles hiding wind-ups |
| Ceiling | low-ceiling ban | upper juggles cut short by geometry |

**Use:**
- Any 2 means the map stays casual-only until fixed.
- A total of 4 or more 1s makes it a "counterpick" map: fine for FFA, not for a future ranked duel pool.
- Casual FFA can keep chaotic maps; the rubric matters for any competitive mode the owner adds later. Bot rounds ignore it.

## Failure checklist
- [ ] Rubric skipped before a map enters a ranked or duel pool.
- [ ] Frame rate measured only on a strong PC.
- [ ] Lighting judged only in Studio's editor view, not at gameplay quality.
- [ ] A ban-level issue accepted because "it's casual" in a mode that will become competitive.

## Sources (what was read)
- SmashWiki, [Stage legality](https://www.ssbwiki.com/Stage_legality): read the categories, ban reasons, regional differences and the Smash 64 table (Congo Jungle "poor lighting").
- SmashWiki, [Battlefield form](https://www.ssbwiki.com/Battlefield_form): bans for the 2D effect, framerate, grass concealing traps, camera angle and lower ceiling.
- All community wiki material: leads documenting community practice, not developer intent.

## Evidence limits
- Tournament legality reflects 2D platform-fighter priorities. A 3D Roblox brawler differs; for example, SMASH has no ring-outs. Treat the mapping as an analogy.

## Next exercise
Score Metropolis and Kahndaq with the rubric using existing screenshots and notes, and log the result in each map note.

Related: [20 Smash stage design philosophy](20%20Smash%20stage%20design%20philosophy.md) · [22 Competitive variants and hazard toggles](22%20Competitive%20variants%20and%20hazard%20toggles.md) · [70 Map review checklist](70%20Map%20review%20checklist.md) · [INDEX](INDEX.md)
