---
title: 136 Eclipse and Blender calibration - prove the transfer before the cutscene
date: 2026-10-26
tags: [Eclipse, Blender, R6, cutscenes, pipeline]
evidence: sampled-images-primary-text-original-exercises
implementation_tested: false
---

# 136 Eclipse and Blender calibration - prove the transfer before the cutscene

## Evidence available today

The existing [just7 Eclipse tutorial](https://www.youtube.com/watch?v=kBKwmw2hcSk) was reused instead of downloaded again. Twenty-four images spanning 80–180 seconds show a block rig, the purple timeline, transform manipulation, object controls, and separate save-project/export-animation moments. Visible captions refer to local/global axes and Blender-style grabbing. These samples are interface evidence for that video version, not a test of the installed plugin or a complete shortcut reference.

[Yusep Knight's first Eclipse attempt](https://www.youtube.com/watch?v=Pk_ETEMVRlg) was sampled through twenty-four images. Its description explicitly calls it an early learning attempt. The images show a colour-labelled block rig, a timeline and changing camera framing. It is retained as a process example and contributes zero bytes to the impressive-cutscene target. Do not relabel beginner practice as a polished benchmark simply because it uses the preferred plugin.

An [R6/R15 workflow discussion](https://www.reddit.com/r/ROBLOXStudio/comments/1xfj8q8/cinematicworkflowblendertoroblox/) reports Blender-authored props and a camera transferred into Roblox, but its edit flags an R15 exporter exception and future custom-rig coverage. Only the text was read. This does not establish a working rigid-R6 transfer for our project.

## Original calibration scene

Before a long cinematic, create a disposable calibration project in the authorized implementation environment. Use a rigid six-part rig, one plain prop, a marked floor, and a camera looking at three depth markers. The scene should contain a neutral pose, a whole-arm rotation, a torso turn, a planted-foot interval, a prop attachment change and a camera move. Keep this scene small enough that every difference can be explained.

Record authoring frame rate, frame range, unit convention, forward/up axes, rest transforms, pivot locations, joint names and parent relationships. Render or capture the same named frames at each stage. Compare the pose at the start, peak, contact and end rather than judging only the final pose. A correct final pose can hide a reversed rotation path or an offset that appears halfway through the move.

The [Blender 4.5 Bake Action manual](https://docs.blender.org/manual/en/4.5/editors/nla/editing/strip.html) states that baking can capture evaluated motion from drivers and constraints, and visual keying uses final transforms. Baking options that clear constraints or parents change scene relationships. Therefore use a duplicate export action/project and verify it; do not destructively bake the only editable source. This does not imply every Blender constraint transfers to Roblox.

[Roblox's Beyond the Dark character workflow](https://create.roblox.com/docs/resources/beyond-the-dark/custom-characters) recommends animating the same character used for import and exporting animation data separately. It describes a specific production workflow, not a promise that arbitrary rigs or camera tracks will import identically. Keep skeleton transfer, prop transfer and camera transfer as separate tests.

## Camera and prop checks

Compare framing with the same aspect ratio and intended field of view. Match a near, middle and far landmark so a camera that merely hits one target cannot pass with incorrect perspective. Verify roll, focus framing and timing separately from body animation. A good character export does not prove the camera export.

For the prop, mark its local grip position and orientation. Check the frame before attachment, the attached interval, and the release. It should not snap to a different pivot or inherit world movement twice. For a sword, inspect the tip path; for a hammer, inspect the head's arc and the hand relationship. Physical props can use meshes under current rules, while energy effects follow the separate nonmesh preference.

## Acceptance and retrieval

Keep the native Eclipse project and the exported animation as separate deliverables. Confirm what the installed version actually supports when implementation is authorized; do not invent a menu because a different tool has one. If a capability is missing, document the exact boundary and choose a tested export route before authoring a forty-second sequence.

The research output is a test protocol, not a completed transfer. No Blender project, Studio place or plugin installation was changed. A future implementation report should include matching-frame captures, a channel inventory, measured duration, known mismatches and the smallest repeatable failing example. See [135 R6 upper-body contracts - preserving locomotion without hiding footwork](135%20R6%20upper-body%20contracts%20-%20preserving%20locomotion%20without%20hiding%20footwork.md) for partial-body channels and [139 Claude rehearsal brief - directed R6 cinema with delivery gates](139%20Claude%20rehearsal%20brief%20-%20directed%20R6%20cinema%20with%20delivery%20gates.md) for a directed production order.
