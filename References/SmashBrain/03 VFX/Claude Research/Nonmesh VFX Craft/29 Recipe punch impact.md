---
title: "Recipe: punch impact (M1)"
tags: [vfx, recipe, impact, m1, non-mesh]
date: 2026-10-25
---
# Recipe: punch impact (M1)

## Purpose
A T1 light-hit effect for M1 punches: small, sharp, directional, done in 0.35 s, readable when four players spam at once.

## Mechanism (own words)
The read is "this fist connected here, pushing that way". Per Riot: one primary element (a hard, bright core at the contact point), secondary sparks that show direction, and a fast compressed lifetime that peaks in the first quarter. A tiny air-pop ring adds pressure. No screen effects at T1 ([note 05](05%20Gameplay%20restraint%20versus%20cinematic%20excess.md)).

## Roblox recipe
Spawn a pooled world attachment at the contact CFrame: hit position, with +Y along the punch direction. t=0 is the contact frame.

| # | Layer (job) | Emitter settings | Emit / timing |
|---|---|---|---|
| 1 | Core star (primary) | T_Core; Orientation FacingCamera; Size (0, 0.8) → (0.1, 2.2) → (1, 2.4); Transparency (0, 0) → (0.3, 0.1) → (1, 1); Lifetime 0.1; Speed 0; Rotation (0, 360); LightEmission 1; LightInfluence 0; Brightness 3; ZOffset 1; Color (0, 255,250,235) → (1, hero hue) | Emit(1) at 0.00 |
| 2 | Squash pop (elastic punch) | soft T_Puff disc; Size 1.2 → 2.6; Squash (0, −0.6) → (0.2, 0.3) → (1, 0); Transparency (0, 0.4) → (1, 1); Lifetime 0.12; LightEmission 1; ZOffset 0.8 | Emit(1) at 0.00 |
| 3 | Direction sparks | T_Streak; Orientation VelocityParallel; Squash (0, 2) → (1, 0.4); Size 0.35-0.5; Speed 35-55; Drag 10; SpreadAngle (30, 30) around +Y; Acceleration (0, −15, 0); Lifetime (0.12, 0.22); LightEmission 1; Brightness 2; Color hero hue → dark | Emit(7) at 0.00 |
| 4 | Air-pop ring | T_Ring; Orientation VelocityPerpendicular with Speed 0.01 along +Y (ring faces the punch axis); Size (0, 0.5) → (0.2, 3) → (1, 3.6); Transparency (0, 0.2) → (1, 1); Lifetime 0.18; LightEmission 0.7; ZOffset 0.3 | Emit(1) at 0.02 |
| 5 | Fist smear (on attacker) | Trail on VFX_RFistA/B, Lifetime 0.08 ([trails](21%20Trails%20for%20swings%20and%20dashes.md)) | enable −0.05, disable +0.03 |

Totals: about 10 particles, about 0.25 s visible, hard cleanup 0.4 s.

Variants:
- **Combo finisher (M1 #4):** add a 1-frame larger core (Size to 3.2), sparks Emit(12) and the ground-dust puff from [ground slam](32%20Recipe%20ground%20slam%20dust%20and%20debris.md) at 30% count.
- **Blocked hit:** replace the core with a white-blue flat flash and sparks with SpreadAngle (70, 70) and short Lifetime. Clearly different from a clean hit.
- Hit-stop 0.04-0.05 s ([hit-stop](14%20Hit-stop%20and%20impact%20spacing.md)).

## Failure checklist
- The core appears before visual contact or after the arm recoils.
- The ring outshines the core.
- Sparks fly toward the attacker (direction reversed).
- Effects parented to the fist and sliding.
- More than about 15 particles per hit.
- Blocked and clean hits look the same.

## Sources
- [10 League VFX design tips](https://www.vfxapprentice.com/blog/10-league-of-legends-vfx-design-tips): primary/secondary split, peak in the first quarter.
- [Game Developer: improving combat impact](https://www.gamedeveloper.com/audio/improving-the-combat-impact-of-action-games): contact particles, trails.
- Roblox ParticleEmitter reference and particle guide (Orientation, Squash, LightEmission, ZOffset), local imports.
- Vault: [Forge non-mesh authoring playbook](../../../13%20Tools%20and%20Plugins/Plugin%20Training/Forge%20non-mesh%20authoring%20playbook.md) (impact study layers).

## Evidence limits
An original, untested recipe. No reference footage was inspected in this track. Before authoring, pull the owner's VFX reference clips per the [reference-first workflow](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md).

## Next test
Build it in a test place, record a 4-hit M1 string at 60 fps from the player camera and from the side, and run the [12-point punch pass](13%20Punch%20checklist%20from%20VFX%20critique.md).

Related: [Track index](INDEX.md) · [Heavy haymaker recipe](30%20Recipe%20heavy%20haymaker%20shockwave.md) · [Attachments as VFX rigs](22%20Attachments%20as%20VFX%20rigs.md)
