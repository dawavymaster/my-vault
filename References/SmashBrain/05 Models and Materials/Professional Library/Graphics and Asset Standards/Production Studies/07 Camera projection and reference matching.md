---
title: "07 Camera projection and reference matching"
tags: ["smash", "graphics-production", "claude-execution"]
date: 2026-10-24
type: original-production-study
---

# 07 Camera projection and reference matching

**Evidence status:** Original production synthesis. Linked primary passages inform the distinction being discussed; proposed tests were not executed. No live game, model, animation, profiler or audio changes are claimed.

Primary references: [Cameras](../glTF/Cameras.md), [glViewport](../OpenGL/glViewport.md), [glDepthRange](../OpenGL/glDepthRange.md).

The glTF camera reference separates view transforms from perspective or orthographic projection and documents vertical field of view, aspect ratio and clipping parameters. Native renderer references describe related viewport and depth concepts. These are useful distinctions for matching a reference, even though the production camera must use the supported Eclipse and Roblox workflow.

Do not begin by deforming a model until it matches a screenshot. First determine whether the reference is perspective or approximately orthographic, identify its aspect ratio and note the apparent camera height and angle. Choose stable landmarks that reveal the relationship: vertical edges, parallel lines, a face plane or an object of known proportion.

Separate framing from perspective. Moving a camera and changing field of view can preserve the size of one object while changing relative scale and depth relationships. If the near hand looks too large but the torso matches, investigate camera placement and projection before shortening the hand. Keep the model unchanged during the camera-fitting pass.

For a Hulk cinematic close-up, preserve the approved avatar representation. Match the intended sense of mass through camera height, distance, pose and scene relationships before proposing a different body shape. A low camera alone does not guarantee weight; the support pose and contact still need to work.

Record the target frame, camera transform, field of view and viewport aspect used for a comparison. Test another frame or angle to ensure the model was not distorted to fit one view. Review near clipping during large arm or weapon motion and verify that important objects do not vanish when the camera approaches.

Acceptance requires an overlay or side-by-side comparison with stated limitations, followed by playback of the actual shot. A still establishes framing but not pacing, stabilization or continuity. Claude should explain which mismatch came from projection, pose, geometry or lighting and show a controlled correction. No camera was manipulated in this research batch.

Related: [01 Export contracts before visual polish](01%20Export%20contracts%20before%20visual%20polish.md), [08 Animation interchange is not animation direction](08%20Animation%20interchange%20is%20not%20animation%20direction.md), [18 Genre visual clarity and accessibility transfer](18%20Genre%20visual%20clarity%20and%20accessibility%20transfer.md), [Study index](INDEX.md).
