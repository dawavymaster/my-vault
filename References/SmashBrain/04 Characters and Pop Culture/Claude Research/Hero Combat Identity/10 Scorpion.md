---
title: Scorpion combat identity packet
tags: [research, hero-identity, combat, scorpion, mortal-kombat]
date: 2026-10-25
status: researched-proposal
implementation: false
---

# Scorpion combat identity packet

**Purpose:** make Scorpion feel like a disciplined hunter whose chain decides the fight, not a generic fire ninja. Archetype: Rushdown / Trapper ([03](03%20Archetype%20taxonomy%20for%20the%20roster.md)).

## Identity anchor
The selected continuity is Hanzo Hasashi, the Shirai Ryu spectre. The Mortal Kombat wiki describes his signature weapon as a kunai on a rope or chain (it compares it to the Chinese rope dart), his hellfire as the Netherrealm's fire which he's immune to, a skull (sometimes burning) under the mask, and teleporting "by thought". Later designs carry two swords on the back and scorpion-shaped hilts. His colours are yellow and black.

## Source move vocabulary
- **Spear:** the chain impales and pulls the opponent in for a free hit; it's the series' best-known move. In MK11 it starts in roughly 17 frames and is heavily punishable on block (about −65 per a community table). Enhanced versions throw two spears or ignite the chain.
- **Teleport punch / Hell Port:** vanish, reappear behind, strike. MK11's version takes about 23 frames and can miss a crouching opponent.
- **Hellfire:** fire summoned under the opponent, flaming-skull breath when unmasked, a fire aura.
- Source: [MK wiki, Hanzo Hasashi](https://mortalkombat.fandom.com/wiki/Hanzo_Hasashi); [Dashfight MK11 Scorpion](https://dashfight.com/mk11/characters/scorpion-462/guides).

## Stance and body language
Grounded and bladed, weight slightly back, the off hand forward as a guard, the throwing hand low by the coiled rope at the hip. Moves are short and decisive: little wind-up, then a sharp release. He doesn't bounce. Stillness between actions is part of the threat.

## Current SMASH kit (catalog, pre-scale cooldowns)
X Spear (30 studs, pull, 10 + 14 uppercut, 11 s) · C Teleport Punch (22 studs, 26, 13 s) · V Hell Fire (skull breath cone 14 studs, 22 + burn, 15 s) · G Netherrealm (portal chains bind, three teleport strikes, fire pillar, 46, 28 s) · RMB Hell Port (14-stud floor-portal dash, 7 s). Source: [hero note](../../SMASH%20Roster/Scorpion.md).

**Rule audit:** X says the target is "stunned" while hauled in. Under the [G-only rule](00%20Current%20combat%20rules%20as%20kit%20constraints.md) this becomes a 0.35 s hold, then drag; the uppercut is a launch.

## Key-by-key feel (proposal)
| Key | How it should feel |
|---|---|
| M1 | Martial-artist family: R palm, L knee, R spin hook-kick, L roundhouse. Only the 4th hit sheds hellfire embers from the foot. |
| X | **The whole identity.** Quick tell (0.25 s): throwing arm pulls back, the rope at the hip uncoils. The kunai flies visibly straight and fast. On hit, the rope snaps taut, 0.35 s hold, then Scorpion pivots and hauls; the uppercut meets the victim at chest height. On whiff, the rope reels back for 0.55 s with Scorpion exposed (the MK risk preserved). |
| C | Disappears into a collapsing column of fire at the origin, reappears behind the target 0.18 s later inside a floor ring of flame. The origin flame is the tell; turning around blocks it. |
| V | Committed: 0.35 s mask pull (left hand to face, head tips back), then a narrow fire cone. He's rooted while breathing; it's his most punishable move. |
| G | Keeps its bind and stun: chains from portals, three teleport cuts, a hellfire pillar. |
| RMB | Drops through a floor ring and rises from another; the only fully defensive tool. |

## Pose ledger ideas (R6, see [06 notation](06%20R6%20pose%20ledger%20notation%20for%20packets.md))
1. **Guard idle:** Root −0.2 / Torso yaw AT 20°, lean fwd 5° / Head on target / L arm 70° fwd open hand / R arm 25° side, hand at hip rope / R leg −15° / L leg +15° / Support both.
2. **Spear release extreme:** Root −0.3, travel +0.3 / Torso yaw TT 40°, lean fwd 15° / R arm 100° fwd (throw line) / L arm 40° back for counterbalance / L leg +30° (step) / R leg −25° / Support L / Hold 2f.
3. **Haul pivot:** Root −0.35 / Torso yaw AT 50° (turning away to pull) / R arm 60° back-side (rope taut over shoulder) / L arm 45° fwd / Support R / Hold 3f while the victim travels.
4. **Uppercut contact:** Root +0.2 / Torso lean back 10°, yaw TT 20° / R arm 170° up-fwd / L arm 30° down / L leg +20° / Support L (toe) / Hold 2f + hitstop.
5. **Mask-off breath:** Root 0 / Torso lean back 15° / Head tilt back 20° then snap forward / L arm 120° to face (mask) then 40° side / R arm 30° side, fist / Support both.
6. **Teleport arrival:** Root −0.5 (lands crouched) / Torso yaw TT 30° / R arm 90° fwd fist already extended / Support both / Hold 2f, then the punch.

## VFX palette (non-mesh)
Core #FFF2B0, body #FF8A1F, edge smoke #3A1206. Rope as a Beam with a dark braided texture; kunai is a mesh prop. Fire rises from floor rings (flipbook flame plus ember particles); skull breath is a narrow cone, not a sphere. Don't let fire swallow the yellow costume: keep a dark gap around the body. See [05 colours](05%20VFX%20colour%20language%20and%20collisions.md).

## Counterplay ([07 grammar](07%20Counterplay%20grammar.md))
- X: T 0.25 s arm draw and rope uncoil · A sidestep or block (blocking stops the pull) · W 0.55 s exposed reel-back · P free M1 string.
- C: T fire column at origin · A turn and block · W lands committed · I no.
- V: T 0.35 s mask pull · A step out of the cone sideways · W rooted 0.9 s.
- G: T portals open under the target · A leave the circle before chains rise.

## Cutscene beats (G, original)
1. Trigger: a chain from a floor portal binds the victim's wrist. 2. Commit: Scorpion pulls his mask low, eyes white, rope taut between them. 3. Displacement: both drop through the portal into a dim stone courtyard with fire channels. 4. Escalation: three teleport strikes from three directions, each arriving from a different fire ring. 5. Signature image: unmasked skull, hellfire breath lighting the courtyard from below. 6. Resolution: pillar of hellfire from the floor. 7. Handback: victim falls out of a portal onto the arena, knocked down.

## Failure checklist
- [ ] The spear holds the target for longer than 0.35 s.
- [ ] The rope is slack while visibly pulling someone.
- [ ] The rope passes through Scorpion's torso during the haul.
- [ ] The teleport has no origin tell.
- [ ] Fire covers the body so the silhouette disappears.
- [ ] Any texture shows written words (no catchphrase decals).

## Sources and what was read
- [MK wiki, Hanzo Hasashi](https://mortalkombat.fandom.com/wiki/Hanzo_Hasashi) via the Fandom API: Appearance, Powers and Abilities, Signature Moves sections (community wiki).
- [Dashfight MK11 Scorpion](https://dashfight.com/mk11/characters/scorpion-462/guides): special-move frame table (community; values not verified in game).
- Vault: [hero note](../../SMASH%20Roster/Scorpion.md), [earlier dossier](../../Quality%20Expansion/Characters/Scorpion.md) (which links the official MK30 profile).

## Evidence limits and next exercise
No gameplay footage was watched; poses are original proposals. **Exercise:** block out the X in Eclipse with the 0.35 s hold and the 0.55 s whiff reel-back; record a normal-speed hit and a whiff from the gameplay camera and check that the rope is taut on every pull frame.

Related: [Track index](INDEX.md) · [Hero note](../../SMASH%20Roster/Scorpion.md) · [Earlier dossier](../../Quality%20Expansion/Characters/Scorpion.md) · [81 Fire and chain family](81%20Family%20-%20fire%20and%20chain%20users.md) · [90 Roster matrix](90%20Roster%20differentiation%20matrix.md)
