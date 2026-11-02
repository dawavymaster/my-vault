---
title: "FOV conversion must preserve framing"
date: 2026-10-25
tags: [smashbrain, engineering, camera, fov, interchange]
review_state: primary-source-reading-and-isolated-math-tests
runtime_tested: false
---

# FOV conversion must preserve framing

## Evidence and question

A camera arrives at the right pose but the character is cropped differently. Roblox defines FieldOfView as a vertical angle in degrees and FieldOfViewMode as the choice of invariant FOV under viewport resizing. The inspected Eclipse conversion derives a vertical angle from the camera view frame and rejects unsupported projection/shift cases. Sources: [Camera](https://create.roblox.com/docs/reference/engine/classes/Camera) and [pinned Eclipse transforms.py](https://github.com/riftkuro/eclipse-blender/blob/7a55be9f5cd29d6279c1fd65e05ae5777ee18c41/transforms.py), reviewed 2026-10-25. Blender documentation pages returned 402; focused official RNA source supplied the fallback evidence for lens/sensor-fit definitions.

## Original framing contract

Never transfer a number labeled “FOV” without its axis, units and projection context. Vertical, horizontal, diagonal and longest-axis angles can differ for the same image. Aspect ratio connects them. A portrait viewport and a landscape viewport should not be assumed to preserve identical horizontal coverage when the vertical angle is held constant.

For a symmetric perspective camera with square pixels, let a be width divided by height. If h is horizontal FOV and v is vertical FOV, `tan(v/2) = tan(h/2)/a`. A diagonal angle uses a divisor of `sqrt(a²+1)` instead. A longest-axis convention uses the horizontal relation in landscape and the vertical angle in portrait. These are geometric formulas for the declared simplified model, not a complete simulation of every Blender camera setting.

The accompanying standard-library witness implements these named conversions and projects asymmetric points. It validates finite inputs, explicit mode, bounded aspect and the declared vertical range. A boundary test initially exposed floating-point round-trip noise at 120 degrees; the implementation now preserves a vertical input directly rather than unnecessarily converting it through trigonometry. The final tests include both endpoints, portrait/landscape behavior and invalid inputs.

## Concrete mismatch exercise

Take a 90-degree horizontal camera at aspect 2:1. Its vertical angle is approximately 53.13 degrees, not 90. Transferring 90 as vertical widens the visible image and changes subject scale even when position and orientation match perfectly. The offline test verifies that conversion numerically. A future destination witness should use a subject with landmarks near the top and side edges so the error is visibly obvious.

Separate source lens metadata from evaluated framing. Blender's sensor fit, focal length and shift can affect the source view. The official RNA source distinguishes angle fields and sensor-fit behavior. Source: [Blender camera RNA](https://github.com/blender/blender/blob/main/source/blender/makesrna/intern/rna_camera.cc), file blob recorded in the session ledger. This source was read on the default branch; it does not establish exact behavior of the installed Blender version.

If the source uses lens shift or a non-perspective projection that the route cannot represent, report the incompatibility. Do not silently center the lens or move the camera to create a superficially similar frame while changing parallax and perspective. A deliberate re-authoring decision may be valid, but it should be named and reviewed as a shot change.

## Acceptance and limits

Compare projected landmarks and actual source/destination images at the same output aspect and timing. Then test the required alternate aspect as a separate composition task. A vertically invariant FOV may preserve the center action while cropping horizontal context on portrait screens; decide whether the directed shot remains readable rather than assuming numerical parity guarantees composition.

Record the actual viewport dimensions for each comparison. A resized preview panel is a changed framing condition, even if neither camera's saved FOV value changed.

The math witness does not include lens shift, distortion, non-square pixels, depth of field, occlusion or engine-specific clipping. It cannot certify a rendered match. No camera was transferred in this session. The result is a precise contract and an executable counterexample to mislabeled FOV, ready to support a later authorized destination test.

## Claude task prompt

“Record source projection, FOV axis and units, sensor-fit context, output aspect and destination FOV mode. Convert through an explicit vertical-angle contract and compare asymmetric landmarks. Reject unsupported lens behavior honestly. Do not move the camera to hide a lens mismatch, and do not call a numerical witness proof of rendered conformance.”

Related: [Camera world transforms](EP18%20Camera%20world%20transforms%20and%20parent%20motion.md), [Depth evidence](EP15%20Depth%20cues%20without%20false%20occlusion%20claims.md), [Math witness guide](Tools/Camera%20witness%20guide.md), [Index](INDEX.md)
