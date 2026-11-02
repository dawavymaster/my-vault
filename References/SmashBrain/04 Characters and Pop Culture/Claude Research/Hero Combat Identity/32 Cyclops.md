---
title: Cyclops combat identity packet
tags: [research, hero-identity, combat, cyclops, marvel, mvc]
date: 2026-10-25
status: researched-proposal
implementation: false
---

# Cyclops combat identity packet

**Purpose:** Cyclops is a **tactician with a cannon in his face**: precise angles, ricochets and lanes. He should feel smart, not just powerful. Archetype: Zoner (lanes) / Counter (spacing).

## Identity anchor
The MvC wiki: optic blasts from his eyes powered by absorbed ambient energy; a childhood head injury means he can't shut them off, so he wears a ruby-quartz visor. He's the X-Men's field leader, a master tactician and pilot, with black belts in judo and aikido. His MvC2 moves: **Optic Blast**, **Gene Splice**, **Cyclone Kick**, **Optic Sweep**, **Neck Breaker Drop**, **Rapid Punch**, **Beam Throw**, and hypers **Mega Optic Blast** and **Super Optic Blast**. Sources: [MvC wiki, Cyclops](https://marvelvscapcom.fandom.com/wiki/Cyclops), [MvC2 move list](https://marvelvscapcom.fandom.com/wiki/Marvel_vs._Capcom_2:_New_Age_of_Heroes_move_list).

## Stance and body language
Disciplined soldier: upright, squared, two fingers at the visor before every blast. Judo/aikido means his melee is clean and redirective (throws and kicks, not haymakers). He looks at angles: a slight head turn toward a wall before a ricochet.

## Current SMASH kit (pre-scale)
X Optic Blast (wide beam 1.2 s, six hits of 5, shoves, 11 s) · C Ricochet Shot (narrow beam banks off walls up to three times, 24 then 12, 13 s) · V Visor Sweep (110° fan to 20 studs, 24, knockdown, 15 s) · G Full Aperture (visor off, 3.5-stud beam 1.6 s, trenches the ground, drives him back, 46, 28 s) · RMB Recoil Jump (blast the floor, ride 13 studs back, 10 where it lands).

**Rule audit:** V's knockdown conflicts; becomes a shove.

## Key-by-key feel (proposal)
| Key | How it should feel |
|---|---|
| M1 | Martial-artist family with judo: palm, low kick, Cyclone Kick (spinning), a short shoulder throw visual on hit 4 (no grab state; the target is pushed). |
| X | Two fingers to the visor (0.2 s), then a wide rectangular beam he steers, his body sliding back slightly from recoil. |
| C | **Signature:** a narrow beam that bounces; Cyclops visibly glances at the wall first. Mastery lives here. |
| V | Visor opens wider; a fan sweeps left to right. |
| G | Tears the visor off: a huge beam that trenches the ground and drives him backward (recoil is part of the fantasy). |
| RMB | Fires into the floor and rides the recoil back. |

## Pose ledger ideas (R6)
1. **Soldier idle:** Root 0 / Torso square / Head level / R arm 40° fwd, L arm 40° fwd (guard) / Support both.
2. **Visor touch:** R arm 160° fwd-up (two fingers at visor) / L arm 50° fwd / Head on target / Hold 0.2 s.
3. **Beam recoil:** Root travel −0.5 / Torso lean back 15° / legs braced R −25°, L +20° / Support both.
4. **Wall glance:** Head yaw 30° toward a wall for 3f before the C fires (an animation tell that teaches the ricochet).
5. **Full Aperture:** both arms 120° at the visor (pulling it off) then 60° side bracing / Torso lean back 20° / Root sliding back over 1.6 s.

## VFX palette
Core #FFE0E0, body #FF2F3E, edge #7A0010. **Rectangular** cross-section (wide flat beam) distinguishes him from Supergirl's thin twin beams. Ricochet impact sparks at each bounce plus a scorch decal.

## Counterplay
- X: T visor touch 0.2 s · A strafe; the beam turns slowly · W he's locked for 1.2 s.
- C: T wall glance · A don't stand in bounce lanes near walls.
- V: T visor widens · A get above or behind.
- G: T visor removal · A leave the lane.

## Cutscene beats (G)
1. Trigger: the Full Aperture beam. 2. Commit: close-up of the visor coming off, eyes shut, then open. 3. Displacement: the Danger Room-like grid space (original, no text). 4. Escalation: ricochet off three walls, judo throw, optic sweep. 5. Signature image: a single red beam filling the frame horizontally, Cyclops braced. 6. Resolution: beam shuts off, visor clicks back on. 7. Handback: knockdown, trench in the floor.

## Failure checklist
- [ ] The beam is round like Vegeta's or thin like Supergirl's.
- [ ] Ricochet angles are unpredictable (must be mirror reflections).
- [ ] V knocks down.
- [ ] No recoil on the beams (loses weight).

## Sources and what was read
- [MvC wiki, Cyclops](https://marvelvscapcom.fandom.com/wiki/Cyclops): Abilities (community wiki).
- [MvC2 move list](https://marvelvscapcom.fandom.com/wiki/Marvel_vs._Capcom_2:_New_Age_of_Heroes_move_list): move names.
- Vault: [hero note](../../SMASH%20Roster/Cyclops.md), [earlier dossier](../../Quality%20Expansion/Characters/Cyclops.md).

## Evidence limits and next exercise
No footage watched. **Exercise:** add the 3-frame wall glance to the C and test whether new players learn to read ricochets faster.

Related: [Track index](INDEX.md) · [Hero note](../../SMASH%20Roster/Cyclops.md) · [Earlier dossier](../../Quality%20Expansion/Characters/Cyclops.md) · [88 Beam users](88%20Family%20-%20beam%20users.md) · [90 Roster matrix](90%20Roster%20differentiation%20matrix.md)
