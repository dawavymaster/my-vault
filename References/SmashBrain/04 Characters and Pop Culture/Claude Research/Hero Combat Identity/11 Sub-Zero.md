---
title: Sub-Zero combat identity packet
tags: [research, hero-identity, combat, sub-zero, mortal-kombat]
date: 2026-10-25
status: researched-proposal
implementation: false
---

# Sub-Zero combat identity packet

**Purpose:** Sub-Zero's fighting-game identity is freezing people. SMASH forbids freezes outside G, so this packet rebuilds him as a **ground-controlling cryomancer**: slow zones, statues and terrain. Archetype: Trapper / Zoner.

## Identity anchor
Kuai Liang, Grandmaster of the Lin Kuei (the hero note's title is "Grandmaster Cryomancer"). The MK wiki's signature-move list: Ice Ball (freezes for a free hit; in early games a second ball bounced back and froze him), Slide (freezes the soles of his feet to slide into a sweep), Ground Ice (a frozen patch that makes the victim slip, unblockable in MK11), and Ice Clone (an ice copy that freezes whoever touches it). His look is the blue-and-black Lin Kuei uniform with a mask.

## Source move vocabulary
Freeze projectile, ice clone, slide, floor ice, ice weapons (later games). Control is the throughline: every move sets up "a free hit". Source: [MK wiki, Kuai Liang](https://mortalkombat.fandom.com/wiki/Kuai_Liang).

## Stance and body language
Upright and calm, a cold economy of motion. Hands do the work: palms meet and part, frost gathers between them. He plants and lets the ice travel; he isn't a chaser. Contrast with Scorpion's aggressive forward step: Sub-Zero shifts back and sideways.

## Current SMASH kit (catalog, pre-scale)
X Ice Ball (22, frozen 1.3 s, 11 s) · C Ice Klone (hop back 8, statue freezes first toucher 1.2 s, 18, 14 s) · V Ground Freeze (16-stud aim, 9 wide, 50% slow 2.5 s then spikes 22, 15 s) · G Absolute Zero (blizzard circle, flash-freeze stun 1.2 s, shatter 36, 28 s) · RMB Ice Slide (15 studs, trip "short knockdown", 7 s).

**Rule audit:** X freeze, C freeze and RMB knockdown all conflict ([02 audit](02%20Control-denial%20audit%20of%20catalog%20moves.md)).

## Key-by-key feel (proposal)
| Key | How it should feel |
|---|---|
| M1 | Martial-artist family, cleaner and colder than Scorpion: palm, palm, low sweep-kick (visual only, no trip), rising knee. Frost puff on each contact; the 4th leaves a frost handprint decal for 1 s. |
| X | Ice Ball becomes **Frostbite**: a fast blue orb (Quick band) that coats the target in frost: 40% slow for 1.5 s and a visible frost layer on the R6 parts. If the owner rules a ≤0.35 s hit-hitch acceptable as a "grab freeze", add a 0.25 s flash-freeze; otherwise slow only. |
| C | Ice Klone: hops back, leaves a statue. When an enemy comes within 4 studs, the statue **shatters into a slow field** (6-stud radius, 30% slow, 18 damage). It's a zoning wall that punishes chasers. |
| V | Ground Freeze stays as written: it's already slow-plus-delayed-spikes, the perfect trapper move. Spikes are a launch, not a knockdown. |
| G | Absolute Zero keeps the real freeze: the only place he freezes anyone. That makes his G feel like the payoff of the whole kit. |
| RMB | Ice Slide: a ribbon of ice he skates along; anyone in the path is bumped aside (knockback) and slowed 20%. |

**Identity summary:** X slows, C walls, V traps, G freezes. Every move leaves ice on the ground, so the arena around Sub-Zero visibly becomes his.

## Pose ledger ideas (R6)
1. **Guard idle:** Root −0.1 / Torso yaw AT 15° / Head on target / R arm 50° fwd, L arm 50° fwd (palms near each other, frost between) / legs shoulder width, R leg −10° / Support both.
2. **Ice Ball charge:** Root −0.25 / Torso yaw AT 35° (wind back) / both arms 70° to the side-back, hands together at hip level / Hold 4f.
3. **Ice Ball release:** Root −0.2, travel +0.2 / Torso yaw TT 30° / both arms 95° fwd, palms out / L leg +25° / Support L / Hold 2f.
4. **Klone hop:** Root +0.3, travel −8 studs over 0.3 s / Torso lean back 10° / arms 40° fwd / both legs +15° (tucked) / Support none.
5. **Ground Freeze slam:** Root −0.5 / Torso lean fwd 30° / R arm 150° then 20° (palm slams toward the floor) / L arm 60° side / R leg +40° / Support both.

## VFX palette (non-mesh)
Core #FFFFFF, body #79DCFF, edge #2A6AA0 fog. Frost is small sharp particles plus low-lying fog sheets; ice spikes on V are the one solid shape question: shards can be flipbook particles oriented upward with Squash, keeping the non-mesh rule. The statue is a translucent duplicate of his R6 body (a model, not an effect, like Flash's clones). See the [ice recipe (track D)](../../../03%20VFX/Claude%20Research/Nonmesh%20VFX%20Craft/39%20Recipe%20ice%20and%20frost.md).

## Counterplay
- X: T orb travel time · A strafe · W 0.4 s recovery.
- C: T statue is visible · A don't chase into it; ranged attacks shatter it early (proposal).
- V: T frost patch appears 0.5 s before spikes · A leave the patch.
- G: T blizzard circle marker · A exit before the flash-freeze.

## Cutscene beats (G)
1. Trigger: the blizzard circle catches the target. 2. Commit: Sub-Zero brings palms together, breath visible. 3. Displacement: the arena whites out into a frozen Lin Kuei temple courtyard. 4. Escalation: ice clone strikes from the left, then the right. 5. Signature image: the victim fully encased in ice, Sub-Zero's reflection in it. 6. Resolution: one palm strike shatters the ice. 7. Handback: victim on the floor in the arena, frost fog clearing.

## Failure checklist
- [ ] Any non-G move freezes.
- [ ] The slow has no visual (players can't tell why they're slow).
- [ ] Frost fog obscures the floor so other heroes' ground warnings vanish.
- [ ] The statue looks identical to the real Sub-Zero (players attack the wrong one forever); give it an ice tint.
- [ ] He becomes a pure projectile hero with no ground ownership.

## Sources and what was read
- [MK wiki, Kuai Liang](https://mortalkombat.fandom.com/wiki/Kuai_Liang): Combat Characteristics as Sub-Zero, Signature Moves (community wiki).
- Vault: [hero note](../../SMASH%20Roster/Sub-Zero.md), [earlier dossier](../../Quality%20Expansion/Characters/Sub-Zero.md).
- MK11/MK1 Sub-Zero frame data was not reachable (SuperCombo mirrors were bot-blocked).

## Evidence limits and next exercise
No footage watched. **Exercise:** prototype the X slow with a frost material layer on R6 parts and test whether a victim notices the slow within one second without reading the UI.

Related: [Track index](INDEX.md) · [Hero note](../../SMASH%20Roster/Sub-Zero.md) · [Earlier dossier](../../Quality%20Expansion/Characters/Sub-Zero.md) · [10 Scorpion](10%20Scorpion.md) · [90 Roster matrix](90%20Roster%20differentiation%20matrix.md)
