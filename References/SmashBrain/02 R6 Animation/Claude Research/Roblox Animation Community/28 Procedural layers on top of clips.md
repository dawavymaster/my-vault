---
title: "Procedural layers on top of clips"
tags: [research, animation, roblox, procedural, ik, track-h, claude-campaign]
date: 2026-10-25
---

# Procedural layers on top of clips

**Purpose:** record how the Roblox community adds procedural motion (lean, tilt, foot planting, head look) on top of keyframed clips, and the 2026 official method that replaces the old C0 approach.

## Mechanism (own words)

**Community history.** A 2020 tutorial (564782, 41k views) defines procedural animation on Roblox as moving joints with CFrames instead of tracks, either replacing tracks entirely (old "script fighters", Strife) or **augmenting** them (Black Magic 2's tilt toward movement). Its key observations:
- Procedural code only cares about the goal pose, so blends from any starting pose come for free.
- Black Magic 2's signature snappy feel came partly from playing tracks with fade 0 (`Play(0)`).
- Augmentation was done by tweening a Motor6D's `C0` so tracks still play. The post's example path is `Torso["Root Hip"]`; on a standard R6 rig the root Motor6D is `HumanoidRootPart.RootJoint`, so check the actual joint names on SMASH rigs before copying.
- Drawbacks: replication, complexity and tedium.

A 2025 tutorial (4014790) builds procedural R6 legs with an R6 IK module: anchor parts per foot, a step when the anchor is more than 3 studs from its target, a 0.1 s Sine InOut tween per step.

**2026 community resources (leads):**
- R6 FootPlanting System (4448160): raycast per leg; config LerpSpeed 10, RaycastLength 2, RotationScale 0.2 ("under 0.3 is good"), MaxRaisePercent 0.6.
- Updated R6 Leg Controller with IK (4690100): sideways lean, hip movement by direction, vertical (not diagonal) ground raycasts so stair sides aren't read as ground, and **skips IK on flat ground**, because running IK continuously spread the legs even when no correction was needed.

**2026 official method (AJU Phase 2 announcement):** do not edit `RigAttachment.CFrame` or `C0/C1` for procedural animation. Multiply the joint's `Transform` locally in `RunService.PreSimulation` (after the animation writes it), and skip frames where `animator.EvaluationThrottled` is true. Replicate only small target data (an attribute or UnreliableRemoteEvent) and compute locally on each client. `IKControl` is recommended for look-at and reach.

## Application to Smash Universe

- Candidate layers: head look toward the locked target, small torso lean into movement direction, foot planting on slopes in the lobby. All are proposals; approved locomotion stays as is.
- R6 has no knees, so "IK legs" on R6 means rotating the whole leg at the hip and lowering the root. Use the flat-ground skip rule.
- Never layer procedural offsets on a clip's contact frames in combat (it moves the authored hit pose).

## Failure checklist

- [ ] Procedural code writes C0/C1 every frame while tracks play (two writers; retargeting problems under AJU).
- [ ] Offsets applied on throttled frames.
- [ ] IK running on flat ground (legs splay).
- [ ] Diagonal raycasts that hit step sides.
- [ ] Procedural result replicated from the server every frame.

## Sources and what was read

- DevForum tutorial (lead): "Procedural Animation: What it is and how to do it", https://devforum.roblox.com/t/564782. First post read.
- DevForum tutorial (lead): "Procedural Animation" (2025), https://devforum.roblox.com/t/4014790. First post read.
- DevForum resources (leads): https://devforum.roblox.com/t/4448160 and https://devforum.roblox.com/t/4690100. First posts read.
- Roblox staff announcement, AJU Phase 2: https://devforum.roblox.com/t/4656414. Read.
- YouTube description: David Rosen GDC 2014 "An Indie Approach to Procedural Animation", https://www.youtube.com/watch?v=LNidsMesxSE. Description read ([B18](../Acting%20Locomotion%20Cinematic%20Motion/18%20Few-pose%20procedural%20thinking%20from%20Overgrowth.md) covers it).

## Evidence limits

No code was run. Whether SMASH has AJU enabled is not checked here (see the [Encyclopedia R6 joint audit](../../Development%20Encyclopedia/Animation%20Research/01%20Audit%20the%20actual%20R6%20joint%20contract%20before%20migration.md)).

## Next exercise

Prototype a head-look layer in a disposable place using the PreSimulation Transform method, and confirm it doesn't alter a clip's contact frame.

Related: [Track H index](INDEX.md) · [Animator LOD](20%20Animator%20LOD%20throttling%20for%20fighters.md) · [Camera weight](42%20Camera%20weight%20lag%20and%20breathing.md) · [R6 vs R15 in 2026](43%20R6%20versus%20R15%20in%202026.md)
