---
title: "Matrix: dash and mobility"
tags: [research, battlegrounds, genre, matrix, dash, movement]
date: 2026-10-25
---
# Matrix: dash and mobility

**Purpose.** Compare dash directions, distances, cooldowns and side rules, so SMASH's Q dash has a clear combat job. Read this before tuning the Q dash or adding dash variants.

## Matrix
| Property | JJS (wiki) | TSB (guide) | HBG (wiki/log) | Deepwoken | UBG | Blox Fruits | SMASH now |
|---|---|---|---|---|---|---|---|
| Forward dash | slides ~25 studs then jabs (4 blockable dmg); ragdolls if it hits in the first half; 6 s | ~4 % on contact, steerable | lunges ~5 tiles, jabs to stun for follow-up M1s | running attack | Space+W | 30 energy | 16 studs, 0.2 s, no damage |
| Side/back dash | ~17.5 studs quick-step, steerable, usable during M1/ability startup with a small windup delay; 2 s | side: core combo and dodge tool; back: tumbles twice, invincible to normal attacks | side dodges unblockables; back flips twice | roll with i-frames; roll-cancel with feint; air dash counts as roll | left/right needed for perfect dodges | same energy cost | same Q dash in all directions |
| Front and back share a cooldown | front 6 s, side/back 2 s | not stated | "front and back share" (DevForum lead) | n/a | n/a | n/a | single 2 s cooldown |
| Dash while knocked | side dash = ragdoll cancel | Q while ragdolled | Q while ragdolled = recovery dash | vent instead | n/a | n/a | n/a |
| Run | double-tap W or auto-run; speed scales down to 90 % at low HP | double-tap W | run slows at low HP (v2.4) | sprint | n/a | n/a | Shift sprint 26 (walk 16) |
| Extra movement | wall-run/wall-jumps (3/2/1 by HP band), parkour vault/climb/slide, fall roll | not listed | not listed | air dash | n/a | Geppo/air jumps | grapple heroes, flyers with a flight meter |

## Patterns
- **The forward dash is an attack; the side dash is a defense.** Splitting them lets the game give the forward dash a long cooldown and the side dash a short one.
- **Mobility shrinks as health drops.** JJS and HBG both cut run speed and JJS cuts wall jumps when you are low. That makes the losing player easier to finish and stops endless kiting.
- **Dash cancels exist but cost something:** JJS side dash during startup delays the move a little; Deepwoken's roll-cancel needs the feint cooldown.

## Application to Smash Universe
- SMASH's owner rule makes Q a no-damage movement dash with each hero's own look (2026-10-10). That rules out a damaging forward "hit-dash". The genre's attack role for the forward dash must come from abilities instead ([18](18%20Front%20dash%20as%20a%20committal%20approach.md)).
- **Proposal to test:** give the Q dash brief invulnerability to M1s only (start at 0.12 s at the beginning), so side-stepping an M1 string is a skill. This doesn't touch the no-damage rule.
- **Proposal to test:** allow Q during the first 0.1 s of an X/C/V windup to cancel it (the JJS "dash during startup" pattern), with the ability going on a half cooldown.
- Low-HP slowdown is a strong anti-kite tool but needs owner approval because it changes the shared movement speeds.

## Failure checklist
- [ ] Q dash damages or stuns (violates the Q rule).
- [ ] Dash invulnerability covers abilities and ultimates (makes the dash too strong).
- [ ] A cancel lets an ability go off with no cost.
- [ ] Generic afterimage dash VFX return (rejected by the owner).

## Sources
- JJS movement tab: https://jujutsu-shenanigans.fandom.com/wiki/Template:MovementTabs
- TSB guide: https://games.gg/roblox/guides/the-strongest-battlegrounds-combat-guide/
- HBG Dash page: https://heroes-battlegrounds.fandom.com/wiki/Dash ; HBG update log (dash changes in v1.4, v2.4, v3.2): https://heroes-battlegrounds.fandom.com/wiki/Update_Log
- Deepwoken Combat page (roll, roll cancel, air dash): https://deepwoken.fandom.com/wiki/Posture
- UBG Dash: https://untitledboxinggame.fandom.com/wiki/Dash ; Blox Fruits Dash: https://blox-fruits.fandom.com/wiki/Dash
- DevForum lead on shared front/back cooldown: https://devforum.roblox.com/t/4672287
- SMASH: [Q dash](../../SMASH%20Systems/Q%20dash.md), [Movement and speed tiers](../../SMASH%20Systems/Movement%20and%20speed%20tiers.md)

## Evidence limits
Distances are wiki estimates; "5 ground tiles" in HBG has no stud conversion.

## Next exercise
Measure SMASH's Q dash in studs and frames for the four hero kinds (speed, move, grapple, dash) and add a column to this matrix.

Related: [Track G index](INDEX.md) · [18 Front dash](18%20Front%20dash%20as%20a%20committal%20approach.md) · [19 Side and back dash](19%20Side%20and%20back%20dash%20as%20the%20evasive%20verb.md) · [24 Anti-run](24%20Anti-run%20pursuit%20rules.md)
