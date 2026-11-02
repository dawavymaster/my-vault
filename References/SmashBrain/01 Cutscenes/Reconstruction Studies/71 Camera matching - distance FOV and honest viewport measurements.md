---
title: 71 Camera matching - distance FOV and honest viewport measurements
date: 2026-10-26
tags: [cutscenes, camera, reference-matching, measurement, optimization]
evidence: sampled-images-primary-documents-original-exercises
implementation_tested: false
---

# 71 Camera matching - distance FOV and honest viewport measurements

## The problem

An AI often attempts reference matching by changing field of view until a character looks approximately the right size. That can match one silhouette while producing the wrong relationship between foreground, subject and background. A single screenshot also does not uniquely identify the original camera. Record a plausible reconstruction with uncertainty rather than inventing an exact lens or camera coordinate.

The new [camera arithmetic receipt](../Records/camera-experiment024.json) is an original pinhole experiment. A two-unit subject ten units forward at a vertical field of view of sixty degrees occupies approximately 0.1732 of image height. A thirty-degree view at approximately 21.547 units matches that subject height. An equal-sized object ten units farther behind the subject occupies approximately 0.0866 in the first setup and 0.1183 in the second. Matching the hero therefore does not match background scale. Seven arithmetic checks pass; none is a Roblox runtime or Eclipse test.

The model uses positive forward scalar depth. Do not paste that assumption into a CFrame implementation without converting the engine's coordinate convention. It ignores occlusion, lens distortion, safe areas and perspective deformation across a thick character. Its purpose is to expose an otherwise hidden variable, not to recover production camera data from an image.

## Engine facts and measurement limits

The official [Camera documentation](https://create.roblox.com/docs/reference/engine/classes/Camera), checked through the [creator-docs definition](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/Camera.yaml), distinguishes camera pose, field of view, viewport and focus. ViewportSize uses safe-area UI units rather than necessarily native display pixels. WorldToViewportPoint reports projection and bounds, not occlusion. Focus affects rendering priority rather than aim. Scriptable camera work must manage its own updates. These facts constrain the proposed workflow; they do not establish that any existing game camera is configured correctly.

## Original reference-matching method

Choose three anchors at different depths: a foreground shoulder, the main subject and a distant doorway or landmark. Record normalized positions and approximate bounding heights relative to the actual picture region, excluding letterbox bars. Record the horizon and visible convergence lines separately. First choose a camera position that produces convincing depth relationships; then adjust field of view and aim for framing. Recheck all anchors after every change. If only one anchor improves while two worsen, revisit position instead of endlessly tightening the lens.

Use [Moon Day's outdoor exchange](https://www.youtube.com/watch?v=Dkj1zQ1eLSc) at 405–535 seconds as a practical exercise: the red vehicle, the group and the hooded foreground figure provide separate depth cues. Source topology can be flexible; reconstruction in SMASH remains rigid R6. Measure composition, not unauthorized body bending.

## Acceptance packet

Claude should provide the reference timestamp, three anchor measurements, the assumed camera convention and two candidate camera setups. Include a side-by-side image at the same picture aspect ratio and a second aspect-ratio check. A matching subject height is only one criterion. Test framing, occlusion and cut transitions separately. Claim pixel accuracy only after actual measured comparison; do not infer it from a visually similar thumbnail. Pair this with [quiet endings](72%20Quiet%20endings%20-%20shared%20attention%20and%20earned%20holds.md) when a camera needs to reveal a shared object of attention.
