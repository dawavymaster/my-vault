---
title: Terminator combat identity packet
tags: [research, hero-identity, combat, terminator, mortal-kombat]
date: 2026-10-25
status: researched-proposal
implementation: false
---

# Terminator combat identity packet

**Purpose:** the Terminator should feel **inevitable**: slow, never stopping, punishing anyone who stands close. Archetype: Juggernaut / Grappler.

## Identity anchor
MK11's T-800 signature moves: **Sawed Off** (a shotgun that does more damage the closer he is; amplified versions add second and third shots, and he can step forward or back with each), **Gorilla Press Slam** (double-handed throat grab, lifted overhead, thrown face-first; an unblockable high command grab), **Killing Machine** (turns his back and ignores projectiles), **Rolling Ion Grenade** and **Death Grip** (bear hug from the air). Source: [MK wiki, Terminator](https://mortalkombat.fandom.com/wiki/Terminator).

## Stance and body language
Perfectly upright, no idle sway, head turns in precise increments (a servo look). Walks rather than runs where possible; his "heavy" speed tier (walk 13, sprint 21) supports this. Reactions are muted: he flinches less than anyone else (small hit reaction amplitude, not less hitstun).

## Current SMASH kit (pre-scale)
X Lever-Action Spin (13-stud cone shotgun, falloff, 11 s) · C Servo Grip (throat lift overhead, hurl, 14 s) · V Plasma Rifle (three blue bolts, 15 s) · G I'll Be Back (march forward with 60% damage reduction, three shotgun blasts, grenade, 28 s) · RMB Terminator Stride (2 s, half damage, shrug stuns/slows/knockdowns, 9 s).

**Rule audit:** C hold length must be ≤0.35 s; the overhead lift reads long, so the lift and throw should be one fast motion.

## Key-by-key feel (proposal)
| Key | How it should feel |
|---|---|
| M1 | Brawler-heavy family, minimal anticipation, maximal settle: R straight, L straight, R hammer-fist down, two-hand shove. Tiny hit reaction on himself when blocked. |
| X | One-hand flip-cock (the famous spin), then the blast. The flip is the 0.3 s tell. Close range feels huge: big muzzle flash, strong pushback. At 13 studs it's a tickle. |
| C | Single fluid lift-and-throw: grab at 0 s, overhead at 0.25 s, release by 0.35 s. The victim's throw arc carries the drama. |
| V | Plasma rifle swap (prop swap must be clean), three evenly spaced bolts, no recoil sway: machine accuracy. |
| G | Keeps its march: damage reduction, shotgun, grenade launcher. Allowed to knock down. |
| RMB | Stride: an armoured walk where hits spark off him. |

**Feel rule:** never let him look rushed. Even his fastest move starts from stillness.

## Pose ledger ideas (R6)
1. **Idle:** Root 0 / Torso perfectly upright / Head level / arms 5° at sides / Support both / no breathing bob.
2. **Lever flip:** R arm 110° fwd then 60° (the gun rotates around the hand as a prop animation) / Torso yaw TT 10° / Hold 1f at top.
3. **Shotgun fire:** R arm 90° fwd / L arm 70° fwd (support hand) / Torso lean back 5° on recoil / Support both.
4. **Throat lift:** both arms 170° (overhead, victim held up) / Torso lean back 5° / Support both / Hold 2f max.
5. **March:** Torso lean fwd 5° / arms 15° / slow 13-stud-walk stride rebased on Movement Pack 322.

## VFX palette
Muzzle flash core #FFF6C0 with grey smoke; plasma core #FFFFFF, body #6FB8FF, edge #1E3A6A; eye glow red #FF2020 only on the face. Hits during Stride make metal sparks (orange streaks) rather than blood puffs.

## Counterplay
- X: T 0.3 s lever flip · A keep distance over 8 studs · W pump reset 0.4 s.
- C: T must be adjacent, arms rise · A stay out of grab range · W 0.5 s if missed.
- RMB: T armour sparks · A disengage for 2 s; don't trade.

## Cutscene beats (G)
1. Trigger: the first shotgun blast connects. 2. Commit: red HUD-style vignette on the camera (no text in textures; use shapes and scan lines only). 3. Displacement: none: he keeps walking through the arena, which is the point. 4. Escalation: second blast, third blast, each closer. 5. Signature image: walking out of fire and smoke unharmed, endoskeleton glint at a torn sleeve (if a model exists). 6. Resolution: grenade launcher round. 7. Handback: victim knocked down, he turns away.

## Failure checklist
- [ ] He idles with a breathing animation.
- [ ] The throat lift holds over 0.35 s.
- [ ] HUD effects contain text (moderation risk).
- [ ] Stride's armour has no visual, so players don't know why hits failed to stagger.

## Sources and what was read
- [MK wiki, Terminator](https://mortalkombat.fandom.com/wiki/Terminator): Signature Moves (community wiki).
- Vault: [hero note](../../SMASH%20Roster/Terminator.md), [earlier dossier](../../Quality%20Expansion/Characters/Terminator.md), [weight classes (track A)](../../../02%20R6%20Animation/Claude%20Research/R6%20Combat%20Animation/33%20Character%20weight%20classes%20as%20timing%20multipliers.md).

## Evidence limits and next exercise
No footage watched. **Exercise:** record the idle beside a standard idle and confirm the absence of sway reads as mechanical, not frozen (add 1–2° servo head turns every 2–3 s if it looks broken).

Related: [Track index](INDEX.md) · [Hero note](../../SMASH%20Roster/Terminator.md) · [Earlier dossier](../../Quality%20Expansion/Characters/Terminator.md) · [84 Brute strength family](84%20Family%20-%20brute%20strength%20and%20juggernauts.md) · [90 Roster matrix](90%20Roster%20differentiation%20matrix.md)
