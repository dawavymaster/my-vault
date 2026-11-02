---
title: Raiden combat identity packet
tags: [research, hero-identity, combat, raiden, mortal-kombat]
date: 2026-10-25
status: researched-proposal
implementation: false
---

# Raiden combat identity packet

**Purpose:** Raiden is a thunder god who moves *as* lightning. His identity is relocation plus the torpedo. Archetype: Skirmisher / Zoner.

## Identity anchor
The MK wiki's signature moves: **Teleport** (vanish, reappear behind; later games add front and fake teleports), **Electricity / Lightning** (a bolt or orb; MK1's Electric Orb can be charged into a ring of projectiles), and **Torpedo / Electric Fly** (he flies at the opponent arms-first and drives them into the wall; MK1's version homes). He wears a straw hat and robes and carries a staff in some designs. Source: [MK wiki, Raiden](https://mortalkombat.fandom.com/wiki/Raiden).

## Stance and body language
Calm, upright, imperious; a god who doesn't need to hurry. Between moves his hands are open and low with sparks crawling over them. Every movement starts with a crackle and ends in stillness. The torpedo is the exception: full-body horizontal commitment, the one time he looks reckless.

## Current SMASH kit (pre-scale)
X Thunder Bolt (26, 10 s) · C Electric Fly (24-stud torpedo, carry 8 + 18 into a wall, 13 s) · V Shocker (7-stud grab, lift, four shocks 24, throw, 15 s) · G Elder God Storm (cloud vortex, coiling lightning dragon arcs between everyone, 46, 28 s) · RMB Lightning Step (bolt teleport 14 studs, 7 s).

**Rule audit:** V lifts and shocks four times; the hold must stay at or under 0.35 s.

## Key-by-key feel (proposal)
| Key | How it should feel |
|---|---|
| M1 | Caster-melee family with weight: open palm, backhand, rising knee, two-palm thrust that crackles. Sparks on contact only. |
| X | Two-palm release from the hip like a pushed orb; slower travel than Sasuke's spear, wider and brighter. White-blue ball with branching arcs snapping to the floor as it flies. |
| C | **Signature.** 0.3 s tell: he crouches, arms sweep back, a bolt hits him. Then a horizontal torpedo, body straight, arms forward. If he connects he carries the target (allowed: drag) and the wall hit is a knockback burst. Whiff: he slides to a stop and stands up (0.5 s). |
| V | Shocker: grab, 0.35 s lift, then shocks continue as he shoves the victim away with a final burst (the throw). |
| G | Dragon of lightning from a cloud vortex: keep the stun. |
| RMB | Bolt strikes his spot and he's gone; another bolt marks the arrival. The arrival bolt is the tell. |

## Pose ledger ideas (R6)
1. **Idle:** Root 0 / Torso upright, yaw AT 10° / Head level, chin slightly up / both arms 25° to the side, palms open / Support both.
2. **Torpedo load:** Root −0.5 / Torso lean fwd 35° / both arms 40° back / R leg −30°, L leg +40° / Support both / Hold 4f.
3. **Torpedo flight:** Root +0.5 travel / Torso lean fwd 85° (horizontal) / both arms 180° (overhead, now pointing forward because the body is flat) / both legs 0° straight back / Support none.
4. **Thunder Bolt release:** Torso yaw TT 25° / both arms 90° fwd, palms together / L leg +20° / Support L.
5. **Shocker lift:** Root +0.1 / Torso lean back 10° / R arm 130° fwd (holding the victim up) / L arm 90° fwd palm crackling / Support both.

## VFX palette
Core #FFFFFF, body #BDEBFF, edge #3E7BD6. Thick branching bolts (Beam segments with jitter) that strike *downward* from sky or from the hat height; hand sparks are short-lived streaks. Distinguish from Sasuke and Kakashi by **source and thickness** ([05 colours](05%20VFX%20colour%20language%20and%20collisions.md)).

## Counterplay
- C: T 0.3 s crouch and self-strike · A sidestep (straight line, no homing unless the owner wants MK1's homing; if so, cap turn rate) · W 0.5 s slide-stop · P free string.
- RMB: T arrival bolt · A attack the arrival point.
- V: T must be adjacent · A keep out of 7 studs.

## Cutscene beats (G)
1. Trigger: the vortex opens over the victim. 2. Commit: Raiden raises the staff, eyes glowing white. 3. Displacement: the sky above the arena becomes a storm sea with a temple roof below. 4. Escalation: torpedo through the victim, lightning step behind, palm burst. 5. Signature image: the lightning dragon coils around the victim. 6. Resolution: the dragon strikes down. 7. Handback: knockdown in the arena, smoke clearing.

## Failure checklist
- [ ] The torpedo body bends (it must read as a straight rigid line).
- [ ] Lightning comes from random points rather than the sky or his hands.
- [ ] His bolt looks the same as Sasuke's or Kakashi's.
- [ ] Shocker holds control past 0.35 s.

## Sources and what was read
- [MK wiki, Raiden](https://mortalkombat.fandom.com/wiki/Raiden): Signature Moves section (community wiki).
- Vault: [hero note](../../SMASH%20Roster/Raiden%20%28Mortal%20Kombat%29.md), [earlier dossier](../../Quality%20Expansion/Characters/Raiden%20%28Mortal%20Kombat%29.md).

## Evidence limits and next exercise
No footage watched; no MK11 Raiden frame data reached. **Exercise:** block the torpedo pose 3 and test from the gameplay camera that the horizontal body reads as a projectile at 30 studs.

Related: [Track index](INDEX.md) · [Hero note](../../SMASH%20Roster/Raiden%20%28Mortal%20Kombat%29.md) · [Earlier dossier](../../Quality%20Expansion/Characters/Raiden%20%28Mortal%20Kombat%29.md) · [80 Lightning family](80%20Family%20-%20lightning%20users.md) · [90 Roster matrix](90%20Roster%20differentiation%20matrix.md)
