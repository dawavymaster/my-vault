---
title: 34 Camera playback - deliberate holds and accidental stepping
date: 2026-10-26
tags: [cutscenes, R6, reference-study, production-guidance]
evidence: sampled-frames
implementation_tested: false
---

# 34 Camera playback - deliberate holds and accidental stepping

## Verified API scope

The current [Roblox Camera reference](https://create.roblox.com/docs/reference/engine/classes/Camera) exposes CFrame, FieldOfView and ViewportSize and marks Interpolate deprecated. The current [RunService reference](https://create.roblox.com/docs/reference/engine/classes/RunService) documents BindToRenderStep and UnbindFromRenderStep; its example receives elapsed frame time. These narrow checks support a diagnostic plan. They do not prove that the owner's current camera controller is wrong or that a particular Eclipse export format is installed.

The creator's [Eclipse Blender repository](https://github.com/riftkuro/eclipse-blender) was checked through GitHub. The main commit remains7a55be9f5cd29d6279c1fd65e05ae5777ee18c41, the same revision used by the existing local companion-take witness. No new bridge implementation or destination import test was performed. Read the prior [EP35 witness](../../10%20Optimization%20and%20QA/Studio%20Mastery/Engineering%20and%20Performance/EP35%20The%20Eclipse%20companion%20take%20is%20not%20a%20glTF%20export.md) before making compatibility claims. The official tutorial's web fetch was throttled and the forum page was inaccessible this session; neither failure was bypassed.

## Start with the intended temporal language

A held pose, a deliberate hard cut and an accidental time-sampling jump can all look discontinuous in isolated images. Classify the intended event before choosing a repair. A hard cut changes viewpoint at a planned boundary. A stepped animated hold preserves a pose until the next chosen pose. An unintended jump violates the planned trajectory or timing. Automatically interpolating every discontinuity can erase the intended style while leaving the actual playback bug unresolved.

Write a tiny camera specification for each shot: start pose, end pose, intended duration, target framing, field-of-view behavior, cut boundary and whether the shot contains deliberate holds. Include the actor or prop the shot must explain. A path with no information goal can remain technically smooth and still feel directionless.

## Diagnostic matrix for Claude

Capture the same short take under a fixed camera, then with the authored camera. If only the authored camera version looks twitchy, inspect camera ownership, temporal sampling, look-target stability and export interpretation. If both versions show the same body discontinuity, inspect animation ownership, tracks and root/contact planning. If the artifact appears only with effects, inspect effect timing, opacity and camera shake. These are controlled comparisons, not assumptions about the source of a fault.

Next compare playback at two different render rates while preserving the same intended take duration. Do not increment an animation-frame counter once per rendered frame and assume the authored time will remain correct. A time-based evaluator should locate the intended position in the take according to elapsed playback time and the source's actual timing contract. Whether to interpolate between samples depends on that contract and the intended style. A Moon-derived per-frame CFrame example in the vault is not universal documentation for Eclipse.

Test the first frame, the last frame, a restart, a skip and an interruption. Assign one owner for the camera during the take and specify how control returns afterward. A stale callback or competing controller can create motion that resembles bad keyframing. Verify cleanup and restoration in an isolated test place before changing the live game. This session performed no such runtime test.

## Framing and animation are coupled

Field of view changes apparent spacing and the amount of background in the image. A body pose that reads clearly in a wide fixed test may overlap badly in the intended close composition. Check the actual viewport framing, including the subject's feet when contact is important. Do not use camera shake to hide a pose that has not been staged successfully.

For R6 anime performance, preserve intentional pose accents while controlling unwanted high-frequency motion. Use a fixed diagnostic camera to judge whole-leg support and root arcs; use the intended camera to judge appeal and emphasis. Compare both before changing interpolation. A smoother curve is not necessarily a better action if it weakens anticipation or makes the contact drift.

## Compact implementation prompt

Read the relevant existing controller and the verified export contract. Produce a minimal isolated reproduction of the suspected discontinuity, with source timestamps and a stated expected result. Compare fixed-camera, authored-camera and effects-off playback. Identify whether the defect belongs to authoring, export, temporal evaluation, ownership or presentation. Preserve deliberate cuts and holds. Return measured evidence and remaining uncertainty. Do not rewrite approved locomotion, add fake R6 joints, install an unverified plugin, or claim that a successful source-side export proves a successful Studio import.
