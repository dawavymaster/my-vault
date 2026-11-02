---
title: Magneto combat identity packet
tags: [research, hero-identity, combat, magneto, marvel, mvc]
date: 2026-10-25
status: researched-proposal
implementation: false
---

# Magneto combat identity packet

**Purpose:** Magneto controls the *battlefield's metal*. His kit should feel like the arena itself is turning against you, conducted by an old man who barely moves. Archetype: Zoner / Trapper.

## Identity anchor
The MvC wiki describes his power over all magnetism (and in some portrayals the wider electromagnetic spectrum), a nearly impenetrable magnetic force field, and his gameplay as a powerful, fast, fragile all-rounder with flight, an 8-way air dash and one of the fastest beams. UMvC3 specials: **Electromagnetic Disruptor**, **Hyper Gravitation** (pulls the opponent in), **Magnetic Blast**, **Force Field**, **Fatal Attraction**, **Repulsion**, **Reverse Polarity**, flight; hypers **Magnetic Tempest**, **Magnetic Shockwave** and level 3 **Gravity Squeeze**. A community mirror's MvC3 data gave EM Disruptor about 7 frames and Magnetic Blast about 14 frames at the lightest strength (search snippet). Sources: [MvC wiki, Magneto](https://marvelvscapcom.fandom.com/wiki/Magneto), [UMvC3 Marvel move list](https://marvelvscapcom.fandom.com/wiki/List_of_Marvel_moves_in_Ultimate_Marvel_vs._Capcom_3).

## Stance and body language
Regal, upright, cape heavy; floats rather than walks when possible. Gestures are slow and broad (arms rising to lift tonnes of metal), while the metal itself moves fast. Hands open, fingers spread. He never punches with conviction; his M1 pushes with force fields.

## Current SMASH kit (pre-scale)
X Ferrous Barrage (four metal shards orbit, then fire, 7 each, 11 s) · C Iron Maiden (plates clamp the target within 24 studs, lift and crush 26, held 1.2 s, blocking resists, 14 s) · V Polarity Shield (spinning scrap 3 s, deflects frontal blasts, 30% damage reduction, ends in a burst 12, 16 s) · G Magnetic Cataclysm (girders tear out of the circle, drag to the centre 1.6 s, collapse 46, 28 s) · RMB Magnetic Levitation (flight).

**Rule audit:** C's 1.2 s hold conflicts; plates clamp for 0.35 s, then the crush damage lands as they spring off.

## Key-by-key feel (proposal)
| Key | How it should feel |
|---|---|
| M1 | Caster-melee family: two force-field palm pushes, a sweeping arm that throws a small scrap piece, a two-hand repulsion burst. |
| X | Shards rip out of the floor (debris dust), orbit once (the tell), then fire one after another. The floor damage should stay for a few seconds (decal). |
| C | Plates fly in from the arena edges toward the target and clamp; short, brutal crush. |
| V | Scrap whirls around him; blasts from the front bounce off in sparks. |
| G | **Signature:** girders and plates tear out of the ground, a magnetic storm drags everyone in, then everything collapses into a spike. Drag and stun allowed. |
| RMB | Levitation, cape fluttering, small metal debris orbiting slowly. |

## Pose ledger ideas (R6)
1. **Regal float:** Root +0.4 / Torso upright, lean back 5° / Head chin up / both arms 20° side, palms down / Support none.
2. **Lift metal:** both arms rise 20° to 140° over 0.3 s, palms up / Torso lean back 10° / Head up 10°.
3. **Fire shards:** R arm 100° fwd, fingers spread / L arm 60° side / Torso yaw TT 15° / Hold 1f per shard.
4. **Crush (C):** R arm 90° fwd, palm closing to fist / Head on target / Hold 0.35 s.
5. **Cataclysm conduct:** both arms 160°, then sweep down to 40° (pulling the storm) / Torso lean fwd 10°.

## VFX palette
Metal debris carries the shape: dark steel chunks (flipbook particles) #4A4A52 with spark streaks #FFE0A0; the magnetic field is a thin purple shimmer #BA5AF5 on edges only. Dust plumes where metal rips out of the floor. Distinguish from Raven's purple shadow and Vegeta's purple ki by using metal as the primary carrier.

## Counterplay
- X: T shards orbit (0.4 s) · A strafe; each shard is straight.
- C: T plates fly in from the edges · A block (blocking resists the lift, per catalog).
- V: T scrap whirl · A attack from the side or back, or wait 3 s.
- G: T circle tears up · A leave before the drag starts.

## Cutscene beats (G)
1. Trigger: the magnetic storm drags the victim. 2. Commit: Magneto's helmet in low-angle close-up, cape billowing. 3. Displacement: the camera rises to show the arena's metal (rebar, cars, beams) lifting into the sky. 4. Escalation: girders strike, plates clamp, a car is hurled. 5. Signature image: Magneto floating centred, a sphere of metal debris around him. 6. Resolution: the mass collapses into a spike. 7. Handback: knockdown, debris raining down.

## Failure checklist
- [ ] Iron Maiden holds for 1.2 s.
- [ ] Metal debris appears from nowhere instead of tearing out of the arena.
- [ ] His effects are mostly purple glow rather than metal.
- [ ] He punches like a brawler.

## Sources and what was read
- [MvC wiki, Magneto](https://marvelvscapcom.fandom.com/wiki/Magneto): Abilities, Gameplay (community wiki).
- [UMvC3 Marvel move list](https://marvelvscapcom.fandom.com/wiki/List_of_Marvel_moves_in_Ultimate_Marvel_vs._Capcom_3): special and hyper names.
- Search snippet only: [srk.shib.live MvC3 Magneto](https://srk.shib.live/w/Marvel_vs_Capcom_3/Magneto) (page itself was bot-blocked; frame values are a lead).
- Vault: [hero note](../../SMASH%20Roster/Magneto.md), [earlier dossier](../../Quality%20Expansion/Characters/Magneto.md).

## Evidence limits and next exercise
No footage watched. **Exercise:** test whether debris that rips out of a specific map floor looks right on Metropolis (asphalt) and Kahndaq (sand/stone); the debris palette should match the map.

Related: [Track index](INDEX.md) · [Hero note](../../SMASH%20Roster/Magneto.md) · [Earlier dossier](../../Quality%20Expansion/Characters/Magneto.md) · [86 Mystic casters family](86%20Family%20-%20mystic%20casters.md) · [90 Roster matrix](90%20Roster%20differentiation%20matrix.md)
