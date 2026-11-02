---
title: Garou combat identity packet
tags: [research, hero-identity, combat, garou, anime, one-punch-man]
date: 2026-10-25
status: researched-proposal
implementation: false
---

# Garou combat identity packet

**Purpose:** Garou is the martial artist of the roster: flowing palms, counters and adaptation, the human who becomes a monster. He should feel like **technique beating power**. Archetype: Counter / Rushdown.

## Identity anchor
One-Punch Man wiki: his listed fighting styles include **Water Stream Rock Smashing Fist** (his master Bang's flowing art), **Whirlwind Iron Cutting Fist** and others he copied and mixed. He has superhuman strength, durability, speed and reflexes, redirecting bullets into each other and evading S-class heroes; he adapts mid-fight. Later he goes through monsterification and reaches **Cosmic Fear Mode**. Source: [One-Punch Man wiki, Garou](https://onepunchman.fandom.com/wiki/Garou).

## Stance and body language
Low and fluid, hands circling in front like flowing water, weight shifting constantly. Never static: the "flow" is visible even in idle. Grinning, predatory. Movements are curved, never straight-line, the opposite of Saitama's plain punches.

## Current SMASH kit (pre-scale)
X Water Stream Rock Smashing Fist (step in, circling palms, six hits of 4.5, carries them along, 11 s) · C Flowing Counter (hold the kata 1 s; a frontal hit is turned aside and returned as five hits 26, 13 s) · V Hunter's Grasp (lunge, face grab, lift and slam 26, blocking stops it, 15 s) · G Monster Awakening (red veins, blur through the target in ten crossing strikes, cross-shaped finisher, 28 s) · RMB Predator Step (low 13-stud dash).

**Rule audit:** V's slam must be a bounce/launch, not a knockdown.

## Key-by-key feel (proposal)
| Key | How it should feel |
|---|---|
| M1 | Flowing-palm family: circular palm, circular palm, low sweep (visual), double palm. Every arc is curved; the hands trace circles between hits. |
| X | **Signature:** the circling palms. Hands draw continuous circles (keyed in 45° steps, eased so they never stop), the target is carried with him. |
| C | Kata stance with hands making a slow circle; on contact the attacker's arm is turned aside in a visible circle and the counter flurry follows. Whiff cost if nothing hits. |
| V | Lunge, face grab, lift (≤0.35 s), slam that bounces them up and away. |
| G | Dark red veins crawl over his skin (texture/particle crawl), then a blur of crossing strikes, cross-shaped finisher. Stun/knockdown allowed. |
| RMB | Low, darting dash, near the ground. |

## Pose ledger ideas (R6)
1. **Flowing idle:** Root −0.3 / Torso yaw AT 20°, slow ±5° sway / both arms 60°–80° fwd, circling slowly in opposite directions / Support shifting R↔L.
2. **Circling palms:** arms alternate 70°↔110° fwd with side-to-side sweeps, never stopping / Torso yaw ±20° / Root travel +0.5 per beat.
3. **Kata (C):** Root −0.4 / both arms 90° fwd, hands at different heights / Head on target / Hold 1 s with a slow circle.
4. **Turn-aside:** R arm sweeps 90° across from outside to inside / Torso yaw AT 30° / Support L / Hold 2f.
5. **Face grab lift:** R arm 130° fwd (victim lifted) / L arm 60° back / Root +0.1 / Hold ≤0.35 s.

## VFX palette
Water-flow streaks: pale blue #75CEFD translucent arcs following the hands (Trails), small air ripples on counters. Monster mode: red veins #C8102E and dark aura #1A0A0A. Cosmic Fear Mode (if ever used for a skin or G) would be a separate palette; not part of the current kit.

## Counterplay
- X: T step-in · A back off or block.
- C: T kata stance (1 s) · A don't attack; wait or use a slow projectile timed after the window.
- V: T lunge · A block (stops the grab).
- G: T veins crawl · A distance (20-stud range).

## Cutscene beats (G)
1. Trigger: the first crossing strike. 2. Commit: Garou's grin as red veins spread up his neck. 3. Displacement: a night city street with broken streetlights (no signs with text). 4. Escalation: flowing palms, counter, a whirlwind cutting chop. 5. Signature image: Garou mid-blur, many afterimages in a cross pattern. 6. Resolution: cross-shaped finishing blow. 7. Handback: knockdown.

## Failure checklist
- [ ] His arcs are straight lines.
- [ ] The circling palms stop and restart (twitch).
- [ ] V slam knocks down.
- [ ] The counter has no whiff cost.

## Sources and what was read
- [One-Punch Man wiki, Garou](https://onepunchman.fandom.com/wiki/Garou): Abilities and Powers, Fighting Style list (community wiki).
- Vault: [hero note](../../SMASH%20Roster/Garou.md), [earlier dossier](../../Quality%20Expansion/Characters/Garou.md), [easing that stops twitch (track A)](../../../02%20R6%20Animation/Claude%20Research/R6%20Combat%20Animation/10%20Easing%20and%20spacing%20that%20stop%20limb%20twitch.md).

## Evidence limits and next exercise
No footage watched. **Exercise:** key the circling palms with continuous easing and run track A's numerical twitch check on the curve.

Related: [Track index](INDEX.md) · [Hero note](../../SMASH%20Roster/Garou.md) · [Earlier dossier](../../Quality%20Expansion/Characters/Garou.md) · [43 Saitama](43%20Saitama.md) · [90 Roster matrix](90%20Roster%20differentiation%20matrix.md)
