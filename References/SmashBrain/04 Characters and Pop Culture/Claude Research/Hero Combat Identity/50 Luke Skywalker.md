---
title: Luke Skywalker combat identity packet
tags: [research, hero-identity, combat, luke-skywalker, star-wars]
date: 2026-10-25
status: researched-proposal
implementation: false
---

# Luke Skywalker combat identity packet

**Purpose:** Luke is the disciplined Jedi: defensive, patient, turning attacks back on the attacker. Where Maul attacks constantly, Luke **waits and redirects**. Archetype: Duelist / Counter (deflect).

## Identity anchor
Wookieepedia's Form V page explains a lightsaber style built on Soresu's defence but actively creating openings by **redirecting attacks**: Shien specialises in reflecting blaster bolts back at shooters, Djem So in defending against melee and following a parry with a powerful counter. That matches Luke's SMASH V (Jedi Deflection). His green lightsaber is his later-career signature, and he projects himself through the Force in his final act (the SMASH G). Sources: [Wookieepedia, Form V](https://starwars.fandom.com/wiki/Form_V), [Wookieepedia, Luke Skywalker](https://starwars.fandom.com/wiki/Luke_Skywalker).

## Stance and body language
Calm, upright, saber held two-handed at a mid guard, blade angled up. Feet planted, minimal movement; he responds rather than initiates. The Force is used with an open hand, palm outward, gentle and precise. His black-robed look (Jedi Knight era) suits the green saber.

## Current SMASH kit (pre-scale)
X Saber Throw (spins along aim, cuts up to three, arcs back, 11 s) · C Force Pull (yank a target within 30 studs into a saber cut, 13 s) · V Jedi Deflection (1.2 s guard: blasts batted back, melee parried and answered with a riposte, 16 s) · G Force Projection (kneels and meditates while a Force projection sweeps 30 studs and back three times, 28 s) · RMB Force Dash (18 studs).

No rule conflicts in text (the pull should still hold ≤0.35 s before the cut).

## Key-by-key feel (proposal)
| Key | How it should feel |
|---|---|
| M1 | Sword family, one-and-two-handed saber: diagonal cut, return cut, horizontal, a thrust. Clean and economical, no flourishes (Maul owns flourishes). |
| X | A measured throw; the saber arcs and returns to his hand (a catch pose). He's unarmed until the catch. |
| C | An open palm reaches out; the target slides to him (0.35 s hold), straight into a cut. |
| V | **Signature:** a 1.2 s guard; projectiles bounce back in sparks; melee is parried with a riposte. This is the Form V idea made playable. |
| G | **Signature image:** he kneels, eyes closed; a translucent blue-white projection of him duels in a lane. While meditating he's exposed, which is the fair cost. |
| RMB | Force-assisted dash with a light air ripple. |

## Pose ledger ideas (R6)
1. **Jedi guard:** Root −0.1 / Torso yaw AT 15° / both arms 70° fwd, saber held two-handed, blade angled 45° up / Support both.
2. **Deflect:** both arms 110° fwd-side (saber angled across) / Torso yaw TT 20° / Hold through 1.2 s with small blade adjustments per deflect.
3. **Force pull:** L arm 95° fwd, palm open / R arm 40° side, saber ready / Torso lean back 5° / Hold ≤0.35 s.
4. **Riposte:** R arm sweeps 60° to 140° / Torso yaw TT 40° / L leg +30° / Support L.
5. **Meditation (G):** Root −0.9 (kneeling) / Torso upright / Head down 10° / both arms 30° fwd resting / L leg +80° (kneel) / R leg −70° / Hold the G duration.

## VFX palette
Saber core #FFFFFF, body #6CEA71; trails thin green. Force effects colourless air ripples. Projection: translucent blue-white #CFE8FF with a soft glow edge (a duplicate model, not an effect). Deflection sparks: small white-yellow streaks.

## Counterplay
- X: T throw wind-up · A punish while the saber is out.
- C: T palm raised at you · A break line; block reduces the cut.
- V: T guard stance · A wait out 1.2 s; don't shoot into it.
- G: T he kneels · A attack the kneeling Luke, not the projection.

## Cutscene beats (G)
1. Trigger: the projection's first sweep. 2. Commit: Luke kneels on a rock, eyes closed, wind moving his robe. 3. Displacement: a salt-flat world with red earth under white salt (an original planet, not a film set copy). 4. Escalation: the projection blocks, deflects, then cuts three times. 5. Signature image: the kneeling Luke and the glowing projection in the same frame, twin suns low. 6. Resolution: the final sweep. 7. Handback: knockdown; the projection fades, Luke opens his eyes.

## Failure checklist
- [ ] He flourishes like Maul.
- [ ] Deflection reflects at random angles (should go back to the shooter).
- [ ] The meditating body is invulnerable (removes counterplay).
- [ ] The cutscene recreates a specific film scene shot-for-shot.

## Sources and what was read
- [Wookieepedia, Form V](https://starwars.fandom.com/wiki/Form_V): Description (community wiki).
- [Wookieepedia, Luke Skywalker](https://starwars.fandom.com/wiki/Luke_Skywalker): fetched (very long page); no specific section quoted.
- Vault: [hero note](../../SMASH%20Roster/Luke%20Skywalker.md) (including the Red Five skin), [earlier dossier](../../Quality%20Expansion/Characters/Luke%20Skywalker.md).

## Evidence limits and next exercise
No film footage watched. **Exercise:** build the V deflection so a reflected projectile visibly travels back along its incoming line; test with three different projectile heroes.

Related: [Track index](INDEX.md) · [Hero note](../../SMASH%20Roster/Luke%20Skywalker.md) · [Earlier dossier](../../Quality%20Expansion/Characters/Luke%20Skywalker.md) · [49 Darth Maul](49%20Darth%20Maul.md) · [85 Blade users family](85%20Family%20-%20blade%20and%20saber%20users.md)
