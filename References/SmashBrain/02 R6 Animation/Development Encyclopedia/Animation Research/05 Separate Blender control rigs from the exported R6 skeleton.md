---
title: Separate Blender control rigs from the exported R6 skeleton
date: 2026-10-17
tags: [animation, blender, export, r6]
status: researched-production-guidance
implementation: false
---

# Separate Blender control rigs from the exported R6 skeleton

## Evidence and the question

How can a sophisticated Blender rig improve R6 animation without falsely promising extra runtime joints? The authoring controls and the exported skeleton are separate artifacts. Confusing them can cause missing motion, wrong offsets, or the mistaken belief that an IK slider becomes a Roblox runtime solver.

Aeresei’s [R6 IK/FK rig post](https://devforum.roblox.com/t/r6-ik-fk-blender-rig-v24/3586405), created March 31, 2025 and updated October 11, 2026, explicitly separates the control rig from InternalArmature export and says its IK/FK controls operate in Blender. The author also warns that exported animation does not reconstruct the original editable control performance. This is an author-maintained tool contract, not our installation or compatibility test. No linked executable or rig was downloaded or run.

Blender’s [Bake Action manual](https://docs.blender.org/manual/sl/5.2/editors/nla/editing/strip.html) describes evaluating constraints and drivers into keyed transforms, with separate options for visual keying and clearing constraints. The [4.4 animation release notes](https://developer.blender.org/docs/release_notes/4.4/animation_rigging/) explain action slots and cases where assigning an Action does not assign a usable slot. Current documentation was reviewed; the installed Blender version was not changed.

## Maintain three explicit artifacts

Proposed workflow: maintain an editable authoring file, an export evaluation copy, and the imported runtime animation. The authoring file contains controllers, constraints, helper objects, and artist-facing settings. The export copy contains the evaluated motion intended for the destination skeleton. The runtime artifact is the actual imported result. Each should have its own identifier and a recorded relationship to the others.

Do not destroy the authoring controls after baking. A baked sequence can reproduce sampled transforms while losing the animator’s intended handles, constraint relationships, and editable contact setup. If the user later asks for a wider anticipation or a different hand target, the authoring rig provides a meaningful place to make that change. Repeatedly editing a flattened export can compound errors and make the original performance harder to recover.

Document which bones are controls and which are export targets. Similar names are not sufficient. A “spine” controller can distribute motion into the rigid torso’s final transform without implying an articulated spine exists in classic R6. A foot target can help position a rigid leg without creating a runtime knee or ankle. The final visible articulation must still be evaluated on the destination body.

## Make action and slot selection observable

Before export, identify the active object, the intended Action, the assigned slot, the relevant NLA state, the scene frame range, and the export rig. Record these as a concise receipt. A correct Action name alone does not prove the selected skeleton is actually being animated by it. A hidden strip or unexpected slot can alter the evaluated result while the viewport still looks plausible.

Create a short sentinel gesture that is unmistakable: one shoulder rotates, the opposite leg remains still, and the head turns briefly near the end. Export it before a long cutscene. If the imported result contains only head movement, wrong duration, or a mirrored arm, investigate the artifact selection and mapping. Do not add extra keys to the production animation until the sentinel path is understood.

Check object-level travel separately from pose-level motion. Moving a master object across the Blender world may be useful for staging a cinematic, but the runtime game may own travel through character movement. The export contract should specify whether world displacement is retained, removed, or represented by a separate staging path. Otherwise the character may travel twice or appear stationary when travel was expected.

## Bake with a comparison, not a ritual

Choose a bake sampling policy against the motion’s highest-risk intervals. A rapid wrist-like visual gesture in R6 is actually carried by the rigid arm and perhaps the torso; it can traverse a large arc between sampled frames. Inspect both keyed instants and selected subframe times. Agreement on integer frames alone does not establish identical interpolation between them.

Preserve a copy before any option that clears constraints, parents, or curves. Those options have different effects. A blanket “clear everything” instruction is not a production method. After baking, compare the evaluated source and baked skeleton at the same times with the same coordinate basis. Use a contact witness at the sole or prop grip, plus a silhouette view, rather than relying only on bone centers.

Only reduce keys after the export path is stable. The reduction criterion should include contact drift, angular continuity, pose readability, and timing. File size is a secondary concern when the performance is not yet preserved. Record the largest visible or measured deviation in a controlled test; do not claim a zero-error round trip without an appropriate comparison.

## Claude production directive and acceptance

Claude must state which artifact it is editing and which skeleton it is exporting. Negative prompt: do not export the prettiest visible control armature by guesswork; do not overwrite the only editable source; do not assume a rig author’s compatibility claim validates our exact tool versions. When a package’s versions differ across a long forum post, capture the relevant subsection and resolve the intended combination before using it.

Acceptance requires a saved editable source, a versioned export receipt, a verified skeleton mapping, and an imported sentinel comparison before a full production clip. The final attack must still be reviewed continuously on actual R6 geometry and through the normal gameplay camera. This note supplies a proposed protocol and primary-source review only; it contains no imported animation, measured contact error, or verified plugin installation.

## Related

- [Equipment topology](06%20Export%20equipment%20animation%20with%20a%20stable%20joint%20topology.md)
- [Curve representation](07%20Preserve%20anime%20timing%20through%20curve%20representation%20changes.md)
- [Runtime provenance](10%20Separate%20editor%20preview%20changes%20from%20runtime%20regressions.md)
- [Earlier export continuity](../../R6%20Production/Mechanics/04%20Preserve%20rotation%20and%20contact%20across%20Blender%20export.md)
- [Constraint baking](../../Development%20Studies/Animation%20and%20rigging/Constraint%20baking%20without%20changing%20the%20pose.md)
- [Minimal round-trip specimen](../../Development%20Studies/Animation%20and%20rigging/A%20minimal%20animation%20round-trip%20witness%20scene.md)
