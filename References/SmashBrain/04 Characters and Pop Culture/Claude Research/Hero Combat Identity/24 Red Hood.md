---
title: Red Hood combat identity packet
tags: [research, hero-identity, combat, red-hood, dc, injustice]
date: 2026-10-25
status: researched-proposal
implementation: false
---

# Red Hood combat identity packet

**Purpose:** Red Hood is Batman's training gone violent: Bat-family acrobatics plus guns. He should feel like a **gunslinger who closes to brawl**. Archetype: Zoner (pistols) / Rushdown (beatdown).

## Identity anchor
DC's page: former Robin Jason Todd split from Batman over methods and founded the Outlaws ([dc.com](https://www.dc.com/characters/red-hood)). Injustice 2 specials: **Ground Mine** (thrown at three ranges), **Spin Parry** and **Low Spin Parry** (spins pistols on his fingers; if attacked, shoots back three times), **Lethal Lunge** and **Fatal Drop** (leap in or back, shooting), **Gotham Stars** (four shuriken, also upward), **Akimbo Blaze** (air shots), **Vendetta Slam** (air grab, straps a bomb to the opponent), **Gutted** (knife flurry). Source: [Injustice wiki, Red Hood](https://injustice.fandom.com/wiki/Red_Hood).

## Stance and body language
Loose and cocky; pistols low at his sides or crossed in front. Head tilted. Mixes trained Bat-family martial arts (clean kicks) with street brawling (pistol-whips, knees). Spins guns on fingers when idle.

## Current SMASH kit (pre-scale)
X Double Tap (four shots, alternating pistols, 6.5 each, 10 s) · C Concussion Charge (sticky charge, 0.6 s, 22 in 7 studs, 0.7 s stun, blinding flash, 13 s) · V Gotham Beatdown (pistol-whip 8, knee 8, point-blank shot throws back 12, 15 s) · G Outlaw's Reckoning (knee-slide spinning with both guns, ten shots, grenade, 28 s) · RMB Combat Roll (12 studs, pistols levelled, untouchable mid-roll).

**Rule audit:** C's 0.7 s stun conflicts; becomes pushback plus a client-side white vignette for the victim (no control loss).

## Key-by-key feel (proposal)
| Key | How it should feel |
|---|---|
| M1 | Gun-kata family: pistol-whip, knee, elbow, point-blank muzzle flash (damage still melee). |
| X | Alternating shots L-R-L-R with small recoil kicks; brass casings drop (tiny particles). |
| C | Underhand toss, red blinking light on the charge for 0.6 s, then the bang and a white flash. |
| V | **Signature:** the three-beat beatdown, each beat a different height (head, gut, chest). Clean and brutal. |
| G | Knee slide, spinning, both guns firing: the most "movie" move in his kit. Knockdown allowed. |
| RMB | Roll to one knee with both pistols levelled: a pose that dares a response. |

**Proposal:** add the Injustice **Spin Parry** idea as a future V alternative (a counter where he spins pistols and fires back). Not part of the current kit.

## Pose ledger ideas (R6)
1. **Cocky idle:** Root 0 / Torso yaw AT 10° / Head tilt 10° / both arms 20° down at sides, pistols pointing at the floor / Support R (hip shift).
2. **Akimbo fire:** both arms 90° fwd / Torso square / Root −0.1 / alternate 3° recoil on each arm per shot.
3. **Pistol-whip:** R arm swings 120° across / Torso yaw TT 40° / Support L.
4. **Knee:** R leg +80° / both arms 60° fwd (holding the victim's shoulders) / Support L.
5. **Kneel aim (RMB end):** Root −0.8 / L leg +80° (kneeling front) / R leg −60° / both arms 90° fwd / Hold 6f.

## VFX palette
Muzzle core #FFF6C0, smoke grey; red accent #F34746 only on his hood and the charge's blinking light. Bullets are fast tracer streaks (Trail or Beam flash), not glowing orbs.

## Counterplay
- X: T guns raised · A strafe or block (four shots).
- C: T 0.6 s blinking charge · A move 7 studs away.
- V: T must be adjacent, step-in · A block the first beat.
- RMB: T a roll is obvious · A wait out the invulnerable middle and hit the kneel.

## Cutscene beats (G)
1. Trigger: the slide's first shot. 2. Commit: Jason pulls the red helmet's visor down (or the domino mask, depending on the costume). 3. Displacement: a Gotham rooftop at night in rain. 4. Escalation: shuriken throw, lunge, knee, pistol-whip. 5. Signature image: kneeling at the roof edge with both pistols aimed, red helmet lit by a neon glow (no readable signs). 6. Resolution: point-blank double shot. 7. Handback: knockdown; a grenade rolls past the victim.

## Failure checklist
- [ ] Concussion Charge stuns.
- [ ] Any sign in the cutscene has readable text.
- [ ] Gun recoil is identical every shot.
- [ ] He fights like Batman (no guns) or like a generic shooter (no melee).

## Sources and what was read
- [Injustice wiki, Red Hood](https://injustice.fandom.com/wiki/Red_Hood): Personality, Special Moves (community wiki).
- [dc.com Red Hood](https://www.dc.com/characters/red-hood): meta description (official).
- Vault: [hero note](../../SMASH%20Roster/Red%20Hood.md), [earlier dossier](../../Quality%20Expansion/Characters/Red%20Hood.md).

## Evidence limits and next exercise
No footage watched. **Exercise:** block the V beatdown and confirm each beat lands at a different height from the gameplay camera.

Related: [Track index](INDEX.md) · [Hero note](../../SMASH%20Roster/Red%20Hood.md) · [Earlier dossier](../../Quality%20Expansion/Characters/Red%20Hood.md) · [87 Tricksters family](87%20Family%20-%20tricksters%20and%20gunslingers.md) · [90 Roster matrix](90%20Roster%20differentiation%20matrix.md)
