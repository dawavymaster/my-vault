---
title: "Proposed tuning sheet to test"
tags: [research, battlegrounds, genre, tuning, numbers, proposal, smash]
date: 2026-10-25
---
# Proposed tuning sheet to test

**Purpose.** One table of starting numbers for every proposal in Track G, with the genre reference and the SMASH current value, so a future authorised test pass has a single sheet. Read this before setting any value in a test place. None of these are approved or live.

## Sheet
| Parameter | SMASH now | Genre reference | Proposed test value | Owner decision? |
|---|---|---|---|---|
| M1 hitstun | 0.3 s | JJS ~0.75 s | keep 0.3 s | already decided |
| Post-combo pause | 1.1 s | JJS/TSB 2 s downtime | keep 1.1 s | already decided |
| Attacker recovery on blocked M1 | not recorded | JJS doubles endlag | +0.15 s | no (tuning) |
| Block angle | not recorded | TSB/JJS front only (<180°) | 180° front | yes |
| Walk speed while blocking | not recorded | JJS slowed | 60 % of walk | yes |
| Guard break after repeated blocks | none | Deepwoken 1.05 s break | 6 blocked hits in 3 s → 0.35 s stagger | yes (control denial) |
| Parry window | 0.18 s | perfect-block windows unpublished | keep | already decided |
| Parry stun on attacker | 0.35 s | Deepwoken: parry cancels the action | keep | already decided |
| Parry lockout after success | none | Deepwoken resets cooldown (opposite) | 0.5 s | no |
| Q cooldown | 2 s | JJS side 2 s, front 6 s | keep 2 s | already decided |
| Q M1-only invulnerability | none stated | TSB back dash invulnerable; JJS 1 s after cancel | first 0.12 s | yes |
| Q startup-cancel of X/C/V | none | JJS side dash during startup | first 0.1 s, half cooldown refund | yes |
| M1 feint | none | Deepwoken M2 feint; UBG M2+M1 | first 0.12 s of M1, 1.5 s cooldown | yes (RMB) |
| Anti-gank burst trigger | none | JJS 2+ attackers in 1.75 s | same | yes |
| Burst effect | none | JJS heal 10 HP + evasive refill | push 8 studs, +10 % HP | yes |
| KO credit | not recorded | JJS: top damage dealer | top damage in last 8 s | no (fairness) |
| KO heal | not recorded | HBG kill heal; Blox Fruits 20-30 % | +20 % HP | yes |
| Cooldown reduction on KO | none | HBG full reset | -3 s on X/C/V | yes |
| Ultimate charge from damage taken | 0 | JJS escapes fill on damage taken | 25 % of dealt rate | yes |
| Ultimate charge from bots | not recorded | HBG dummy gives 50 % | 50 % | yes |
| Hero switch with charge | not recorded | JJS wipes, HBG -25 % | -25 % | yes |
| G targeting startup before cutscene | per hero | HBG dodge windows; JJS domain 1.25 s cast | 0.4-0.6 s readable tell | yes |
| Wake-up protection after a G knockdown | not recorded | JJS 0.5 s, HBG 0.6 s | 0.5 s melee-stun immunity + highlight | no (fairness) |
| Directional influence on non-G knockback | none | JJS ~5 studs | 15 % of push speed | no |
| Input buffer | not recorded | JJS 0.25 s buffer on one move | 0.2 s for M1 and abilities | no |
| Damage scaling | none | glossary standard | -10 %/hit after 6th, floor 50 % | no |
| Low-HP sprint slowdown | none | JJS to 90 %, HBG slower | -10 % below 25 % HP | yes |

## How to test, in my words
Change one row at a time in a private test place (never live without owner approval), run the matching exercise from the linked note, and record before/after in the hero or system note. Many rows touch control denial or shared movement speed, which the owner rules on.

## Failure checklist
- [ ] A value goes live without the owner decision column being satisfied.
- [ ] Several rows change in one test.
- [ ] "Not recorded" values are not filled in before changing them.
- [ ] Any test value exceeds the owner's caps (0.3 s M1, 0.35 s parry/grab).

## Sources
Each row's genre reference comes from the matrices [04](04%20Matrix%20-%20M1%20chain%20specifications.md)-[08](08%20Matrix%20-%20ultimate%20and%20awakening%20systems.md) and deep dives [12](12%20M1%20four-hit%20chain%20anatomy.md)-[36](36%20Health%20regen%20low-HP%20speed%20and%20kill%20rewards.md). SMASH values from [Camera and controls](../../SMASH%20Systems/Camera%20and%20controls.md), [Q dash](../../SMASH%20Systems/Q%20dash.md) and [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md).

## Evidence limits
Every proposed value is a starting guess anchored on wiki numbers.

## Next exercise
Fill all "not recorded" cells from live config in a read-only Studio session (when authorised) before any test changes.

Related: [Track G index](INDEX.md) · [61 Adopt](61%20What%20Smash%20Universe%20should%20adopt.md) · [50 Balance patterns](50%20Balance%20patterns%20read%20from%20patch%20notes.md) · [66 Design prompt pack](66%20Prompt%20pack%20-%20designing%20genre-correct%20combat.md)
