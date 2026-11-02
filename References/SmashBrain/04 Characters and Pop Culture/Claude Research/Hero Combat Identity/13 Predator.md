---
title: Predator combat identity packet
tags: [research, hero-identity, combat, predator, mortal-kombat]
date: 2026-10-25
status: researched-proposal
implementation: false
---

# Predator combat identity packet

**Purpose:** the Predator is a **hunter**: he marks, waits, then strikes. His kit should make the victim feel watched. Archetype: Trapper / Rushdown (ambush).

## Identity anchor
In MKX the Yautja hunter's signature moves include **Stealth** (a wrist-gauntlet cloak that bends light, still shimmering when hit), **Smart-Disc** (a razor disc that rises, spins, then tracks the opponent; cancelled if he's hit), **Scimitar Stab** (lunge, impale on the wrist blades, lift and throw), **Yautja Strike** (leap and double-arm slam), a backhand, **Self-Detonate** (wrist bomb that hurts him too), and a **Snag** trap that hangs the victim upside down. The shoulder plasma caster's three-dot laser sight is the film's best-known image. Source: [MK wiki, Predator](https://mortalkombat.fandom.com/wiki/Predator).

## Stance and body language
Hunched, forward, head tilted as if studying prey; the head moves before the body (bird-like tracking). Wide stance, arms low and away from the body. Short pauses with the head cocked, then explosive leaps. He's heavy-agile: big jumps, hard landings.

## Current SMASH kit (pre-scale)
X Plasma Caster (three red dots settle, then a bolt, 28, 11 s) · C Wristblade Ambush (16-stud leap, 8 + 18, knockdown, 13 s) · V Net Launcher (28 studs, pinned 1.4 s, 16, 15 s) · G Smart Disc (weaves through up to five enemies, 46 on one over two passes, 28 s) · RMB Optical Cloak (4 s shimmer, next hit +30%, 14 s).

**Rule audit:** C knockdown and V 1.4 s pin conflict.

## Key-by-key feel (proposal)
| Key | How it should feel |
|---|---|
| M1 | Tech/servo family with claws: R backhand, L wrist-blade slash, R knee, two-arm overhead hammer. Wrist blades extend on hit 2 (prop animation). |
| X | **Signature tell.** Three red dots appear on the target's torso and converge over 0.4 s (the victim sees them on their own body). Then the bolt. It's the fairest sniper in the roster because the victim is told first. |
| C | Leap and pounce, stab, then kick off the target's chest: launch backward, no knockdown. |
| V | Net wraps for 0.35 s (a hold), then trails behind them as a 35% slow for 1.2 s while it "tightens". |
| G | Smart Disc keeps its weave; the G can also knock down or stun on the final pass if the owner wants. |
| RMB | Cloak shimmer. While cloaked, the X dots are still visible to the victim (keeps fairness). |

## Pose ledger ideas (R6)
1. **Hunting idle:** Root −0.3 / Torso lean fwd 20° / Head tilt 15° side, on target / both arms 20° fwd-out, hands low / wide stance R leg −15°, L leg +15° out 10° / Support both.
2. **Caster aim:** Root −0.2 / Torso yaw TT 10° / Head locked on target (the shoulder cannon tracks with the head) / L arm 60° fwd / R arm 30° / Hold through the 0.4 s dot convergence.
3. **Pounce apex:** Root +1.5 travel / Torso lean fwd 40° / both arms 150° (raised, blades forward) / both legs +40° (tucked) / Support none.
4. **Stab contact:** Root −0.2 / Torso lean fwd 30° / R arm 95° fwd (blade in) / L arm 70° fwd / Support both / Hold 3f.
5. **Kick-off:** R leg +80° (into chest) / Torso lean back 25° / arms 60° side / Support none.

## VFX palette
Plasma core #FFFFFF, body #8FD8FF, edge #2A5A9A; laser dots #FF1A1A. Cloak: a refraction shimmer (thin bright edge particles following the silhouette) rather than transparency only. Green is his blood colour, not his effect colour ([05 colours](05%20VFX%20colour%20language%20and%20collisions.md)).

## Counterplay
- X: T 0.4 s dots converge on the victim · A break line of sight or strafe at the last dot · W shoulder-cannon reset 0.3 s.
- C: T crouch-and-coil 0.25 s · A sidestep · W lands committed.
- V: T arm raise · A strafe (straight shot).
- RMB: T shimmer outline visible within 10 studs · A attack the ripple.

## Cutscene beats (G)
1. Trigger: the disc's first pass. 2. Commit: Predator clicks, head tilting, mask lenses glinting. 3. Displacement: jungle canopy at night, thermal-vision cutaway (colour inversion as the camera switches to his view). 4. Escalation: disc pass, caster bolt, wrist-blade lunge. 5. Signature image: three red dots on the victim's chest in thermal view. 6. Resolution: disc returns, catches in his hand. 7. Handback: victim knocked down; he roars, mandibles spread (only if the mask-off model exists; otherwise a head-tilt).

## Failure checklist
- [ ] X fires without the dots (unfair sniper).
- [ ] The cloak makes him fully invisible with no shimmer (frustration, not counterplay).
- [ ] The net pins longer than 0.35 s.
- [ ] Effects are green because of his UI colour.

## Sources and what was read
- [MK wiki, Predator](https://mortalkombat.fandom.com/wiki/Predator): Combat Characteristics, Signature Moves (community wiki).
- Vault: [hero note](../../SMASH%20Roster/Predator.md), [earlier dossier](../../Quality%20Expansion/Characters/Predator.md).

## Evidence limits and next exercise
No film or game footage watched. **Exercise:** test whether a player on the receiving end notices three red dots on their own back-facing character from the default camera.

Related: [Track index](INDEX.md) · [Hero note](../../SMASH%20Roster/Predator.md) · [Earlier dossier](../../Quality%20Expansion/Characters/Predator.md) · [90 Roster matrix](90%20Roster%20differentiation%20matrix.md) · [07 Counterplay](07%20Counterplay%20grammar.md)
