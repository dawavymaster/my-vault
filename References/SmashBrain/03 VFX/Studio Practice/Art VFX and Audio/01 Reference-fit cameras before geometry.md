---
title: "Reference-fit cameras before geometry"
date: 2026-10-24
type: production-study
created: 2026-10-24
tags: [smash, studio-practice, art, research]
status: research-and-original-guidance
implementation_tested: false
---

# Reference-fit cameras before geometry

## Evidence and scope

The primary [blender-agent-studio reference-modeling guide](https://github.com/ifBars/blender-agent-studio/blob/main/docs/reference-modeling.md) separates matching the camera from changing geometry. Its comparison reports can preserve camera, frame and file hashes, and its author warns that a matching projection does not establish a correct three-dimensional object. I read the guide; I did not install or execute its comparison tool. The following procedure is original SMASH guidance, not a claim that this tool is available locally.

## Why this matters to Claude

A model can look too wide because the torso is too wide, the lens is too short, the camera is too close, the character is rotated incorrectly, or the reference was cropped. Those explanations demand different edits. An agent that alters geometry after every visual mismatch can build a progressively less accurate asset while making one screenshot more similar. Treat a comparison as an experiment with controlled variables. The asset revision is the variable under test; the reference, pose, camera and lighting are controls.

Start a reference ledger with each image's origin, exact crop, intended use and uncertainty. A movie close-up may establish material finish without establishing body proportions. A front model sheet may establish width without depth. A comic panel may deliberately distort perspective. Distinguish binding visible details from inferred hidden surfaces. Never present the guessed back of a prop as observed evidence.

## Production procedure

1. Identify stable landmarks: shoulder endpoints, belt center, prop hinge, weapon tip, or the corners of an opening. Mark normalized image coordinates and describe why each correspondence is reliable. Avoid highlights and moving cloth as geometric anchors.
2. Establish the subject's orientation and projection using only primary masses. Keep aspect ratio and crop fixed. Begin with a plausible perspective camera for photographs; use orthographic projection only when the image supports it. Document uncertainty instead of assigning a fictitious lens.
3. Save a named comparison camera. Make a second inspection camera showing depth and a third showing the opposite side. A reference camera is an evidence instrument; a flattering turntable is a different deliverable.
4. Render flat silhouette, neutral clay, and normal materials separately. Silhouette diagnoses boundary shape. Clay diagnoses planes and proportions. Materials diagnose finish. Do not let bloom, depth of field or dramatic shadows obscure geometry failures.
5. Correct one high-impact mismatch, keeping successful regions unchanged. Record what changed and what would falsify the hypothesis. Repeat the same render before judging improvement.

If an automatic silhouette mask is used, inspect it first. Hair, transparent pieces and background edges can corrupt the mask. A mask score cannot establish whether the shape is meaningful, whether a joint can move, or whether a texture is accurate. Preserve masks and image dimensions so later scores remain interpretable.

## Worked SMASH example

Suppose a Wolverine glove reference has long projecting claws and a broad knuckle silhouette. Claude's render looks narrow. First compare wrist center and knuckle endpoints in the fixed camera. If both glove and forearm narrow together, investigate orientation or perspective before editing. If the forearm matches but the knuckles do not, widen only that local mass. Then inspect the three-quarter camera: a flat plate that matches the front is still a poor glove. Finally place the glove on the rigid R6 hand and evaluate clearance at the intended punch and guard poses. This is a physical costume/weapon asset, not permission to use mesh energy effects.

The review packet contains the reference, the same-camera render, a labeled overlay, and independent views. A reviewer should be able to say which surface needs change without opening a long conversation. Where the reference offers no depth evidence, label the depth decision as an artistic adaptation and judge its usefulness for animation.

## Failure modes and acceptance

Reject independent stretching of comparison images, moving the camera between iterations without disclosure, and perfecting hidden detail while the primary silhouette remains wrong. Reject high overlap scores achieved by flattening the model. A valid iteration identifies one corrected discrepancy, retains neighboring forms, and survives an independent view. Final acceptance requires export-scale checks, named attachment points and clearance in intended R6 poses. These are proposed checks; no model was tested in this study.

## Reusable direction

“List the three largest visible mismatches and classify each as camera, pose, geometry, shading or uncertain evidence. Freeze comparison conditions. Fix the highest-confidence structural issue, show identical before/after views and an independent depth view, and state what remains inferred. Do not call the asset accurate solely from a numeric similarity score.”

Related: [Silhouette and interior shapes](02%20Silhouette%20and%20interior%20shape%20reviews.md), [Material proximity classes](03%20Material%20proximity%20classes.md), [Claude review contract](14%20Claude%20art%20review%20contract.md), [Index](INDEX.md).
