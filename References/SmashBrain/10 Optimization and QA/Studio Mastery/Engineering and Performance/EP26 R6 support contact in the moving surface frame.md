---
title: "R6 support contact in the moving surface frame"
date: 2026-10-25
tags: [smashbrain, engineering, r6, contact, animation-diagnostics]
review_state: primary-source-reading-and-offline-synthetic-tests
runtime_tested: false
---

# R6 support contact in the moving surface frame

## Evidence and distinct failure

A planted leg moves through world space because the floor moves, and a diagnostic incorrectly calls that foot sliding. Roblox CFrame provides world/object-space transform operations. Source: [CFrame](https://create.roblox.com/docs/reference/engine/datatypes/CFrame), relevant API descriptions read 2026-10-25. This study applies that coordinate distinction to an original bounded support-contact witness. It does not infer a contact solver or add anatomical joints to R6.

## Original contact declaration

Declare the support interval and the contact proxy before measuring. Standard blocky R6 does not supply a separate articulated foot and ankle for this analysis. A chosen point near the bottom of a leg is a proxy whose local placement must be recorded. The same proxy must be used throughout the comparison. Changing it midway can create or hide apparent sliding even if the actual animation is unchanged.

Declare which surface the proxy is expected to contact and how that surface moves. Transform the point into the surface's evaluated local frame at every sample. For the isolated fixture here, the support plane is rigid and local Y-up; tangential motion uses local X and Z, and normal error uses local Y relative to the declared contact height. This is not a model of deforming ground or arbitrary collision geometry.

A support change is a boundary, not a data repair. If the character transfers from a platform to the ground, split the interval and describe the transition. The checker rejects a changed surface or proxy identity within one declared hold. It does not average unrelated spaces into a single reassuring number.

Actor identity and character generation must also remain fixed. A newly spawned character can reuse the same leg name while representing a different physical subject. The diagnostic rejects mixed generations instead of calling the teleport between them foot sliding.

The support transform must come from the actual intended surface, independently of the measured leg. Constructing a reference frame that follows the proxy itself can force relative motion toward zero by definition. A perfect number from that circular reference proves nothing about foot placement. Keep the collector's object identities and transform derivations reviewable.

## Executed mathematical witnesses

The first fixture moves and rotates a rigid platform while keeping the contact point fixed in its local frame. World coordinates change, but measured local tangential excursion is zero. That is the intended negative control against diagnosing platform motion as sliding.

The second fixture moves the local contact point one stud away at the middle sample and returns it to the start at the final sample. Endpoint displacement is zero, but maximum excursion is one stud and sampled path length is two. Thus matching the first and last pose does not establish a planted hold. These literal values are verified by the original Python tests.

Normal error is measured against the declared surface height, not only against the first sample. A point that floats at the same wrong height throughout the interval should not pass because its height never changes. The tool also reports sample spacing and sampled speed. It explicitly warns that motion between samples can exceed every reported measure.

## How Claude should use the evidence

First decide whether the phase is intended to hold, pivot, slide, step, take off or land. A controlled pivot may legitimately move the chosen proxy; a support point fixed by fiat can distort a good motion. The metric describes a declared constraint, while the animator decides whether that constraint matches the action and reference. Review body balance, root travel and silhouette with the measurement.

For a later authorized source/destination comparison, record the same evaluated proxy, support frame and sample times in both environments. Preserve frame-rate basis and actual source timing. Inspect the transition into and out of contact, not just the middle of the hold. If the source holds correctly and destination slides, investigate export, playback and root motion before re-authoring the pose.

## Acceptance and limits

The tool imports no Blender or Roblox modules. It consumes supplied point/pose samples, rejects scale/shear through the earlier rigid-transform helper, and cannot authenticate where samples came from. No live R6 footwork was measured here. It cannot establish collision, weight distribution, force or artistic appeal.

A single fixed proxy also leaves rotation unconstrained. A leg can rock around that point while another part of its bottom edge intersects the floor. If contact-patch orientation matters, inspect additional declared points or the actual rigid leg silhouette. Zero proxy drift must never be described as proof that the whole leg is planted correctly.

Acceptance for a real animation requires the intended contact behavior, continuous visual evidence and a justified tolerance relative to scale and camera. Do not apply a universal zero-motion rule to every punch or kick. Preserve the approved body and locomotion; this diagnostic is for identifying a specific source of awkward footwork.

## Claude task prompt

“Declare the R6 contact proxy, intended support behavior and moving surface frame. Measure interior tangential excursion and absolute height error, not only world drift or matching endpoints. Separate intentional pivots from slips, then compare source and destination motion without changing approved locomotion.”

Related: [Historical contact repair order](../../../02%20R6%20Animation/Directed%20Production/Eclipse%20and%20Animation/13%20Historical%20Bane%20failure%20study%20and%20repair%20order.md), [Key-density evidence](EP20%20Key%20density%20requires%20motion%20error%20evidence.md), [Diagnostic guide](Tools/Presentation%20evidence%20guide.md), [Index](INDEX.md)
