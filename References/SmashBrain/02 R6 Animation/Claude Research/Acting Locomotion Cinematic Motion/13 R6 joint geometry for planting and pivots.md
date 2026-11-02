---
title: "R6 joint geometry for planting and pivots"
tags: [research, animation, r6, rig, footwork, kinematics, claude-campaign, track-b]
date: 2026-10-25
---

# R6 joint geometry for planting and pivots

**Purpose:** many SMASH footwork failures ("feet slide", "weird footwork") come from one fact Claude forgets. On R6 the legs hang from the torso, so **every torso rotation or root offset moves the feet** unless it is compensated. This note gives the geometry and worked numbers so compensation can be computed rather than guessed.

## Mechanism: the default R6 joint layout

Derived from the standard default R6 Motor6D C0/C1 values (torso is 2×2×1 studs, arms and legs are 1×2×1, head sits on the torso top). Torso-local coordinates: +Y up, −Z forward.

| Joint | Pivot in torso space | What hangs from it | Pivot-to-end length |
|---|---|---|---|
| RootJoint | (0, 0, 0), the torso centre | Whole torso relative to HumanoidRootPart | — |
| Neck | (0, +1, 0), the top centre of the torso | Head | — |
| Right/Left Shoulder | (±1, +0.5, 0): the inner edge of the arm, 0.5 studs below the torso top | Arm (centre at ±1.5, 0, 0) | ~1.5 studs to the hand end |
| Right/Left Hip | (±1, −1, 0): the bottom of the torso, at the outer top corner of each leg | Leg (centre at ±0.5, −2, 0) | 2 studs to the sole |

Standard hip and shoulder pitch rotates about the torso X axis. **Verify on the real costume rig**: some SMASH costumes rescale joints, so read C0/C1 before trusting these numbers.

## Worked example 1: torso lean moves the feet

The torso pitches forward by θ about its centre, with the hip angles unchanged.
- The hip pivot sits 1 stud below the torso centre, so it swings **back** by sin θ and up by (1 − cos θ).
- The legs ride along, so each foot also swings back by 2·sin θ and up by 2·(1 − cos θ).
- At θ = 15°: hip pivot back 0.26, up 0.03. Foot back 0.26 + 0.52 = **0.78 studs**, up 0.03 + 0.07 = **0.10 studs**.

So a "small" 15° lean with no compensation slides the feet three-quarters of a stud and lifts them. **Compensation:** pitch both hips by −θ (the legs return to vertical), then translate the root **forward by sin θ ≈ 0.26** and **down by (1 − cos θ) ≈ 0.03**. The feet stay where they were.

## Worked example 2: torso yaw twists the stance

The torso yaws by ψ (for example a coil before a punch) about the vertical axis through its centre. The hip pivots at x = ±1 orbit on a circle of radius 1.
- At ψ = 30°, each hip pivot moves about 0.52 studs along an arc, and the legs rotate with them. The feet swap to a twisted stance and slide.
- **Compensation:** R6 hips cannot yaw the leg independently in the default animate setup without adding Y rotation to the hip joint, but the Motor6D accepts any rotation. Counter-yaw both hips by −ψ so the legs keep their world facing. The pivots still orbit, so for a planted coil either (a) accept a pivot of the feet *on purpose* (a visible step or pivot, as in the owner kick rule's "support foot pivots on its contact point"), or (b) keep the twist under about 15°, where the orbit is ≤0.26 studs and can be absorbed by a small root offset toward the support foot.

In practice: **big coils (30°+) should be staged as a deliberate foot pivot or step, not a planted twist.**

## Worked example 3: crouch depth versus leg pitch (owner tuck rule)

The owner standard drops the root and pitches the legs forward so the upper leg sinks into the torso.
- A leg of length 2 pitched by φ raises its foot relative to the hip by 2·(1 − cos φ). To keep the sole on the ground, the root must drop by the same amount.
- φ = 30° → drop 0.27. φ = 45° → drop **0.59**. φ = 60° → drop **1.0**.
- With one leg vertical (φ = 0) and the other at 45°, the root can only drop as far as the *straighter* leg allows, so the straighter leg must also pitch. This is why the owner reference shows one leg near vertical and the other foreshortened: the vertical leg is placed slightly forward with the body behind it, at a small pitch.
- The pitched leg's foot moves forward by 2·sin φ (1.41 studs at 45°). Plan the foot positions first, then solve the pitch and root drop.

## Worked example 4: arm reach

Shoulder pivot to hand end is about 1.5 studs. For a punch to contact a target point, place the target within 1.5 studs of the shoulder pivot *after* the torso twist. A 30° torso yaw toward the target carries the shoulder pivot forward by about 0.5 studs, roughly a third of the reach. That is why whole-body punches look stronger: the torso supplies real reach.

## A Claude procedure for any pose change

1. Write the desired **world foot positions** for the frame (from the contact ledger).
2. Pose the torso (lean, twist) and root height for the acting.
3. Solve the hip pitch and roll so each foot returns to its world position, and adjust the root translation for the remainder.
4. Measure: the foot world position change per frame must be under 0.02 studs for a planted foot (the owner limit for a support foot is 0.05).
5. If no solution exists inside the joint limits, the pose needs a **step**. Author the step; do not let the foot slide.

## Failure checklist

- [ ] Every torso pitch, yaw or root offset on a planted frame has computed hip compensation.
- [ ] Coils larger than about 15° are staged as pivots or steps.
- [ ] Crouch root drop matches 2·(1 − cos φ) for the leg pitch used.
- [ ] Contact targets lie within reach after the torso contribution.
- [ ] Measured foot drift is logged per frame, not eyeballed.

## Sources and what was read

- Roblox AnimationTrack reference (blending fade and weight defaults, relevant when layering compensation tracks): https://create.roblox.com/docs/reference/engine/classes/AnimationTrack. Fetched.
- Roblox Animation Editor documentation: https://create.roblox.com/docs/animation/editor. Fetched.
- The joint layout is derived from the standard default R6 Motor6D C0/C1 values (well-known rig data, computed here). No live Studio inspection was made in this track (files-only rule).

## Evidence limits

The geometry is exact for the default R6 proportions. SMASH costume rigs may differ. The compensation procedure has not been run on a SMASH rig in this session. It should be turned into a small Blender or Studio test witness with measured foot drift before being cited as tested.

## Next exercise

Write a tiny offline script (Python, no Studio) that takes torso pitch/yaw, root offset and hip angles and returns the foot world positions for default R6. Unit-test it against the three worked examples. Then use it to audit one existing cutscene's planted frames, exported as joint curves.

Related: [Track B index](INDEX.md) · [Weight shifts](09%20Weight%20shifts%20and%20contrapposto%20on%20R6.md) · [Foot planting arithmetic](20%20Foot%20planting%20and%20slide%20arithmetic.md) · [R6 crouches and kicks owner standard](../../Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md) · [Diagnose foot sliding in the correct frame](../../../01%20Cutscenes/Studio%20Mastery/Cinematics%20and%20R6%20Combat/34%20Diagnose%20foot%20sliding%20in%20the%20correct%20reference%20frame.md)
