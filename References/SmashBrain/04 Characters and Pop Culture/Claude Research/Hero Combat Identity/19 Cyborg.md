---
title: Cyborg combat identity packet
tags: [research, hero-identity, combat, cyborg, dc, injustice]
date: 2026-10-25
status: researched-proposal
implementation: false
---

# Cyborg combat identity packet

**Purpose:** Cyborg is **planted artillery that transforms**. Every move should show machinery reconfiguring: an arm unfolding into a cannon, a shoulder pod opening, thrusters firing. Archetype: Zoner (planted) / Juggernaut.

## Identity anchor
DC's page: part man, part machine, a former Teen Titan and current Justice Leaguer who struggles to keep his humanity with each upgrade ([dc.com](https://www.dc.com/characters/cyborg)). Injustice specials: **Nova Blaster** (arm cannon orb, also in the air), **Power Fist** (arm becomes a huge mechanical fist, uppercut), **Techno Tackle**, **Sonic Disruptor** (sonic waves from the arm, also upward), **Target Acquired** (two steerable missiles). Trait **Repair Circuit** heals while held. His super punches with an enlarged fist, then his upper body becomes a giant laser cannon. Source: [Injustice wiki, Cyborg](https://injustice.fandom.com/wiki/Cyborg).

## Stance and body language
Square, wide, heavy-footed but not slow. Mechanical precision in the arms, human looseness in the shoulders (he's still a person). Before firing, he plants: feet set, shoulders square. After firing, servo-steam vents.

## Current SMASH kit (pre-scale)
X Sonic Cannon (continuous beam 1.4 s, seven ticks of 4, 12 s) · C Piston Rush (22-stud boost into piston uppercut, 26, launch, 12 s) · V Micro-Missile Salvo (four curving missiles, 6.5 each, 15 s) · G BOOYAH! (plant, both arms become one cannon, 1.2 s charge with cracking floor, wide blast 46, knockdown, breaks cover, 28 s) · RMB Vector Boost (17-stud jet dodge, 6 s).

No rule conflicts in text.

## Key-by-key feel (proposal)
| Key | How it should feel |
|---|---|
| M1 | Tech/servo family: arm-cannon butt strike, servo hook, knee, piston punch that hisses steam. |
| X | The forearm visibly unfolds (prop swap with a 0.2 s transform), then a beam of sound rings, not lightning. He steers it slowly. |
| C | Back thrusters ignite, he boosts, the right arm becomes a piston fist and fires on contact. |
| V | Shoulder pod opens, four missiles arc in from above toward the aim point. |
| G | **Signature:** the 1.2 s charge with the floor cracking is the most readable warning in the roster. The voice line carries the catchphrase; no text in textures. |
| RMB | Thruster dodge with jet wash on the floor. |

## Pose ledger ideas (R6)
1. **Planted idle:** Root −0.1 / Torso square to target / arms 30° fwd / legs wide −10°/+10° / Support both.
2. **Cannon brace:** R arm 90° fwd (cannon) / L arm 80° fwd, hand under the cannon / Torso lean fwd 10° / Root −0.2 / Support both.
3. **Piston contact:** Root +0.3 / R arm 160° / Torso lean back 10° / Support L toe.
4. **Missile pod:** Torso lean back 5° / Head on target / arms 20° side (pod is on the shoulder) / Hold 3f.
5. **BOOYAH charge:** both arms 90° fwd locked together / Root −0.4 / Torso lean fwd 20° / Hold 1.2 s with a 1° vibration.

## VFX palette
Core #FFFFFF, body #A8EEFF, edge #2D6FA0. Sound is concentric **rings** travelling along the beam (Beam texture with scrolling rings plus ring particles), never branching lightning. Steam vents: white puffs. Thrusters: blue-white flame trails.

## Counterplay
- X: T arm unfolds 0.2 s · A get behind cover; the beam turns slowly · W he's planted for 1.4 s.
- C: T thruster flare · A sidestep.
- V: T pod opens · A keep moving (missiles curve to a point, not a person).
- G: T 1.2 s charge, cracking floor · A leave the line; cover doesn't help (it breaks cover).

## Cutscene beats (G)
1. Trigger: the sonic blast hits. 2. Commit: close-up of the red eye targeting reticle (shapes only). 3. Displacement: a boom tube opens behind the victim (the Injustice idea of a portal; build an original swirl). 4. Escalation: power fist, missiles, sonic wave. 5. Signature image: the upper body reconfigured into a giant cannon, glowing. 6. Resolution: full blast. 7. Handback: knockdown, steam venting.

## Failure checklist
- [ ] The cannon appears without a transformation beat.
- [ ] His beam looks like lightning or like Cyclops's beam.
- [ ] HUD/targeting overlays contain text.
- [ ] He moves like a robot (the Terminator owns that); keep human shoulder motion.

## Sources and what was read
- [Injustice wiki, Cyborg](https://injustice.fandom.com/wiki/Cyborg): Personality, Special Moves, Character Trait, Super Move (community wiki).
- [dc.com Cyborg](https://www.dc.com/characters/cyborg): meta description (official).
- Vault: [hero note](../../SMASH%20Roster/Cyborg.md), [earlier dossier](../../Quality%20Expansion/Characters/Cyborg.md).

## Evidence limits and next exercise
No footage watched. **Exercise:** test whether the 0.2 s arm transform is visible from behind at gameplay distance; if not, add a bright seam flash along the forearm.

Related: [Track index](INDEX.md) · [Hero note](../../SMASH%20Roster/Cyborg.md) · [Earlier dossier](../../Quality%20Expansion/Characters/Cyborg.md) · [88 Beam users](88%20Family%20-%20beam%20users.md) · [90 Roster matrix](90%20Roster%20differentiation%20matrix.md)
