---
title: Doomsday combat identity packet
tags: [research, hero-identity, combat, doomsday, dc, injustice]
date: 2026-10-25
status: researched-proposal
implementation: false
---

# Doomsday combat identity packet

**Purpose:** Doomsday is a **living extinction event**: no technique, only mass and adaptation. He should feel like the floor is in danger every time he moves. Archetype: Juggernaut / Grappler.

## Identity anchor
DC's page: a weapon crafted in extreme conditions, an unstoppable force of destruction ([dc.com](https://www.dc.com/characters/doomsday)). Injustice specials: **Air Snatch** (grabs an airborne foe and slams them across his shoulders), **Venom** (shoulder ram) and **Upward Venom**, **Earth Shake** (fist into the ground, shockwave), **Supernova** (leaps skyward and comes down shoulder-first). His trait **Doom to All** turns his body to hardened rock: near invulnerable, projectiles ineffective, throws cancelled. His super punches the victim through the Earth and back. Source: [Injustice wiki, Doomsday](https://injustice.fandom.com/wiki/Doomsday).

## Stance and body language
Hunched, shoulders forward, arms hanging low and wide, head pushed forward. Breathing is visible (big torso rise). He walks like a gorilla-tank, knuckles nearly dragging. No finesse: every strike is a full-body shove. Use the heavy class from [track A 33](../../../02%20R6%20Animation/Claude%20Research/R6%20Combat%20Animation/33%20Character%20weight%20classes%20as%20timing%20multipliers.md): longest anticipation share, biggest settle.

## Current SMASH kit (pre-scale)
X Bone Eruption (punch the ground, bone spikes 24 studs, launch, 11 s) · C Extinction Stomp (10-stud quake, knocks everyone down, 14 s) · V Adaptation (5 s: 35% less damage, 15% more damage, roar shove, 16 s) · G Doomsday Leap (meteor landing on a circle, 28 s) · RMB Juggernaut Charge (16-stud plough).

**Rule audit:** C's knockdown conflicts. Proposal: the quake pops targets up a little (launch) and slows 30% for 1 s.

## Key-by-key feel (proposal)
| Key | How it should feel |
|---|---|
| M1 | Brawler-heavy family: R hammer-swing, L hook, R shoulder ram, two-fist overhead smash. Camera trauma slightly higher on hit 4. |
| X | Raises fist (0.35 s, the biggest wind-up in the kit), punches the floor, spikes erupt in a travelling line. |
| C | Rears back on one leg (0.4 s), stamps; the ground cracks in a ring and rocks jump. |
| V | **Signature:** roar, bone spikes split out of arms and back (prop meshes extending), the body visibly grows more dangerous. This mirrors the Injustice trait idea of becoming rock-hard, adapted as damage reduction. |
| G | Leap into the sky, meteor descent; knockdown allowed. |
| RMB | Head-down plough tearing up the floor. |

## Pose ledger ideas (R6)
1. **Hunch idle:** Root −0.3 / Torso lean fwd 25° / Head pushed fwd (neck pitch up 15° to keep eyes on target) / arms 15° fwd, 15° out / wide stance / Support both / breathing torso pitch ±3°.
2. **Ground punch load:** R arm 170° (fist high) / Torso lean back 5°, yaw AT 20° / Root −0.2 / Hold 6f.
3. **Ground punch contact:** R arm 20° (fist to floor) / Torso lean fwd 45° / Root −0.7 / Support both / Hold 3f.
4. **Stomp:** R leg +60° up, then 0° slam / both arms 60° side / Support L, then both.
5. **Adaptation roar:** Torso lean back 15° / Head back 25° / both arms 70° side, fists clenched / Hold 8f.

## VFX palette
Dust and debris carry his effects: rock chunks (flipbook particles), brown-grey dust #8A7A68, bone-white spike glints #E8E2D0; a grey-green body tint matches his UI colour (#B8CF9F) only on the roar's breath. Nothing glows: he's the one hero whose effects are purely physical.

## Counterplay
- X: T 0.35 s fist raise · A step off the line (straight).
- C: T 0.4 s rear-up · A jump at the stamp moment, or be outside 10 studs.
- V: T roar and spikes · A disengage for 5 s; kite him.
- RMB: T head lowers · A sidestep (no turn).

## Cutscene beats (G)
1. Trigger: meteor landing. 2. Commit: Doomsday rises from the crater, bone spikes steaming. 3. Displacement: straight down: punching the victim through layers of ground (an original take on the Injustice super; keep it short). 4. Escalation: punches through rock, then magma glow, then darkness. 5. Signature image: Doomsday's silhouette against molten light below. 6. Resolution: a final two-fist hammer that blasts them back up. 7. Handback: victim lands in the arena crater, knocked down.

## Failure checklist
- [ ] C knocks down.
- [ ] He moves quickly between attacks (loses the juggernaut feel).
- [ ] Effects glow.
- [ ] Adaptation's bone spikes pop in instantly instead of growing over 0.3 s.

## Sources and what was read
- [Injustice wiki, Doomsday](https://injustice.fandom.com/wiki/Doomsday): Special Moves, Character Trait, Super Move (community wiki).
- [dc.com Doomsday](https://www.dc.com/characters/doomsday): meta description (official).
- Vault: [hero note](../../SMASH%20Roster/Doomsday.md), [earlier dossier](../../Quality%20Expansion/Characters/Doomsday.md).

## Evidence limits and next exercise
No footage watched. **Exercise:** compare Doomsday's and Bowser's idle and M1 hit 4 side by side; if they read the same, give Doomsday the forward-head hunch and Bowser the upright royal sway.

Related: [Track index](INDEX.md) · [Hero note](../../SMASH%20Roster/Doomsday.md) · [Earlier dossier](../../Quality%20Expansion/Characters/Doomsday.md) · [84 Brute strength family](84%20Family%20-%20brute%20strength%20and%20juggernauts.md) · [Ground slam recipe (track D)](../../../03%20VFX/Claude%20Research/Nonmesh%20VFX%20Craft/32%20Recipe%20ground%20slam%20dust%20and%20debris.md)
