---
title: "Diagnose foot sliding in the correct reference frame"
date: 2026-10-25
tags: [smash-universe, cinematics, r6-animation, contact-analysis]
---

# Diagnose foot sliding in the correct reference frame

## A visible screen drift is not yet a contact diagnosis

In a cinematic orbit, a perfectly stationary foot can change screen position. On a moving platform, a correctly planted foot can change world position. During a pivot, some foot corners can move while an intended contact point stays fixed. Before Claude “fixes the sliding,” it must state what is supposed to remain attached to what. Otherwise a screen-space correction can introduce actual world-space sliding.

The current Roblox CFrame documentation lists distinct point and vector conversions between object and world space. Those method signatures were checked. This note does not claim to have executed them in Studio. The original numerical experiment linked below uses plain Python rigid-transform algebra to expose a narrow geometric problem; it does not validate a Roblox animation system or a full R6 contact solver.

## The minimum measurement record

For each intended contact interval, record the support object, the chosen contact point or patch, and its coordinate frame. On a fixed floor, world coordinates are adequate. On a vehicle or platform, record the point relative to that support so its expected world movement is not reported as a defect. During a released contact, stop evaluating the old anchor as though the foot remains planted.

Measure a point on the visible rigid foot geometry, not only the model root. A fixed root does not imply a fixed foot. A root can translate while a foot stays fixed through compensating rotation; a root can remain still while the foot travels in an arc. Inspect several corners when the whole sole should contact a plane. One perfectly anchored point cannot prove that the rest of the foot stays above the surface.

Use camera images to evaluate appearance and scene transforms to evaluate attachment. They answer different questions. If only video exists, mark support conclusions as observational and uncertain where occluded. Do not invent hidden world coordinates from a perspective image. A floor grid and a neutral side-view diagnostic export can make the evidence clearer, but they do not remove every ambiguity.

## What the offline experiment actually proves

The test uses a local point `(0.7, -3, 0.4)` and an initial translation `(0, 3, 0)`. Rotating the entire rigid assembly around its unchanged origin moves that point. At 45 degrees of yaw, its distance from its original world anchor becomes approximately 0.6171 arbitrary scene units. Updating translation with `anchor - rotation * local_point` preserves that one anchor. Across eight sampled yaw angles, the largest residual is approximately `1.11e-16`, within ordinary floating-point noise.

A second check projects the same stationary anchor through four original pinhole-camera configurations. A 90-degree orbit changes its horizontal image coordinate by approximately 87.58 pixels in the chosen 1280×720, 50-degree vertical-field-of-view setup while world displacement remains zero. These are computed coordinates, not rendered or Roblox viewport measurements. They illustrate why screen movement alone cannot establish sliding.

This proves only the tested algebra and its implementation in the small Python exercise. It does not prove good footwork, a valid sole orientation, collision avoidance, an achievable Motor6D pose, or sensible balance. Applying that translation blindly to a live character could move the other foot or violate gameplay ownership. The experiment is a diagnostic illustration, not a runtime fix to paste into the game.

## A proposed authoring repair exercise

Take a short Eclipse shot with an intended planted pivot. Define the support interval first. Compare the actual foot attachment with the desired anchor, then inspect root, torso and whole-leg rotations together. If the contact is meant to release, author that release clearly instead of forcing the entire action to obey the old anchor. If both feet must remain planted, recognize that two-point and sole-plane constraints are more restrictive than this one-point example.

Repeat the diagnostic with the cinematic camera fixed and then with the final camera orbit. If the measured attachment stays correct but the foot seems unstable on screen, inspect perspective, occlusion, motion blur and the silhouette of the leg. If attachment error grows while the screen appears stable, the camera may be masking the defect. Accept neither measurement nor beauty view alone as the complete verdict.

Keep rigid R6 geometry unchanged. Use the approved animation pipeline and preserve locomotion. Do not cure a foot problem by adding knee joints, replacing the movement pack or altering current combat recovery. The handoff should name the failed contact interval, its support frame and the specific authoring change, then request an actual export review. That evidence is a useful basis for revision; “the feet look weird” is only the beginning of the diagnosis.

## Sources and local evidence

- [Roblox CFrame documentation](https://create.roblox.com/docs/reference/engine/datatypes/CFrame) — current method signatures checked; no Studio execution.
- [Offline transform results and scope](Records/session003-contact-math.json)
- [Reproducible offline Python experiment](Records/session003_contact_math.py)

Related:

- [Foot contacts and landing receivers for rigid R6](05%20Foot%20contacts%20and%20landing%20receivers%20for%20rigid%20R6.md)
- [Translate flexible reference poses into rigid R6](29%20Translate%20flexible%20reference%20poses%20into%20rigid%20R6.md)
- [Jacobus Jin reference and sampled-contact limits](30%20Jacobus%20Jin%20reference%20and%20the%20limits%20of%20sampled%20contact.md)
- [Separate trajectory, timing and twist](31%20Separate%20trajectory%20shape%20from%20timing%20and%20body%20twist.md)
- [Lane index](INDEX.md)
