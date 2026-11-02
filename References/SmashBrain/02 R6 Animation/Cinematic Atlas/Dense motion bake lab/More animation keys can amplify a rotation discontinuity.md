---
title: "More animation keys can amplify a rotation discontinuity"
tags: [research, cinematography, animation, ai, verification]
date: 2026-10-16
---

# More animation keys can amplify a rotation discontinuity

The previous support experiment found a small difference between an evaluated IK chain and its once-per-frame transform proxies. This follow-up initially tried the obvious repair: bake more often. Four schedules sample every one, one-half, one-quarter and one-eighth frame. The original rig controls, camera and six rod geometries stay fixed. Only the density of their location and Euler rotation keys changes. Both planted and following-foot variants are retained.

The first result rejects a simple more-is-better assumption. At one-frame spacing, the largest measured endpoint error on 634 probe times (633 are off-grid for denser schedules) is about 0.00864 scene unit. Half-frame spacing reduces it to about 0.00359. Quarter-frame spacing then produces about 0.359, and eighth-frame spacing about 0.388. The denser bake is dramatically worse at particular times even though each stored pose is close to the evaluated source. The raw experiment and its failed assertions remain saved.

The conversion independently chooses an Euler representation for each sampled orientation. The corrected comparison supplies the previous baked Euler to the next conversion as a compatibility reference. This changes the representation continuity while retaining the same source poses, schedules and linear component interpolation. Blender's current mathutils documentation describes this optional compatibility argument for series converted into animation curves. The observed correction here was executed in Blender 4.4.3; it is not inferred solely from the current manual.

With compatible conversion, the planted maximum decreases across the four schedules: approximately 0.00864, 0.00359, 0.00140 and 0.000797 scene unit. At the known failed time 21.3125, the raw eighth-frame bake has about 0.38844 error, while the corrected one has about 0.000741. A new Blender process reproduces those values. The comparison therefore supports a representation repair followed by useful densification for this scene. It does not establish that every animation benefits from the same sampling schedule.

The visual failure is large enough to read in the diagnostic frame. The raw upper arm turns across the torso and separates from the intended downward arm relationship. The corrected and directly evaluated source versions keep that upper segment descending beside the body, with the lower arm reaching forward. The face remains a featureless sphere, the torso a rigid box and the overall action a plain reach. Fixing the flip restores the intended geometry, not expressive acting.

A production assistant should investigate the representation before increasing every export rate. Compare the source, stored key poses and withheld times. Identify whether the error comes from a spatial constraint, an angular branch, a changing coordinate space or the destination's interpolation. Preserve the failing time as a regression case. Increasing storage alone can amplify a conversion defect and make the resulting artifact harder to edit.

This experiment only regenerates six rod transforms. It does not bake a full skinned character, fingers, face, foot orientation or runtime animation format. No glTF, FBX or Roblox import was executed. The useful deliverable is an explicit failure and a tested local correction, with the boundary of that correction recorded.

## Evidence and scope

[Lab evidence](Artifacts/README.md) · [Measurements](Artifacts/experiment.json) · [Compatible comparison](Artifacts/compatible-euler/experiment.json) · [Independent probes](Artifacts/verification.json) · [Targeted verification](Artifacts/targeted-verification.json)

- [Blender mathutils compatibility argument](https://docs.blender.org/api/main/mathutils.html)

## Connections

[Integer-frame agreement can hide a subframe bake mismatch](../Support%20and%20contact%20lab/Integer-frame%20agreement%20can%20hide%20a%20subframe%20bake%20mismatch.md) · [Constraint baking without changing the pose](../../Development%20Studies/Animation%20and%20rigging/Constraint%20baking%20without%20changing%20the%20pose.md) · [Dense motion index](INDEX.md)
