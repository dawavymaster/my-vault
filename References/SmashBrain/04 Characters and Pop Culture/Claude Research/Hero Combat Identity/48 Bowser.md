---
title: Bowser combat identity packet
tags: [research, hero-identity, combat, bowser, smash]
date: 2026-10-25
status: researched-proposal
implementation: false
---

# Bowser combat identity packet

**Purpose:** Bowser is the royal heavyweight: armoured, fire-breathing, theatrical. Where Doomsday is a mindless force, Bowser is a **king who enjoys the brawl**. Archetype: Juggernaut / Grappler.

## Identity anchor
Smash Ultimate Bowser: weight 135, one of the heaviest; his **Tough Guy** trait resists light knockback; jab hits have brief arm intangibility; forward smash 22 frames with heavy armour on frames 17–19; Fire Breath 23–44-frame startup depending on charge; Flying Slam 6-frame startup and 23 frames of invulnerability after a successful grab; Whirling Fortress 6 frames; Bowser Bomb 11 frames to rise, 37 to fall ([UFD Bowser](https://ultimateframedata.com/bowser)). He enters from a wall of flame, hunched, then stands upright (based on Super Mario 64); taunts: a head-swivelling roar, three furious jaw snaps, a teetering one-leg bounce ([SmashWiki, Bowser (SSBU)](https://www.ssbwiki.com/Bowser_(SSBU))).

## Stance and body language
Upright and puffed-up (chest out, royal), claws spread, tail implied by a hip sway. He roars and snaps his jaws. Heavy but not lumbering: he has surprising burst (Smash's 6-frame Flying Slam). The heavy class weight ([track A 33](../../../02%20R6%20Animation/Claude%20Research/R6%20Combat%20Animation/33%20Character%20weight%20classes%20as%20timing%20multipliers.md)) applies, with a theatrical flourish.

## Current SMASH kit (pre-scale)
X Fire Breath (wide stream along aim for over a second, up to 20, burning, 11 s) · C Flying Slam (grab, leap high, body slam 30, 14 s) · V Bowser Bomb (jump, crash shell-first up to 10 studs ahead, 28 in 7 studs, 15 s) · G Meteor Rain (six burning meteors, then a giant one, up to 46, 28 s) · RMB Whirling Fortress (spiked shell spin 16 studs, 14).

**Rule audit:** C's leap-and-slam implies a long hold and a knockdown. Proposal: grab with a 0.35 s hold, a short hop, and a slam that bounces the victim (launch); or move the full Flying Slam to G and give C a shell-charge.

## Key-by-key feel (proposal)
| Key | How it should feel |
|---|---|
| M1 | Brawler-heavy family with claws: claw swipe, claw swipe, head-butt, two-claw overhead smash. Small armour-spark on his arms during hits 1–2 (echoing Smash's arm intangibility; visual only). |
| X | Rears back (0.35 s), chest inflates, a thick smoky stream of fire. |
| C | **Signature:** lunge-grab, short hop, slam with the victim bounced away. Burst start (fast), heavy ending. |
| V | Jumps, flips to the shell, crashes; dust ring and shell sparks. |
| G | Roars at the sky; meteors rain. |
| RMB | Retracts into the spiked shell and spins forward, scraping sparks. |

## Pose ledger ideas (R6)
1. **Royal idle:** Root 0 / Torso upright, lean back 5° (chest out) / both arms 50° side, claws spread / Head chin up / hip sway ±3° / Support both.
2. **Breath rear-back:** Torso lean back 20° / Head back 25° / arms 70° side / Hold 0.35 s.
3. **Breath stream:** Torso lean fwd 15° / Head fwd / arms 40° side / Support both, braced.
4. **Shell crash:** Torso lean back 90° (back toward the ground) during the fall / arms and legs 40° tucked / Support none.
5. **Roar (G):** Torso lean back 20° / Head back 35° / both arms 110° raised claws / Hold 0.6 s.

## VFX palette
Fire core #FFE7A0, body #FF7A1A, edge #4A2410 heavy smoke (smokier than Mario's clean fireballs); shell sparks orange streaks; meteors with smoke trails. Dust rings on landings.

## Counterplay
- X: T 0.35 s rear-back · A move out of the stream's sweep.
- C: T lunge · A block or keep distance.
- V: T jump · A leave 7 studs.
- RMB: T shell retract · A sidestep.

## Cutscene beats (G)
1. Trigger: meteor impact. 2. Commit: Bowser roars, flames from his nostrils. 3. Displacement: a castle balcony over lava. 4. Escalation: fire breath, shell spin, claw slam. 5. Signature image: Bowser on the balcony, meteors falling behind him from a red sky. 6. Resolution: the giant meteor. 7. Handback: knockdown; Bowser does a jaw-snap taunt.

## Failure checklist
- [ ] C holds or knocks down outside G.
- [ ] He moves like Doomsday (hunched beast) instead of upright royalty.
- [ ] His fire looks like Mario's.
- [ ] No burst start on C (he should surprise people).

## Sources and what was read
- [Ultimate Frame Data, Bowser](https://ultimateframedata.com/bowser): jab, forward smash, specials, weight, Tough Guy.
- [SmashWiki, Bowser (SSBU)](https://www.ssbwiki.com/Bowser_(SSBU)) via its API: on-screen appearance and taunts (community wiki).
- Vault: [hero note](../../SMASH%20Roster/Bowser.md), [Animations 323](../../../02%20R6%20Animation/SMASH%20Production/Animations%20323.md) (heavy forward dash is a shoulder charge for Bowser), [earlier dossier](../../Quality%20Expansion/Characters/Bowser.md).

## Evidence limits and next exercise
No footage watched. **Exercise:** decide with the owner between the short-grab C and moving Flying Slam to G; record the decision in the hero note.

Related: [Track index](INDEX.md) · [Hero note](../../SMASH%20Roster/Bowser.md) · [Earlier dossier](../../Quality%20Expansion/Characters/Bowser.md) · [22 Doomsday](22%20Doomsday.md) · [84 Brute strength family](84%20Family%20-%20brute%20strength%20and%20juggernauts.md)
