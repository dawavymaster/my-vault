---
title: "Eclipse community troubleshooting"
tags: [research, eclipse, vfx-forge, animation]
date: 2026-10-17
status: source-and-sampled-review
implementation: false
---

# Eclipse community troubleshooting

Related: [Research collection](INDEX.md) · [Plugin training](../../../13%20Tools%20and%20Plugins/Plugin%20Training/INDEX.md)

## What the reports actually establish

In a recent r/Robloxanimation discussion, a user reports a brief pause in a copied/mirrored run cycle and difficulty transferring habits from Moon Animator. Another reports camera movement glitches; a reply claims an update fixed that problem. These are useful reproduction leads, not verified diagnoses or a reliable version history. The discussion also links the actual creator tutorial. Pricing predictions, rivalry and claims of total superiority are excluded from the technical knowledge base. [Read the discussion](https://www.reddit.com/r/Robloxanimation/comments/1x73zpw/how_do_you_feel_about_eclipse_animator/).

## Original diagnostic plan for SMASH

A pause at the loop seam can come from two identical poses separated by unnecessary time, an end key beyond the intended cycle, a flat tangent at the seam, or interpolation that eases every stride to a stop. These are hypotheses, not a finding about that user's file. Make a copy of the candidate project. Mark the intended loop interval in seconds and frames, inspect the first and last poses, and inspect velocities on either side of the seam. A matching pose is necessary but does not prove matching velocity.

Turn off camera movement, effects, video reference synchronization and nonessential layers for the diagnostic preview. Compare editor playback with the saved export on the same rig. If only the reference-video window stutters, do not add animation keys to compensate. If only the export pauses, examine exported timestamps, loop flags, runtime track weights and transitions. If both pause at the same time, inspect source curves and key spacing. Record which comparison reproduced the problem rather than labelling every interruption an Eclipse defect.

For mirror problems, use an asymmetric three-pose test: left foot supports, right arm crosses, torso turns slightly. Mirror once and compare sides, root orientation and prop parenting. A symmetric T-pose can conceal a broken mapping. Do not apply a mirror operation repeatedly to the whole attack until the selected-channel behavior is understood. Keep the original action intact.

For camera jumps, separate a view-navigation issue from keyed camera motion and runtime camera ownership. Record editor build, selected object, parent space, FOV, camera owner and the exact action that causes the jump. Repeat in a disposable project before changing the main cinematic. A comment that a bug was fixed is a reason to check release evidence, not permission to overwrite a working production setup.

The community report is not evidence that the current approved Loco190 is faulty. These tests apply to newly authored clips and must not replace approved locomotion.

Related study: [Video companion and repository risks](GitHub%20releases%20and%20unmerged%20features.md) · [Nisky walkthrough](Eclipse%20beginner%20tutorial%20visual%20study.md).
