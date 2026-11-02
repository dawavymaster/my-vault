---
title: "Critique pattern: sliding feet and floating"
tags: [research, animation, roblox, critique, contact, track-h, claude-campaign]
date: 2026-10-25
---

# Critique pattern: sliding feet and floating

**Purpose:** gather the community's foot-contact critiques and separate authoring causes from runtime causes. Foot sliding is also the owner's long-standing complaint ("strange footwork").

## Evidence (own words, leads)

| Thread | Said |
|---|---|
| 1053791 | Legs "don't look planted on the ground at all" |
| 1046242 | Author: "if I move the legs less the feet will slide; sliding is unrealistic" |
| 1044234 | Author of the critique's redraw was told "your version has feet sliding" |
| 708728 | "Keep the feet planted instead of sliding with the torso" |
| 1325333 | Feet drag into the ground; legs intersect the baseplate |
| 1485842 | Lock the bottom of the anchor leg; "foot sliding's enemy" |
| 2541312 | Praise for keeping a leg in place while falling, "which many animators don't do" |
| 2079706 | R15 punch with sliding legs: "add subtle movement, use reference" |
| 2810812, 1748447 | Rig floats or sinks in game (runtime causes) |
| 1087970 | "Use IK so legs stay in one position" |

## Mechanism (own words)

On R6 a foot is the bottom of a rigid 2-stud leg rotating at the hip. When the root (torso) moves or rotates, a foot stays planted only if the hip rotation exactly compensates. Animators who move the torso and forget to counter-rotate the hips get sliding. Animators who notice but don't know the counter-rotation keep the legs still and get stiffness, which is the trap the author of 1046242 described.

Runtime causes are different: AutomaticScalingEnabled, HipHeight/rig mismatch, root Motor6D placement, and locomotion playing under an action that doesn't key the legs.

## Exact rule (R6 geometry)

A rigid leg of length 2 studs pitched by θ at the hip puts the sole 2 × cos(θ) below and 2 × sin(θ) ahead of (or behind) the hip pivot. Because the leg can't shorten, a planted foot forces two things when the root drops by h:
- the leg must pitch until 2 × cos(θ) = 2 − h; for h = 0.3 stud, cos(θ) = 0.85, so θ ≈ 31.8°;
- the root must move horizontally so the sole stays put: from a straight leg, the hip shifts 2 × sin(31.8°) ≈ 1.05 studs away from the foot (sitting back), unless the stance was already angled.

That is why the owner's R6 crouch standard lowers the root, sits it back and pitches the legs into the torso, accepting the leg/torso overlap. Dropping the root straight down over fixed feet is geometrically impossible on R6: the feet must either slide or sink. Track B's [slide arithmetic](../Acting%20Locomotion%20Cinematic%20Motion/20%20Foot%20planting%20and%20slide%20arithmetic.md) gives the full method. Tolerance: sole drift <0.05 stud per sampled frame (existing SMASH criterion).

## Check sequence

1. Contact ledger: which foot is planted on which frames.
2. Sample sole position each frame at runtime; flag drift above tolerance.
3. If drift appears only in game, run the runtime checks in [R6 rig quirks](44%20R6%20rig%20quirks%20HipHeight%20scaling%20and%20floating.md).
4. If drift is authored, add hip counter-rotation keys on the same frames as root keys.

## Failure checklist

- [ ] Root moved without matching hip keys.
- [ ] Legs frozen to avoid sliding (stiffness).
- [ ] Contact ledger missing.
- [ ] Sliding hidden by placing the foot under the floor.
- [ ] Runtime float blamed on the clip.

## Sources and what was read

DevForum (leads): 1053791, 1046242, 1044234, 708728, 1325333, 1485842, 2541312, 2079706, 2810812, 1748447, 1087970 (https://devforum.roblox.com/t/ID). Replies read.

## Evidence limits

Geometry is computed; no clip was sampled.

## Next exercise

Sample sole positions for one SMASH standing M1 at runtime and log the maximum per-frame drift.

Related: [Track H index](INDEX.md) · [Critique library](C1%20Critique%20patterns%20library.md) · [A13 weight shift over the support foot](../R6%20Combat%20Animation/13%20Weight%20shift%20over%20the%20support%20foot.md) · [Procedural layers](28%20Procedural%20layers%20on%20top%20of%20clips.md)
