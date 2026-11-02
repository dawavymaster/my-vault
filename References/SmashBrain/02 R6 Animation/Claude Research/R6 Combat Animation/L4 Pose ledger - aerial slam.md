---
title: "Pose ledger: aerial double-fist slam"
tags: [research, animation, r6, pose-ledger, aerial, slam]
date: 2026-10-25
status: worked-example-proposal
implementation: false
---

# Pose ledger: aerial double-fist slam

**Purpose:** an R6 jump → apex hang → downward double-fist slam → landing that shows height, weight and impact. It separates the physics-driven trajectory from the authored body.

## Assumptions

- 60 fps; 80 f total (1.33 s).
- **Gameplay physics moves the HRP** through the jump (rise about 8–10 studs, then the fall). The animation is in place, with root offsets ≤0.6 used only for squash ([root motion](15%20Root%20motion%20versus%20in-place%20on%20Roblox.md)).
- Ground knockdown is allowed **only if this is a G ability** (owner rule). Otherwise the slam deals knockback or stagger only.
- Arm pitch: 180 = straight up. Torso pitch + = forward.

| F | t | Phase | Root h offset | Torso pitch | Head pitch | Both arms (pitch / out) | Legs | Physics | Event |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 0.000 | Guard | −0.10 | +5 | 0 | 45–55 / −20 | ±12 | Grounded | — |
| 6 | 0.100 | Crouch load (squash) | −0.45 | +25 | −15 (eyes up) | −50 / 15 (swung back) | ±35 (fore/aft, no splay) | Grounded | `Telegraph` |
| 9 | 0.150 | Takeoff (stretch) | 0 | −10 | −10 | 150 / 10 (swing up) | 0 / −15 (extended) | Impulse up | Dust at both feet |
| 14 | 0.233 | Rise, tuck | 0 | −5 | −5 | 160 / 10 | +45 / +45 (tucked) | Rising | — |
| 26 | 0.433 | Late rise | 0 | −15 | 0 | 170 / 5 | +45 / +45 | Slowing | — |
| 30 | 0.500 | **Apex hang** (loaded) | 0 | −20 (arched back) | +10 (looks down at the target) | 175 / 0 (fists together overhead) | +40 / +30 | Apex | Hang 8 f |
| 38 | 0.633 | Hang end, start the drive | 0 | −15 | +15 | 178 / 0 | +30 / +20 | Falling begins | `Release` |
| 44 | 0.733 | Descent, the body uncoils | 0 | +5 | +15 | 150 / 0 | +10 / −10 (legs reach down) | Falling | Trail on the fists |
| 48 | 0.800 | Late descent | 0 | +20 | +10 | 120 / 0 | 0 / −10 | Falling fast | — |
| 50 | 0.833 | **Strike / ground contact** | −0.20 | +45 | +5 | 40 / 0 (driven down) | +30 / −30 (fore/aft brace) | Lands | `Contact`; hitstop 8–12 f; vertical shake while airborne, lateral once grounded |
| 52 | 0.867 | Landing squash | −0.60 | +50 | 0 | 30 / 5 | +40 / −40 | Grounded | Dust ring at the contact point (non-mesh); trauma 0.4 |
| 58 | 0.967 | Single bob | −0.50 | +45 | 0 | 35 / 10 | +38 / −38 | — | Trail off |
| 62 | 1.033 | Hold, breathing | −0.52 | +44 | 0 | 35 / 10 | +38 / −38 | — | — |
| 72 | 1.200 | Rise | −0.25 | +20 | 0 | 50 / −10 | ±20 | — | — |
| 80 | 1.333 | Guard | −0.10 | +5 | 0 | 45–55 / −20 | ±12 | — | `Recovered` |

## Design notes

- **Squash/stretch contrast:** f6 compact silhouette (root −0.45, arms back) versus f9 stretched (arms up, legs extended). f30 is a loaded arch, f50 a driven, compressed impact ([note 24](24%20Squash%20and%20stretch%20without%20scale.md)).
- **Landing squash geometry:** root −0.60 with legs ±40 fore/aft. 2(1 − cos 40°) = 0.47 needed. The extra 0.13 comes from the torso pitch +50 lowering the visual mass. Check that foot corners do not sink more than 0.05 (C5).
- **Professional landing reference:** Smash Mario's forward air has 17 frames of landing lag (ultimateframedata). This slam's landing-to-guard recovery of 30 f is a deliberate heavy commitment that gameplay must approve.
- **Readability:** at the apex the body must show height from the bystander camera. Keep the floor shadow and the target visible in cinematic versions (vault haymaker study on height evidence).

## Failure checklist

- [ ] The animation translates the body upward instead of physics moving the HRP (the body leaves its hitbox).
- [ ] The apex is a dead freeze (no 1–2° drift or head look).
- [ ] Contact effects at the fists instead of the ground contact.
- [ ] Vertical hit shake while grounded (feet clip; Sakurai rule).
- [ ] Knockdown applied when this is not a G ability.
- [ ] The landing squash uses leg roll (the splits).

## Sources and what was read

- [Sakurai via Source Gaming](https://sourcegaming.info/2015/11/11/thoughts-on-hitstop-sakurais-famitsu-column-vol-490-1/) (air versus ground shake axis).
- [Ultimateframedata Mario](https://ultimateframedata.com/mario) (landing lag).
- Folder notes [05](05%20Hitstop%20and%20hit%20vibration%20on%20rigid%20R6.md), [06](06%20Camera%20shake%20with%20a%20trauma%20model.md), [14](14%20Rigid-leg%20reach%20geometry.md) and [15](15%20Root%20motion%20versus%20in-place%20on%20Roblox.md).
- Vault: [Camera coverage that proves height and direction](../../../01%20Cutscenes/Studio%20Mastery/Cinematics%20and%20R6%20Combat/03%20Camera%20coverage%20that%20proves%20height%20and%20direction.md).

## Evidence limits and next exercise

An unrendered proposal. **Exercise:** key it with a scripted physics jump of the same apex time (0.5 s). Confirm that the authored apex hang (f30–38) coincides with the physics apex within ±2 frames by logging the HRP vertical velocity.

Related: [Index](INDEX.md) · [Heavy haymaker ledger](L2%20Pose%20ledger%20-%20heavy%20haymaker.md) · [Knockback and knockdown](20%20Knockback%20knockdown%20and%20get-up.md) · [Camera shake](06%20Camera%20shake%20with%20a%20trauma%20model.md) · [Squash and stretch](24%20Squash%20and%20stretch%20without%20scale.md)
