---
title: 51 Camera framing - in-frame does not mean visible
date: 2026-10-26
tags: [cutscenes, R6, reference-study, production-guidance]
evidence: sampled-frames-and-primary-documents
implementation_tested: false
---

# 51 Camera framing - in-frame does not mean visible

## Verified platform distinction

The official [Roblox Camera reference source](https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/classes/Camera.yaml) states that WorldToViewportPoint reports projected position, depth and whether a point lies on screen; it does not raycast, so an obscured point can still return true. FieldOfView is vertical, while FieldOfViewMode controls which measure is preserved on resize. GetPartsObscuringTarget can identify intervening parts, but it does not supply ordered hit details; raycasting serves a different inspection need. Scriptable camera mode prevents the default camera scripts from moving or updating that camera. Selected primary text is saved in [the source receipt](../Records/camera-primary021.json).

## Why the distinction matters in a fight

In the VexMex three-actor preview, a near torso and arm can cover another actor while both remain inside the frame. Janxt's corridor fight also uses arms and close faces that consume much of the image. A rule that checks only the character root's projected coordinates would accept these compositions without knowing whether the attacking hand, receiver or contact is visible. These are visual observations, not tests of either creator's camera code.

Define what the shot must communicate. For a punch, that might be the attacking shoulder, hand and receiving region. For a reversal, it might be the receiver's gaze and the entering opponent. For a transformation, it might be the character's silhouette before and after the main flash. Test those landmarks individually and then inspect the actual rendered image. A set of visible points is still not proof that the whole silhouette reads well.

## Offline projection exercise

The accompanying [projection exercise receipt](../Records/framing-lab021.json) records nine passing synthetic assertions. Its camera-space convention is positive Z forward; Roblox's camera convention requires an explicit adapter before any use. With a 60-degree vertical field of view, a point at (6, 0, 10) projects to horizontal normalized coordinate approximately 0.792 in a 16:9 frame but 1.424 in a 9:16 frame. The first is inside the horizontal image bounds; the second is outside. This demonstrates an aspect-ratio problem without claiming that a real character was rendered or tested.

The exercise also distinguishes a centered root from an outlying body point, rejects a point behind the camera, and leaves occlusion unverified. It does not inspect meshes, terrain, accessories, transparency or actual engine behavior. The assertions validate the small mathematical exercise only. They do not certify production camera safety or performance.

## A useful camera review pipeline

First, project required landmarks under the intended aspect ratios. Second, inspect occlusion using an appropriate scene query and understand that query's limitations. Third, review the actual image for silhouette, competing effects and readability. Finally, test the transition into and out of the shot. Each stage answers a different question; none replaces the next.

An intentional obstruction can be good direction. Record its purpose and the moment when information returns. A reveal may hide the receiver until a counterattack, while a foreground shoulder can create depth. The failure is an obstruction that removes necessary information without a planned recovery. Do not automatically zoom out whenever any body part crosses the frame; that can destroy the intended composition. Adjust the shot based on its information requirement.

## Claude production assignment

Retrieve current camera and movement rules, then prepare a shot card listing required landmarks, allowed occlusions, aspect variants, entry state and handback state. Author the planned camera in Eclipse and verify it in an authorized test context. Preserve and restore the relevant camera/controller state; do not leave Scriptable mode active accidentally. Show the fixed-wide action beside the final shot. Reject a report that equates an on-screen boolean with visibility, or that calls the offline exercise a Studio test. Pair with [action ownership](48%20Three-actor%20fights%20-%20visibility%20and%20action%20ownership.md) and [receiver trajectory](50%20Janxt%20throws%20-%20receiver%20trajectory%20before%20impact%20decoration.md).
