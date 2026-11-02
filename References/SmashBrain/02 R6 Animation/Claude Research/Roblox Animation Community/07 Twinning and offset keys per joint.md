---
title: "Twinning and offset keys per joint"
tags: [research, animation, roblox, overlap, track-h, claude-campaign]
date: 2026-10-25
---

# Twinning and offset keys per joint

**Purpose:** name the single most-cited beginner fault in Roblox animation guides, "twinning", and give an R6 recipe for removing it without adding noise.

## Mechanism (own words)

Jespone's guide (DevForum 225752) singles out twinning in capital letters for beginners: every joint keyed on the same frames, forming straight vertical columns of keys in the dope sheet, with no passing poses in between. A reader replied that they had twinned in every animation because it "looks tidy". The iG Studios guidelines (1293802) describe the cure as "overlapping": parts timed differently, so not every moving part is locked to the same keys.

Twinning also covers mirror symmetry: both arms doing the same thing at the same time. A tidy dope sheet produces a robot.

One community reply goes the other way (2781799): "make every bone move between keyframes, even tiny micro-adjustments, so it is less chunky", especially on R6. That is the right instinct taken too far. Uniform micro-noise on every joint is just a new kind of evenness.

## R6 offset recipe (exact)

For a strike whose main contact pose is on frame C (60 fps):

| Joint | Key offset relative to C | Reason |
|---|---|---|
| RootJoint (torso yaw/pitch) | C − 3 to C − 2 | The torso leads; hips start the chain |
| Striking shoulder | C | Contact frame |
| Neck | C − 1 (aim), C + 3 (settle) | The head arrives at the target early and settles late |
| Off shoulder | C + 1 to C + 2 | Guard pull-back follows the strike |
| Hips (both legs) | C − 4 (weight shift) | Weight moves first |

Offsets are 1-4 frames at 60 fps (17-67 ms). Larger offsets read as two separate actions.

Dope-sheet check: after offsetting, the key columns should form a **diagonal stagger** around each main pose, not straight columns, and not a uniform scatter.

## Application to Smash Universe

- The owner asked for "whole-body movement, that groove, that same twist" in the Haymaker. That is successive breaking ([A11](../R6%20Combat%20Animation/11%20Successive%20breaking%20across%20five%20joints.md)), and the stagger above is how it shows up in the timeline.
- Eclipse supports animation layers. Keep offsets on the main layer; do not hide twinning under a noise layer.
- Locomotion (BZ1 pack 322) stays untouched; offsets apply to authored combat and cutscene clips.

## Failure checklist

- [ ] Every joint keyed on identical frames (vertical columns).
- [ ] Both arms move symmetrically at the same time without a reason.
- [ ] Offsets larger than 4 frames, so the motion splits into two actions.
- [ ] Uniform micro-noise added to all joints instead of purposeful offsets.

## Sources and what was read

- DevForum (lead): Jespone's guide, https://devforum.roblox.com/t/225752. Read (Solid Drawing / twinning section and the reply admitting to twinning).
- DevForum (lead): iG Studios "Animation Guidelines", https://devforum.roblox.com/t/1293802. Read in full.
- DevForum (lead): "Feedback on my walk animation", https://devforum.roblox.com/t/2781799. Read.

## Evidence limits

The offset table is an original proposal built from the guide's principle. No clip was measured.

## Next exercise

Take one twinned SMASH clip, apply the offset table, and compare dope-sheet screenshots plus normal-speed playback side by side.

Related: [Track H index](INDEX.md) · [Robotic, linear, stiff](C3%20Critique%20pattern%20-%20robotic%20linear%20stiff.md) · [B11 overlap with rigid limbs](../Acting%20Locomotion%20Cinematic%20Motion/11%20Overlap%20and%20successive%20breaking%20with%20rigid%20limbs.md) · [Critique library](C1%20Critique%20patterns%20library.md)
