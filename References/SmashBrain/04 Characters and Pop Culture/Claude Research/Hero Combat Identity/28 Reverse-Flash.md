---
title: Reverse-Flash combat identity packet
tags: [research, hero-identity, combat, reverse-flash, dc, speedster]
date: 2026-10-25
status: researched-proposal
implementation: false
---

# Reverse-Flash combat identity packet

**Purpose:** Reverse-Flash shares the Flash's speed and body trail, so he must feel like **the Flash's negative**: cruel, precise, attacking from behind and through you, where the Flash is joyful and forward. Archetype: Rushdown / Skirmisher.

## Identity anchor
DC's page: for every step the Flash takes toward the future, someone from the future races backward through time to stop him: the villainous speedster Reverse-Flash ([dc.com](https://www.dc.com/characters/reverse-flash)). In Injustice he appears as a premier skin of the Flash rather than a separate move list ([Injustice wiki, Reverse Flash](https://injustice.fandom.com/wiki/Reverse-Flash)), so there's no separate fighting-game moveset to borrow; his signature ideas (vibrating hand through a chest, red lightning, time remnants) come from the comics and TV. The SMASH hero note already uses those.

## Stance and body language
Upright, arms behind his back or one hand vibrating at his side; smug stillness. When moving, he cuts sharp angles (90° turns) rather than the Flash's flowing curves. He attacks from the side and rear. His vibrating hand is the threat image: the R arm blurs.

## Current SMASH kit (pre-scale)
X Phasing Strike (vibrating hand, 18-stud dash through the target, untouchable, leaves them "dazed" with red sparks, 11 s) · C Speed Mirage (three red afterimages close from three sides, three strikes, re-form, untouchable while split, 13 s) · V Lightning Throw (windmill arm, red bolt that slows and arcs to one more, 15 s) · G Time Remnant Onslaught (red lightning ring lifts everyone, remnants strike from five sides, vibrating palm, most cooldown refunded if no one caught, 28 s) · no special key listed.

**Rule audit:** "dazed" on X is ambiguous; becomes a short red-spark damage over time with no control loss.

## Key-by-key feel (proposal)
| Key | How it should feel |
|---|---|
| M1 | Speedster family with sharp angles: two blur jabs per contact, a side-switch (he appears on the opposite side for hit 3), a vibrating palm for hit 4. |
| X | **Signature:** the hand vibrates (0.25 s, a buzzing sound and a blurred arm), then he passes *through* the target and stops behind them, looking back over his shoulder. |
| C | Splits into three red afterimages that converge from three angles. Owner rule check: Flash's clones are see-through real-model clones with no tint, and the Flash cutscene has no see-through afterimages. For Reverse-Flash, propose **red-tinted** remnants so his clones never read as the Flash's. |
| V | Windmill throw: the arm spins to whip up lightning, then a jagged red bolt. |
| G | Ring of red lightning, remnants from five sides, the vibrating palm. |

## Pose ledger ideas (R6)
1. **Smug idle:** Root 0 / Torso upright / both arms 30° back (hands behind back) / Head tilt 5° / Support both, with an occasional 1-frame jitter (vibrating in place) every 2 s.
2. **Vibrating hand:** R arm 60° fwd, rapid ±4° oscillation each frame / L arm behind back / Head on target / Hold 0.25 s.
3. **Phase-through exit:** Root travel +18 studs in 0.12 s / Torso yaw AT 150° (looking back over the shoulder) / R arm 90° fwd extended / Support R.
4. **Windmill:** R arm full 360° rotations (two turns over 0.3 s, keyed every 90°) / Torso yaw AT 20° / Support both.
5. **Remnant convergence:** red clones at 120° spacing, each in pose 2's strike.

## VFX palette
Core #FFE0E0, body #FF2B2B, edge #5A0000; jagged horizontal streaks along his path; yellow #FFD400 accent only in his costume emblem, never in effects. The Flash uses yellow-orange lightning; Reverse-Flash's is pure red ([05 colours](05%20VFX%20colour%20language%20and%20collisions.md)).

## Counterplay
- X: T 0.25 s vibrating buzz · A sidestep (straight dash) · W he's behind you, turn and punish (he's exposed for 0.3 s after exiting).
- C: T split flash · A block (the strikes are frontal from three sides; proposal: blocking reduces two of three).
- V: T windmill · A strafe.
- G: T ring forms around the target · A sprint out before it closes.

## Cutscene beats (G)
1. Trigger: the lightning ring lifts the victim. 2. Commit: close-up of red eyes vibrating behind the mask. 3. Displacement: the Speed Force: a red-tinted tunnel of frozen moments (original). 4. Escalation: remnants strike from five sides, each from a different frozen moment. 5. Signature image: Reverse-Flash standing still while red streaks orbit, the victim frozen mid-fall. 6. Resolution: the vibrating palm. 7. Handback: knockdown; he's already gone.

## Failure checklist
- [ ] His clones look like the Flash's untinted clones.
- [ ] His lightning is yellow.
- [ ] X dazes.
- [ ] He moves in flowing curves like the Flash instead of sharp angles.

## Sources and what was read
- [dc.com Reverse-Flash](https://www.dc.com/characters/reverse-flash): meta description (official).
- [Injustice wiki, Reverse Flash](https://injustice.fandom.com/wiki/Reverse-Flash): headings only (skin page, no moves) (community wiki).
- Vault: [hero note](../../SMASH%20Roster/Reverse-Flash.md), [The Flash note](../../SMASH%20Roster/The%20Flash.md), [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) (Flash clone rules), [earlier dossier](../../Quality%20Expansion/Characters/Reverse-Flash.md).

## Evidence limits and next exercise
No footage watched; no fighting-game moveset exists for him. **Exercise:** play the Flash's and Reverse-Flash's dash-strikes side by side and check that the angle language (curve vs. corner) is visible at normal speed.

Related: [Track index](INDEX.md) · [Hero note](../../SMASH%20Roster/Reverse-Flash.md) · [Earlier dossier](../../Quality%20Expansion/Characters/Reverse-Flash.md) · [83 Speedster family](83%20Family%20-%20speedsters.md) · [90 Roster matrix](90%20Roster%20differentiation%20matrix.md)
