---
title: Faking hip-shoulder separation with RootJoint and hip counter-rotation
tags: [research, animation, r6, coil, footwork, geometry]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Faking hip-shoulder separation with RootJoint and hip counter-rotation

**Purpose:** show the exact R6 joint recipe for a torso twist ("coil") while the feet stay planted. R6 has no pelvis, and a naive torso yaw drags both feet.

## Mechanism

In a human punch or kick, the pelvis and shoulders rotate by different amounts. The **separation** stores elastic energy, and the unwind delivers it. R6's legs hang from the torso's bottom edge at hip pivots (±1, −1, 0) in torso space. Yawing the torso through RootJoint by ψ therefore also yaws both legs, and it moves the hip pivots around the torso centre:

- Each hip pivot moves fore/aft by **±1.0 × sin ψ**: one foot forward, the other back.
- Each moves sideways by **1.0 × (1 − cos ψ)** inward.

| Torso yaw ψ | Foot fore/aft drift (each, opposite directions) | Inward drift |
|---|---|---|
| 10° | 0.17 studs | 0.015 |
| 15° | 0.26 | 0.034 |
| 20° | 0.34 | 0.06 |
| 30° | 0.50 | 0.13 |
| 45° | 0.71 | 0.29 |

These numbers are far above the owner's 0.05 studs/frame slide limit if they happen within a few frames. This is likely a hidden cause of "weird footwork" in R6 punches.

## The recipe

To twist the upper body by ψ with both feet planted:

1. **RootJoint yaw +ψ** (the torso turns toward the strike).
2. **Each hip yaw −ψ**, so the legs face the original direction again. Because the hip pivot sits at the leg's top outer edge, this also orbits the leg slightly (≤0.07 studs at 30°); usually acceptable.
3. **Cancel the fore/aft drift with hip pitch.** The foot that moved forward by d = sin ψ needs its leg pitched *back* by α = asin(d / 2), and the one that moved back is pitched *forward* by α. (The leg is 2 studs from pivot to foot.)
   - ψ = 15° gives α ≈ 7.4°.
   - ψ = 20° gives α ≈ 9.8°.
   - ψ = 30° gives α ≈ 14.5°.
4. **Fix the height.** Pitching a leg by α raises its foot by 2(1 − cos α): 0.017 studs at 7.4°, 0.06 at 14.5°. Drop the root by that amount, or accept up to 0.03 studs.

This produces a believable stance with the feet split fore/aft, the torso turned and the legs angled like a real fighting stance: rear leg slanted back, front leg slanted forward.

**Simpler alternatives:**

- Keep the twist under 10–12° while both feet are planted, and get the rest of the "twist" from the striking shoulder (arm out/yaw) and the head.
- Let one foot **pivot**. The owner standard allows the support foot to pivot on its contact point while its position stays planted. Rotate the whole body about the support foot's position (root orbit), and lift or slide the other foot as an authored step.
- For 30–90° kick rotations (owner standard), use a planned **support switch**: the kicking leg leaves the ground, so only one foot needs to stay fixed.

## Unwinding

The unwind reverses the sequence with timing offsets ([successive breaking](11%20Successive%20breaking%20across%20five%20joints.md)). The hip counter-yaw releases 1–2 frames *before* the RootJoint yaw, which mimics the pelvis leading the shoulders. The hip pitch compensation must follow the RootJoint angle frame by frame. Key it on the same frames as the torso yaw, or feet slide during the in-betweens.

## Failure checklist

- [ ] Torso yaw over 12° with both feet planted and no hip compensation.
- [ ] Hip compensation keyed on different frames from the torso yaw (feet swim during the in-betweens).
- [ ] Legs counter-yawed but not pitched (fore/aft slide remains).
- [ ] A compensated leg pitched past about 20° without a root drop (the foot floats).
- [ ] Leg roll used to compensate (reads as the splits; owner rule ≤20° hip roll in crouches).

## Sources and what was read

- Geometry derived from the R6 joint frames in [note 01](01%20R6%20joint%20map%20and%20rotation%20axes.md) (standard values, to be verified on the rig).
- Owner standard on pivoting support feet and the slide limit: [R6 crouches and kicks owner standard](../../Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md).
- Coil vocabulary: [R6 coil unwind and a legible spin axis](../../../01%20Cutscenes/Studio%20Mastery/Cinematics%20and%20R6%20Combat/04%20R6%20coil%20unwind%20and%20a%20legible%20spin%20axis.md).

## Evidence limits and next exercise

The drift numbers come from geometry, not engine measurement. The hip pivot position must be confirmed on the actual SMASH R6. **Exercise:** on an offline dummy, key RootJoint yaw 20° with and without the hip recipe. Log both feet's bottom-centre world positions per frame and confirm drift under 0.05 studs total with the recipe.

Related: [Index](INDEX.md) · [Joint map](01%20R6%20joint%20map%20and%20rotation%20axes.md) · [Rigid-leg geometry](14%20Rigid-leg%20reach%20geometry.md) · [Weight shift](13%20Weight%20shift%20over%20the%20support%20foot.md) · [Spinning kick ledger](L3%20Pose%20ledger%20-%20spinning%20kick.md)
