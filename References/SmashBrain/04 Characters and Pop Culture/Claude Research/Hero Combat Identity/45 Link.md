---
title: Link combat identity packet
tags: [research, hero-identity, combat, link, zelda, smash]
date: 2026-10-25
status: researched-proposal
implementation: false
---

# Link combat identity packet

**Purpose:** Link is the toolkit hero: sword, shield, bow, bombs and hookshot. He should feel **resourceful and grounded**, a duelist who answers every situation with the right item. Archetype: Duelist / Trapper (bombs).

## Identity anchor
Smash Ultimate's Link (Breath of the Wild design) uses the bow (arrows travel for 46 frames and stick in the ground), boomerang (27-frame startup), Spin Attack (7-frame front-hit startup, chargeable to 4 frames) and Remote Bomb (detonation 12 frames; can hurt him). His jab is three sword hits starting at 7, 5 and 6 frames; forward smash 17 frames with a sword beam ([UFD Link](https://ultimateframedata.com/link)). On-screen entrance: he glides in on his paraglider and draws his sword; his up-taunt swings the sword and sheathes it, echoing the pose after drawing the Master Sword; his side-taunt holds the shining Master Sword up with both hands ([SmashWiki, Link (SSBU)](https://www.ssbwiki.com/Link_(SSBU))).

## Stance and body language
Shield forward on the left arm, sword in the right, knees soft (root crouch), weight centred. Silent, focused; a small exhale on effort. He changes items with clear swap motions (sheathe sword, draw bow). The shield-forward silhouette is iconic.

## Current SMASH kit (pre-scale)
X Hero's Bow (sheathe, draw, one fast arrow, 26, 10 s) · C Remote Bomb (round blue bomb rolls, blinks, bursts 1.4 s after throw, 26 in 7 studs, 13 s) · V Perfect Guard (shield up 0.8 s; a frontal hit is cancelled in a blue flash and answered with a rising slash 24, 15 s) · G Hurricane Spin (charge, three full spins of 10, then a beam of light 16, 28 s) · RMB Hookshot (chain and claw to a point within 30 studs; short cooldown if it misses).

No rule conflicts in text.

## Key-by-key feel (proposal)
| Key | How it should feel |
|---|---|
| M1 | Sword family, light and precise: horizontal slash, backhand, thrust, rising slash. Shield stays forward throughout. Mirrors his three-hit Smash jab with a 4th rising finisher. |
| X | Sheathe-and-draw is the tell (0.3 s), then a clean, fast arrow. |
| C | Underhand bomb toss; the blue bomb rolls and blinks faster before bursting. |
| V | **Signature:** shield raised in a precise window; success flashes blue and he counter-slashes. The whiff cost (he's locked 0.4 s if nothing hits) keeps it honest. |
| G | Charges the blade (spark glow), spins three times, then the sword points skyward and light drops. |
| RMB | Hookshot claw flies, bites, and reels him in. |

## Pose ledger ideas (R6)
1. **Shield idle:** Root −0.15 / Torso yaw AT 20° / L arm 80° fwd (shield in front) / R arm 40° side-low, sword pointing forward-down / Support both.
2. **Bow draw:** L arm 95° fwd (bow) / R arm 90° fwd then pulled to 60° side-back (string) / Torso yaw AT 70° (side-on) / Hold 0.3 s.
3. **Perfect Guard:** Root −0.25 / L arm 95° fwd (shield high) / R arm 30° back (sword cocked) / Hold 0.8 s window.
4. **Rising counter:** R arm sweeps 20° to 170° / Torso lean back 10° / Root +0.2 / Support L.
5. **Spin charge (G):** R arm 30° back-low, sword trailing / Torso yaw AT 90° / Root −0.3 / Hold through the charge.

## VFX palette
Sheikah-tech blue: bomb glow #7FE0FF with #2A6AD0 edge, guard flash #9FD8FF; light beam on G white-gold #FFF6D0. Sword trails thin and white. Not green: green is his tunic, not his effects.

## Counterplay
- X: T sheathe/draw 0.3 s · A strafe.
- C: T bomb blinks for 1.4 s · A leave 7 studs.
- V: T shield raised · A don't hit into it; wait out the 0.8 s window or attack from behind · W 0.4 s lock on whiff · P free string after a whiffed guard.
- G: T blade charge glow · A leave 11 studs before the spins.

## Cutscene beats (G)
1. Trigger: Hurricane Spin connects. 2. Commit: Link draws the Master Sword overhead; it shines. 3. Displacement: a grassy plateau with ancient ruins (original geometry). 4. Escalation: arrow shot in a slow jump (a nod to BotW's slow-mo bow; keep it brief), bomb, shield bash. 5. Signature image: sword raised with a beam of light from the sky. 6. Resolution: light beam drops. 7. Handback: knockdown; he sheathes the sword.

## Failure checklist
- [ ] His effects are green.
- [ ] Item swaps pop without a sheathe/draw.
- [ ] Perfect Guard has no whiff cost.
- [ ] The shield arm drops during M1.

## Sources and what was read
- [Ultimate Frame Data, Link](https://ultimateframedata.com/link): specials, smash attacks, jab and dash attack frames.
- [SmashWiki, Link (SSBU)](https://www.ssbwiki.com/Link_(SSBU)) via its API: on-screen appearance and taunts (community wiki).
- Vault: [hero note](../../SMASH%20Roster/Link.md), [earlier dossier](../../Quality%20Expansion/Characters/Link.md).

## Evidence limits and next exercise
No footage watched. **Exercise:** author the Perfect Guard window at 0.8 s and test against Garou's and Madara's counters for distinct silhouettes.

Related: [Track index](INDEX.md) · [Hero note](../../SMASH%20Roster/Link.md) · [Earlier dossier](../../Quality%20Expansion/Characters/Link.md) · [85 Blade users family](85%20Family%20-%20blade%20and%20saber%20users.md) · [90 Roster matrix](90%20Roster%20differentiation%20matrix.md)
