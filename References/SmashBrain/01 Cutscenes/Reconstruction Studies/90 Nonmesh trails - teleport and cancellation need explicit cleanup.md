---
title: 90 Nonmesh trails - teleport and cancellation need explicit cleanup
date: 2026-10-26
tags: [VFX, nonmesh, Trail, lifecycle, optimization]
evidence: sampled-images-primary-text-original-exercises
implementation_tested: false
---

# 90 Nonmesh trails - teleport and cancellation need explicit cleanup

## Verified API facts

Official [Trail documentation](https://create.roblox.com/docs/reference/engine/classes/Trail), with selected definitions saved in [primary026](../Records/primary026.json), distinguishes stopping emission from removing existing segments. Disabling `Enabled` stops new segments; old ones remain until their lifetime expires. `Clear()` removes existing segments, and emission must also be disabled when new ones must stop. `FaceCamera` changes orientation toward the current camera and can affect existing segments. `WidthScale` scales the distance between the two attachments. `MinLength` governs movement needed for another segment; below that threshold the current segment's endpoints move. A zero `MaxLength` leaves lifetime as the length-limiting mechanism. These are documentation facts, not observations of a live SMASH effect.

## The cinematic failure to prevent

A portal arrival, scene skip or actor reposition can move attachments a large distance. If a trail continues across that discontinuity, the image may acquire an unintended line connecting old and new positions. That is a production risk to test, not a reproduced bug from this session. The portal footage in [84 Portal entrances - direct attention before the reveal](84%20Portal%20entrances%20-%20direct%20attention%20before%20the%20reveal.md) establishes a useful visual target but does not reveal whether its author used Roblox Trails at all.

For an original effect, write a lifecycle with prepare, active, decay, cancelled and released states. Specify what owns the attachments and what event can move them discontinuously. A normal weapon swing should often decay naturally. A scene cancellation may require immediate removal. A teleport may require ending the old visual history and starting a fresh one after placement. Different causes should not all share a delayed cleanup chosen only because it looks acceptable in one preview.

## Proposed ordering to validate

On a discontinuous relocation, a candidate sequence is to disable emission, clear old segments, reposition the owning rig and attachments, then enable only when the next intentional motion begins. This ordering is an untested proposal. Validate it in the actual update context; do not infer precise scheduling behavior from these API descriptions alone. On a normal finishing swing, compare leaving residual segments to expire with clearing immediately. Choose according to the intended visual decay and interruption rules.

When reusing an effect object, restore all relevant settings and references. A trail that inherits an old lifetime, width curve, attachment or enabled state can look inconsistent even when the new animation is correct. Use one clearly responsible owner for activation and teardown. Record cancellation reasons so an animator can distinguish an intentional cutoff from a missing event. Do not change combat duration to conceal visual cleanup failures.

## Camera and performance checks

A Trail is a surface generated through space, not a solid volume. Test a frontal, side and moving-camera view; inspect crossings, apparent thickness and visibility. Compare `FaceCamera` behavior deliberately rather than enabling it as a universal quality switch. With two viewers at different camera angles, a visually successful result on one client may not represent the other. Such testing remains outstanding here.

Measure the effect in an isolated scene and at the intended concurrent count. Record frame time, projected coverage, lifetime and visible segment behavior. A low object count is not sufficient evidence of low rendering cost. A very long trail can cover much of the screen, and several translucent layers can overlap. Optimize based on measured bottlenecks while preserving the source-to-destination cue.

## Compact Claude test request

Create an isolated rigid-R6 witness sequence with a normal swing, a deliberate hold, a teleport, a skip and object reuse. For each, save expected behavior and observed behavior separately. Include a body-only view and three camera angles. Fail stale cross-scene ribbons, trails continuing after cancellation, incorrect reused attachments or a width change that obscures the hand. This session provides the test design and API evidence only; it contains no executed Studio implementation. Connect to [82 Lightning breakdown - background tests do not reveal implementation](82%20Lightning%20breakdown%20-%20background%20tests%20do%20not%20reveal%20implementation.md) for background and layer tests and [85 Weapon reveals - continuity must survive the glamour shot](85%20Weapon%20reveals%20-%20continuity%20must%20survive%20the%20glamour%20shot.md) for prop continuity.
