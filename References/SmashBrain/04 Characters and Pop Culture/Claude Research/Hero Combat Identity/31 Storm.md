---
title: Storm combat identity packet
tags: [research, hero-identity, combat, storm, marvel, mvc]
date: 2026-10-25
status: researched-proposal
implementation: false
---

# Storm combat identity packet

**Purpose:** Storm commands weather, so her kit should change the *air* of the arena: wind first, then lightning. She's a goddess hovering above the fight. Archetype: Zoner / Skirmisher.

## Identity anchor
The MvC wiki describes Storm as an Omega-level mutant controlling weather (rain, wind, lightning, ocean currents) and also a seasoned martial artist. Gameplay: versatile, able to play aggressively or defensively, keeping opponents away with Whirlwind and Typhoon, with flight; her hypers are among the strongest but she needs meter. UMvC3 specials: **Whirlwind**, **Double Typhoon**, **Lightning Attack**, **Lightning Sphere**, **Fair Wind**, **Foul Wind**, flight; hypers **Ice Storm**, **Lightning Storm**, **Elemental Rage**. Sources: [MvC wiki, Storm](https://marvelvscapcom.fandom.com/wiki/Storm), [UMvC3 move list](https://marvelvscapcom.fandom.com/wiki/List_of_Marvel_moves_in_Ultimate_Marvel_vs._Capcom_3).

## Stance and body language
Floating with the cape spread like wings, arms raised to the sky to call weather. Eyes go white when powers activate. Her movement drifts (Fair/Foul Wind is literally drifting on wind). She's graceful, never strained.

## Current SMASH kit (pre-scale)
X Chain Lightning (20 to the target within 32 studs, forks to two more for 8, 10 s) · C Cyclone (tall tornado travels 30 studs, drags, three hits of 8, tosses up, 13 s) · V Gale Force (18-stud wind cone, throws far back, knocks down, 20, 15 s) · G Thunderhead (storm cell slows, seven walking strikes, colossal bolt 34, 28 s) · RMB Winds Ascendant (flight).

**Rule audit:** V's knockdown conflicts; becomes long knockback.

## Key-by-key feel (proposal)
| Key | How it should feel |
|---|---|
| M1 | Martial-artist family with wind: palm, kick, spinning back kick, two-palm wind burst (she's a trained fighter, per the wiki). |
| X | Raises a hand; lightning comes down from a small cloud above her hand and forks to targets. Lightning is the *result* of weather, not a hand beam. |
| C | **Signature:** a tornado spins up in front of her and travels, dragging people in (drag is allowed), then lifts them. |
| V | Arms sweep; a wide visible cone of wind and leaves shoves everyone back. |
| G | Sky darkens, rain and hail slow, strikes walk around the circle, the colossal bolt. |
| RMB | Wind lifts her; cape catches the air. |

## Pose ledger ideas (R6)
1. **Hover idle:** Root +0.6 / Torso upright / both arms 60° side (cape spread) / Head level, eyes white on ability use / legs together −5° / Support none.
2. **Call lightning:** R arm 170° (up) / L arm 40° side / Head up 15° / Hold 4f.
3. **Cyclone spin-up:** both arms circling 90° side to front in a 0.3 s loop / Torso yaw rotating 30° / Root +0.2.
4. **Gale sweep:** both arms swing from 90° side to 90° fwd / Torso lean fwd 10° / Hold 2f.
5. **Storm summon (G):** both arms 170° spread / Head up 30° / Root +1.0.

## VFX palette
Core #FFFFFF, body #D9ECFF lightning; cloud and rain #4A5566, wind streaks white at 30% transparency, leaves and dust. Weather comes first, lightning last ([05 colours](05%20VFX%20colour%20language%20and%20collisions.md)).

## Counterplay
- X: T small cloud forms over her hand · A spread out from allies (forking) or break line.
- C: T tornado spawns and travels slowly · A move perpendicular.
- V: T arm sweep · A get behind or out of 18 studs.
- G: T sky darkens · A leave the circle.

## Cutscene beats (G)
1. Trigger: the storm cell catches the victim. 2. Commit: Storm's eyes turn white, hair and cape whipping. 3. Displacement: the camera rises above the clouds into a storm system. 4. Escalation: tornado lift, hail, lightning fork. 5. Signature image: Storm in the eye of the storm, arms raised, lightning all around. 6. Resolution: the colossal bolt. 7. Handback: knockdown, rain fading.

## Failure checklist
- [ ] Lightning fires from her hands like Raiden's.
- [ ] Gale Force knocks down.
- [ ] The tornado has no visible drag area.
- [ ] Rain effects stay on after the G ends.

## Sources and what was read
- [MvC wiki, Storm](https://marvelvscapcom.fandom.com/wiki/Storm): Abilities, Gameplay (community wiki).
- [UMvC3 move list](https://marvelvscapcom.fandom.com/wiki/List_of_Marvel_moves_in_Ultimate_Marvel_vs._Capcom_3): move names.
- Vault: [hero note](../../SMASH%20Roster/Storm.md), [earlier dossier](../../Quality%20Expansion/Characters/Storm.md).

## Evidence limits and next exercise
No footage watched. **Exercise:** test the C tornado's drag radius readability; draw the drag area on the ground with swirling dust.

Related: [Track index](INDEX.md) · [Hero note](../../SMASH%20Roster/Storm.md) · [Earlier dossier](../../Quality%20Expansion/Characters/Storm.md) · [80 Lightning family](80%20Family%20-%20lightning%20users.md) · [90 Roster matrix](90%20Roster%20differentiation%20matrix.md)
