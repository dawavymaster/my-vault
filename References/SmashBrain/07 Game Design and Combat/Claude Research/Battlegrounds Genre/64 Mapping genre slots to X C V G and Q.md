---
title: "Mapping genre slots to X, C, V, G and Q"
tags: [research, battlegrounds, genre, kits, controls, smash]
date: 2026-10-25
---
# Mapping genre slots to X, C, V, G and Q

**Purpose.** Translate the genre's 1-4 + R + G + Q kit layout into SMASH's X/C/V + G + Q layout, so genre ideas can be placed in the right slot. Read this when porting any genre mechanic into a SMASH hero.

## Slot translation
| Genre slot | Typical job | SMASH slot | Notes |
|---|---|---|---|
| M1 (4-hit) | Neutral tool, combo starter | M1 (4-hit) | Same; no knockdown on hit 4 |
| Jump + M1 (uppercut/downslam) | Free finisher variants | none yet | Proposal in [13](13%20M1%20finisher%20variants%20and%20vertical%20intent.md) |
| Moves 1-4 | Four kit abilities | X, C, V (three) | SMASH kits have one fewer ability; each one must cover more roles |
| R special (JJS) | Utility: cancel, mobility, empower | Q dash (hero-styled, no damage) | SMASH's Q already carries the hero's old special movement ("move" kind), so it is SMASH's special slot |
| Front dash (damaging) | Approach | an X/C/V approach ability | Q can't damage |
| Side/back dash | Evasion | Q dash | Same budget (2 s) |
| Q while ragdolled | Escape | n/a (no knockdown) or the proposed anti-gank burst | [22](22%20Anti-team%20burst%20and%20third-party%20rules.md) |
| G awakening (install) | Timed kit swap | G cinematic ultimate (single) | [30](30%20Awakening%20as%20a%20timed%20moveset%20install.md) |
| F block | Defense | F block + parry timing | Same key |
| B emotes | Expression | none in combat | [44](44%20Emotes%20-%20economy%20and%20toxic%20emoting.md) |

## Consequences, in my words
- **Three abilities instead of four** means every SMASH hero must fit approach, a block-beater and identity into three slots. That pushes toward abilities with variants (air or hold) rather than single-purpose moves.
- **Q as the special slot** is a strength: it already shows the hero's movement fantasy (Iron Man thrusters, Thor lightning, Spider-Man and Batman grapples). Keep it pure movement.
- **G as a single cinematic** concentrates spectacle in one moment; the other slots must carry moment-to-moment variety.
- **Speedsters** keep their old side ability on Q (owner rule), which is closest to JJS's special.

## Application to Smash Universe
Use this table when a genre idea comes up ("JJS's special cancels moves"): find the SMASH slot first, then check the owner rule for that slot. Example: a JJS-style cancel special can't live on Q as an attack, but a Q startup-cancel of an ability fits ([19](19%20Side%20and%20back%20dash%20as%20the%20evasive%20verb.md)).

## Failure checklist
- [ ] A genre ability is ported into Q with damage.
- [ ] A hero's three abilities are all the same role.
- [ ] A fourth ability slot is added without owner approval.
- [ ] Speedster Q behaviour is changed.

## Sources
- JJS combat tab (moves 1-4, special R, awakening G): https://jujutsu-shenanigans.fandom.com/wiki/Template:CombatTabs
- TSB and HBG controls (platform data): https://www.roblox.com/games/10449761463 , https://www.roblox.com/games/13076380114
- SMASH: [Q dash](../../SMASH%20Systems/Q%20dash.md), [Camera and controls](../../SMASH%20Systems/Camera%20and%20controls.md), [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)

## Evidence limits
Structural comparison; no hero was analysed in code for this note.

## Next exercise
For the 60 released heroes, count how many have an approach, a block-beater and a projectile among X/C/V; publish the counts as a roster health check.

Related: [Track G index](INDEX.md) · [51 Kit patterns](51%20Character%20kit%20design%20patterns.md) · [03 Controls matrix](03%20Matrix%20-%20controls%20and%20input%20layout.md) · [I Character combat identity](../../../90%20Research%20Archive/Campaigns/Claude%20Research%20Campaign%202026-10-25/INDEX.md)
