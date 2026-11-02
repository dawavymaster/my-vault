---
title: R6 joint map and rotation axes for combat posing
tags: [research, animation, r6, rigging, motor6d, combat]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# R6 joint map and rotation axes for combat posing

**Purpose:** give Claude one exact picture of what each R6 joint can do, where it pivots and which axis means "swing forward", so pose numbers in the ledgers of this folder can be written without guessing.

## Mechanism

Classic R6 has six visible rigid parts and five Motor6D joints, all below an invisible HumanoidRootPart (HRP). Each Motor6D places its Part1 at `Part0.CFrame * C0 * Transform * C1:Inverse()`. Roblox writes the animated offset into `Transform`. The Motor6D reference says Transform is applied in a batch after `RunService.PreSimulation`, just before physics. It also says the Animator normally overwrites Transform every frame between PreAnimation and PreSimulation. Two consequences matter for combat:

1. A script that writes Transform while an AnimationTrack also drives that joint is a second writer. That is the classic source of one-frame pops (see [the fault tree](29%20Fault%20tree%20for%20stiff%20or%20twitchy%20R6%20combat.md)).
2. C0/C1 changes take effect immediately and are not blended. Editing C0 mid-move to "aim" a limb bypasses the animation's fades.

The same reference says AvatarJointUpgrade swaps **R15** player joints for AnimationConstraints. It says nothing about R6. SMASH is R6. Still, inspect the actual character for Motor6D versus AnimationConstraint before writing joint code.

## The rig in numbers

These are the standard R6 sizes and joint frames. The C0/C1 values are commonly reported in community code, not quoted from an official page. Verify them on the project rig with one print before relying on them.

| Joint | Part0 → Part1 | Pivot location (Torso space, studs) | Lever below pivot | Lever above pivot |
|---|---|---|---|---|
| RootJoint | HRP → Torso (2×2×1) | Torso centre (0, 0, 0) | Hips at −1.0 | Shoulders at +1.0 |
| Neck | Torso → Head (2×1×1) | Torso top centre (0, +1, 0) | — | Head centre +0.5 |
| Right/Left Shoulder | Torso → Arm (1×2×1) | (±1, +0.5, 0): the arm's inner face, 0.5 below its top | Hand end 1.5 | Arm top 0.5 |
| Right/Left Hip | Torso → Leg (1×2×1) | (±1, −1, 0): the torso's bottom edge | Foot end 2.0 | none |

Derived facts that change posing decisions:

- **The arm is a 1.5-stud lever with a 0.5-stud stub above the pivot.** When the arm swings forward, its top corner swings backward and up behind the shoulder line. At 90° pitch the stub pokes 0.5 studs behind the torso's back face plane. From a rear camera this reads as a shoulder blade; from the side it can look like the arm detached. Turning the torso 15–25° into the punch hides it.
- **Torso pitch pivots at the torso centre, not at the hips.** Leaning the torso 20° forward through RootJoint moves the hip line back by about 1.0 × sin 20° ≈ 0.34 studs and lifts it slightly. The legs ride along, so planted feet slide back unless the hips counter-pitch by the same angle and the root shifts. This is the most common hidden cause of R6 foot skate in punches ([geometry note](14%20Rigid-leg%20reach%20geometry.md)).
- **The legs hang from the torso's bottom edge, with no pelvis.** Hip-shoulder separation has to be faked ([note 12](12%20Faking%20hip-shoulder%20separation.md)).

## Axis meaning when writing Transform directly

These axes come from the reported C0 rotations. Under the reported Right Shoulder C0, the joint's local Z axis points along the torso's +X (sideways), so a Z rotation in Transform swings the arm forward or back. Left Shoulder's Z points along torso −X, so the sign flips. RootJoint and Neck C0 map their local Z to torso up, so Z means yaw (turn) and X means pitch.

