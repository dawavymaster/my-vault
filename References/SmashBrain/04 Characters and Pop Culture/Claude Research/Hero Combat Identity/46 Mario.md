---
title: Mario combat identity packet
tags: [research, hero-identity, combat, mario, smash]
date: 2026-10-25
status: researched-proposal
implementation: false
---

# Mario combat identity packet

**Purpose:** Mario is the all-rounder: fast, cheerful, bouncy, with a fireball for everything. He should feel **snappy and joyful**, the easiest hero to pick up. Archetype: Rushdown / Counter (cape).

## Identity anchor
Smash Ultimate Mario: weight 98; jab hits start at 2, 2 and 3 frames; forward smash 15 frames; Fireball 17-frame startup; Cape (side special) 12-frame startup and reflects projectiles on frames 9–20; Super Jump Punch 3-frame startup with invulnerability on frames 3–6 ([UFD Mario](https://ultimateframedata.com/mario)). He enters jumping out of a pipe and punching the air; his up-taunt turns his back to the camera with a thumbs-up; his side-taunt tosses Cappy; his final smash is **Mario Finale**, two huge spiralling fire columns ([SmashWiki, Mario (SSBU)](https://www.ssbwiki.com/Mario_(SSBU))).

## Stance and body language
Upright, bouncy, a little hop in place, fists up, cheerful. Jumps are high and floaty with a fist raised (the iconic jump). Every success gets a little flourish. His moves are fast to start (2-frame jabs in Smash), which should make his M1 the snappiest in the roster alongside Vegeta's.

## Current SMASH kit (pre-scale)
X Fireball (two bouncing fireballs, 12 each, 10 s) · C Super Jump Punch (rising uppercut through the target, coins fly out, 26, 13 s) · V Cape Spin (reflects projectiles as a fireball 14; melee attackers spun and "dazed"; spin 12, 15 s) · G Mario Finale (two spiralling fire columns across a 16-stud cone, up to 44, 28 s) · RMB Long Jump (flat 20-stud leap).

**Rule audit:** V's "dazed" conflicts; becomes a turn-around only (victim faces the wrong way briefly, inputs kept).

## Key-by-key feel (proposal)
| Key | How it should feel |
|---|---|
| M1 | Boxer family, snappy: jab, jab, kick, and a hop-uppercut finisher. Shortest anticipation of any brawler. |
| X | Underhand toss; fireballs bounce along the ground in arcs (the bounce is the identity: they don't fly straight). |
| C | Rising uppercut with a fist raised, coins popping out of the target (coin particles, no text). |
| V | **Signature:** a cape swirl; projectiles come back as fireballs. A reflector rather than a counter-stance. |
| G | Plants feet, two spiralling fire columns sweep a cone. |
| RMB | Crouch and long jump, arms forward (the Mario 64 long jump). |

## Pose ledger ideas (R6)
1. **Hop idle:** Root bob ±0.1 (small hops) / Torso lean fwd 5° / both arms 70° fwd fists up / Support alternating.
2. **Fireball toss:** R arm 40° back to 100° fwd underhand / Torso yaw TT 20° / Support L.
3. **Jump punch:** Root +2.5 / R arm 175° fist up / L arm 30° down / L leg +60° tucked / Support none (iconic pose).
4. **Cape swirl:** Torso yaw 360° over 0.3 s / R arm 90° side holding the cape / Support both.
5. **Long jump:** Torso lean fwd 60° / both arms 150° fwd / legs −30° trailing / Support none.

## VFX palette
Fireballs: core #FFFFFF, body #FF5A2A, edge #C81E1E, round and clean, no smoke (cartoon). Coins gold #FFD24A (plain discs, no text). Mario Finale: bright orange spirals with a yellow core. Distinct from Bowser's smoky breath and Scorpion's hellfire ([05 colours](05%20VFX%20colour%20language%20and%20collisions.md)).

## Counterplay
- X: T toss · A jump the bounce or strafe.
- C: T crouch-hop · A block or stay out of melee.
- V: T cape out · A don't shoot into it; melee after the swirl.
- G: T plants feet · A leave the cone sideways.

## Cutscene beats (G)
1. Trigger: the fire columns hit. 2. Commit: Mario's fist pump with a cheerful shout. 3. Displacement: a sky of floating brick-and-block platforms (original, no logos). 4. Escalation: jump punch, cape, fireball barrage. 5. Signature image: two spirals of fire crossing behind Mario. 6. Resolution: the finale sweep. 7. Handback: knockdown; Mario does the thumbs-up.

## Failure checklist
- [ ] Fireballs fly straight like generic projectiles.
- [ ] V dazes.
- [ ] His M1 has a slow wind-up.
- [ ] Any block or coin shows a symbol or text.

## Sources and what was read
- [Ultimate Frame Data, Mario](https://ultimateframedata.com/mario): jab, smash and special frames.
- [SmashWiki, Mario (SSBU)](https://www.ssbwiki.com/Mario_(SSBU)) via its API: on-screen appearance, taunts, Final Smash notes (community wiki).
- Vault: [hero note](../../SMASH%20Roster/Mario.md), [earlier dossier](../../Quality%20Expansion/Characters/Mario.md).

## Evidence limits and next exercise
No footage watched. **Exercise:** test the bounce arc of X on uneven arena floors; fireballs must not vanish into slopes.

Related: [Track index](INDEX.md) · [Hero note](../../SMASH%20Roster/Mario.md) · [Earlier dossier](../../Quality%20Expansion/Characters/Mario.md) · [48 Bowser](48%20Bowser.md) · [81 Fire and chain family](81%20Family%20-%20fire%20and%20chain%20users.md)
