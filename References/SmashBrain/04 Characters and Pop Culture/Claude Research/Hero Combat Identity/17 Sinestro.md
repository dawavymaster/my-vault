---
title: Sinestro combat identity packet
tags: [research, hero-identity, combat, sinestro, dc, injustice, lantern]
date: 2026-10-25
status: researched-proposal
implementation: false
---

# Sinestro combat identity packet

**Purpose:** Sinestro must not feel like a yellow Green Lantern. Green Lantern builds heroic tools; Sinestro builds **weapons that frighten**: spiders, jaws, meteors, cages. Archetype: Zoner / Trapper.

## Identity anchor
The official DC page quotes the Sinestro Corps oath ([dc.com](https://www.dc.com/characters/sinestro)). Injustice specials: **Fear Blasts** (orb constructs), **Impact Event** (a meteor construct called down), **Arachnid Sting** (four spider-limb constructs from his back, one uppercuts), **Axe of Terror** (an axe construct behind the opponent rushes back to his hand), **Final Shackles**. Trait **Become Your Fears** charges a fear construct that fires bouncing blasts. His grab impales the opponent with the spider limbs; his super uses a shield construct, a space portal, asteroids and a laser cannon. Source: [Injustice wiki, Sinestro](https://injustice.fandom.com/wiki/Sinestro).

## Stance and body language
Tall, rigid, aristocratic; one hand behind his back, the ring hand forward. Thin, precise gestures (a flick of two fingers to fire). He smiles when constructs hit. Compared to Hal Jordan's punches, Sinestro rarely touches people: the constructs do.

## Current SMASH kit (pre-scale)
X Fear Gatling (yellow minigun construct, eight rounds, 11 s) · C Parallax Jaws (serrated jaws from the ground, bite and slow, warning ring, 14 s) · V Fear Cage (cage roots, bars stab, 16 s) · G Parallax Unleashed (fear entity swoops through a line, scream burst, 28 s) · RMB Lantern Flight.

**Rule audit:** V root must be ≤0.35 s; then it becomes a damaging ring.

## Key-by-key feel (proposal)
| Key | How it should feel |
|---|---|
| M1 | Caster-melee family, cruel: backhand with ring hand, palm with construct spike, knee, construct spider limb jab (hit 4). |
| X | Ring arm forms the gatling; spent shells of light spill. Precise and mechanical. |
| C | Warning ring 0.5 s, then jaws snap up from below. The best "fear" move because the victim sees teeth coming. |
| V | Cage slams around the target (0.35 s hold) then bars stab inward; the cage stays as a damaging ring for 1.5 s that the victim walks out of. |
| G | Parallax: a giant insect-like fear entity uncoils from the ring and swoops along a line; screams on impact. Stun/knockdown allowed. |
| RMB | Flight trailing yellow light. |

**Construct rule:** see the [open question in 05](05%20VFX%20colour%20language%20and%20collisions.md). Until the owner says otherwise, build constructs as Beam outlines with particle fill (non-mesh), sharp and jagged, while Green Lantern's stay mesh.

## Pose ledger ideas (R6)
1. **Aristocrat idle:** Root 0 / Torso upright, yaw AT 15° / Head chin up / L arm 40° back (hand behind back) / R arm 60° fwd, ring forward / Support both.
2. **Two-finger fire:** R arm 90° fwd / L still behind back / Torso yaw TT 10° / Hold 1f per shot.
3. **Jaws summon:** R arm 45° fwd-down, palm down / Head on the warning ring / Hold through 0.5 s.
4. **Cage slam:** R arm 150° then 70° (closing fist) / Torso lean fwd 10°.
5. **Parallax release:** both arms 110° spread / Head back 15° / Torso lean back 15°.

## VFX palette
Core #FFFFF0, body #FFCD2B, edge #6A4A00. Shapes: serrated, insectile, spiked; never rounded tools (rounded is Green Lantern's language).

## Counterplay
- X: T gatling forms 0.3 s · A break line.
- C: T 0.5 s ring · A step off.
- V: T aimed at whoever he's looking at · A break eye contact by moving behind cover.
- G: T entity uncoils 0.8 s · A move perpendicular to its line.

## Cutscene beats (G)
1. Trigger: Parallax swoops through the victim. 2. Commit: Sinestro's ring blazes, his face lit yellow from below. 3. Displacement: the victim is dragged into a yellow-lit void with Qward-like spires (original geometry, not copied). 4. Escalation: spider limbs, jaws, cage. 5. Signature image: Parallax's huge shape coiling behind Sinestro, eyes on the victim. 6. Resolution: the scream burst. 7. Handback: knockdown in the arena.

## Failure checklist
- [ ] Constructs are rounded tools (reads as Green Lantern).
- [ ] Constructs are mesh without owner approval.
- [ ] V holds over 0.35 s.
- [ ] He punches like Hal instead of letting constructs work.

## Sources and what was read
- [Injustice wiki, Sinestro](https://injustice.fandom.com/wiki/Sinestro): Special Moves, Character Trait, Other Moves, Super Move (community wiki).
- [dc.com Sinestro](https://www.dc.com/characters/sinestro): meta description (official; the oath text is not reproduced here).
- Vault: [hero note](../../SMASH%20Roster/Sinestro.md), [Green Lantern note](../../SMASH%20Roster/Green%20Lantern.md), [earlier dossier](../../Quality%20Expansion/Characters/Sinestro.md).

## Evidence limits and next exercise
No footage watched. **Exercise:** sketch three construct silhouettes for Sinestro and three for Green Lantern and ask a tester to sort them; serrated vs. rounded should sort without colour.

Related: [Track index](INDEX.md) · [Hero note](../../SMASH%20Roster/Sinestro.md) · [Earlier dossier](../../Quality%20Expansion/Characters/Sinestro.md) · [Lantern energy recipe (track D)](../../../03%20VFX/Claude%20Research/Nonmesh%20VFX%20Craft/37%20Recipe%20lantern%20energy.md) · [90 Roster matrix](90%20Roster%20differentiation%20matrix.md)