| Joint | Swing forward/back (pitch) | Out to the side (abduct/roll) | Twist (yaw) |
|---|---|---|---|
| Right Shoulder / Right Hip | Transform Z (+ is forward under the reported C0) | Transform X | Transform Y |
| Left Shoulder / Left Hip | Transform Z (sign mirrored) | Transform X (mirrored) | Transform Y |
| RootJoint / Neck | Transform X | Transform Y | Transform Z |

Before trusting any sign, run a one-key witness. Key +30° on one axis, render front and side views, and record what moved. Animation editors (the Roblox Animation Editor, Moon Animator 2) let the animator rotate with a gizmo, so artists rarely see these axes. Claude writing keyframe data or pose modules does. SMASH's own pose pipeline has its own convention (for example "Right X 125" in hero ledgers). When working inside it, use that convention and convert at the boundary.

## Body-term convention used in this folder's ledgers

- **Arm pitch:** 0 = hanging, 90 = horizontal forward, 180 = straight up, negative = behind the body. **Arm out:** + is away from the body sideways.
- **Leg pitch:** 0 = vertical, + = forward/up (kick), − = back. **Leg out:** + is outward; the owner standard caps it at 20° in crouches.
- **Torso yaw:** + turns toward the character's left (counter-clockwise from above, Roblox's positive Y rotation). **Torso pitch:** + leans forward. **Torso roll:** + tilts toward the character's right.
- **Head yaw/pitch:** relative to the torso.
- **Root:** studs in character space (fwd = toward target, up, lat = + to the character's right).

## Useful readable ranges (proposed, not measured)

| Joint | Comfortable read | Extreme accent (1–3 frames only) |
|---|---|---|
| Shoulder pitch | −60 to 180 | −90 (full wind-back) |
| Shoulder out | 0 to 100 | 150 (overhead fling) |
| Hip pitch | −45 to 100 | 130 (high kick; needs a torso lean back of 20–35°) |
| Hip out | 0 to 35 | 60 (side kick only) |
| Torso pitch | −25 to 35 | 60 (slam follow-through) |
| Torso yaw (relative to the legs) | −45 to 45 | 90, only with hip counter-yaw |
| Neck yaw | −70 to 70 | — |

## Failure checklist

- [ ] Wrote Transform from a script while a track keys the same joint.
- [ ] Assumed R15 joint names, an AnimationConstraint, or an elbow or knee.
- [ ] Mirrored a left-side pose without flipping the shoulder/hip signs.
- [ ] Leaned the torso and did not check foot drift.
- [ ] Ignored the 0.5-stud arm stub behind the shoulder at high arm pitch.

## Sources and what was read

- Roblox Motor6D reference, [create.roblox.com/docs/reference/engine/classes/Motor6D.md](https://create.roblox.com/docs/reference/engine/classes/Motor6D.md): read the Transform timing, the C0/C1 immediacy and the AvatarJointUpgrade text.
- DevForum search results on R6 joint math ([joint thread](https://devforum.roblox.com/t/some-motor6d-rigs-c0c1-properties-change-at-runtime/3616245)): only snippets were seen, as a lead that rig attachments can change C0/C1 at runtime.
- The project's own pose conventions in [Animations 323](../../SMASH%20Production/Animations%20323.md) and Battle Beast ledgers (vault).
- The R6 sizes and joint frames are the widely used defaults. They were not confirmed against an official table in this pass.

## Evidence limits and next exercise

The axis signs and C0/C1 values are derived, not measured on the SMASH rig. **Exercise:** on a copy of the R6 dummy, print every Motor6D's Name, Part0, Part1, C0 and C1. Then key +30° on each Transform axis for each joint, capture front and side stills, and save the table into this note as "verified on <date>".

Related: [Index](INDEX.md) · [Frame budgets](02%20Frame%20budgets%20and%20fighting-game%20frame%20data.md) · [Rigid-leg geometry](14%20Rigid-leg%20reach%20geometry.md) · [Hip-shoulder separation](12%20Faking%20hip-shoulder%20separation.md) · [Classic R6 is a rigid silhouette system](../../R6%20Production/Mechanics/01%20Classic%20R6%20is%20a%20rigid%20silhouette%20system.md)
