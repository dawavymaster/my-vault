---
title: "01 Evidence-based scene reconstruction"
tags: [cutscenes, reconstruction, prompting, r6]
date: 2026-10-26
status: research-and-original-guidance
implementation: false
---

# 01 Evidence-based scene reconstruction

## Purpose and evidence boundary

The owner wants practical reconstruction knowledge: how to reproduce and manipulate the construction of a strong game scene, rather than merely collect its link. A useful reconstruction packet records what happens, where attention goes, how actors and effects move, and which controls can reproduce those relationships. It must also expose missing evidence. The source video does not reveal every joint transform, camera lens or particle setting. Calling an inferred setting exact makes the next iteration harder because the animator stops looking for the real cause of a mismatch.

Use four evidence labels beside individual claims. **Observed** means visible in a named frame or reviewed playback interval. **Measured** includes a method, coordinate convention and uncertainty. **Estimated** is a candidate explanation consistent with the visible evidence. **Tested** names the particular fixture and result; it does not mean the complete game is validated. A selected still establishes composition at that instant. It does not establish interpolation, contact quality, audio synchronization or the exact frame of a cut.

## Build a scene specification before editing keys

Record the source URL, local file, SHA-256, decoded duration, image dimensions and nominal frame rate. Keep the source timestamp separate from the new animation's frame number. Crop comparisons to the same active image area, excluding letterboxing. State whether source frames are constant rate; when this has not been checked, use timestamps and do not pretend every frame has an identical interval. Preserve the untouched reference and work from separately named review outputs.

Make a shot ledger with approximate start and end, dramatic purpose, actors present, support surface, camera relation, dominant silhouette, prop ownership, effect origin and exit condition. A cut interval first discovered between two samples remains a bracket until consecutive-frame inspection narrows it. For example, the Sukuna raid-intro samples change from a close figure at6.4seconds to a much smaller distant body at6.8seconds. Those observations justify a staging transition inside that interval; they do not establish a cut at exactly6.6seconds.

Represent framing with normalized coordinates inside the active image. Track head center, torso center, attack extremity, contact point and target center when visible. Mark hidden points as unavailable instead of guessing through occluders. Normalized positions allow comparisons across capture resolutions. Keep screen height of the character and distance to the frame edge because a pose can have the correct joint shape yet feel wrong when framed too small or clipped too early.

## Solve the reconstruction in a useful order

First reproduce the arrangement of actors and the major changes in distance. Then solve the camera and body silhouette together at a few key moments. Lock those decisions long enough to diagnose them. Match the primary action timing next: preparation, commitment, contact, overshoot and recovery. Add the receiver's reaction and the prop relationship. Add effects only after the action is readable without them. Finish with light, texture, sound and the permitted camera accent.

Camera distance and focal length are not independently recoverable from a single flat picture without additional assumptions. Roblox documents FieldOfView as a vertical angle, clamped to1–120degrees. That tells us what the engine property means, not what value another creator used. Use several moments and environmental landmarks to compare candidate camera settings. A wide lens nearby and a narrow lens farther away can produce similar actor sizes while producing different relative depth and foreground expansion. [Camera API](https://create.roblox.com/docs/reference/engine/classes/Camera).

On rigid R6, solve the torso/root and shoulder/hip relationships that create the visible action. Do not fabricate elbow or knee joints to make the source pose easier. A crouch uses whole-leg rotation and torso placement with believable support. Exaggeration can increase the line of action, silhouette separation, anticipation contrast and overshoot; it is not permission to detach feet or insert uncontrolled tremor. Keep the approved locomotion and current combat exceptions intact when eventually integrating an authored scene.

## Manipulate a scene without destroying it

Retiming should preserve the relationship between actor contact, reaction, camera accent, light pulse, sound and effect release. Use shared semantic events rather than unrelated delays. A piecewise time map can lengthen a reveal while leaving the contact burst short. Do not apply the same scale to physics, particle lifetime and all gameplay windows automatically: each has a separate production owner. When changing viewpoint, recheck foreground occlusion, weapon silhouette and projected contact. When changing a character, rebuild the weight and intention, rather than swapping the model into an incompatible performance.

For Eclipse, use a verified current project/export as the binding contract. The existing training notes document layers, camera authoring and dynamic parenting, but they do not justify inventing an Eclipse runtime method. Forge owns the authored effect's phases; the surrounding sequence owns start, replacement and cleanup. A Roblox AnimationTrack can expose named animation markers through GetMarkerReachedSignal; a marker is a timing cue, not proof that a client has earned damage. [Animation events](https://create.roblox.com/docs/animation/events).

## Review and repair

Compare the reference and candidate at the same semantic moments, not merely the same percentage of file duration. Review once at normal speed, then examine the contact and transition intervals. Capture an animation-only version, a camera-only diagnostic, effects isolated by layer, and the complete candidate. If the arm appears to twitch, determine whether the joint curve, camera, root owner or overlapping tracks caused it before adding smoothing everywhere.

Use explicit failure questions. Does the receiver move before any visible cause? Does a planted foot drift in world space? Does a held item switch hands between shots? Does the camera erase the anticipation by cutting too late? Does an effect hide the only readable contact frame? Does recovery establish a support pose before gameplay resumes? The answer must name an interval and a corrective action. A numeric score without these observations is not actionable direction.

The reconstruction is ready only after the actual exported candidate survives those checks. No exported scene was created or tested in this research session. The six accompanying studies provide observed landmarks and proposed implementation decisions, not recovered original animation data.

Related: [Raid-intro direction](02%20Sukuna%20raid%20intro%20-%20scale%20and%20reaction.md), [Frigid Rush layers](03%20Frigid%20Rush%20-%20contact%20and%20effect%20phases.md), [Reconstruction prompt](07%20Claude%20reconstruction%20production%20brief.md), [Current rules](../../99%20Vault%20Administration/Rules/Owner%20preferences.md).
