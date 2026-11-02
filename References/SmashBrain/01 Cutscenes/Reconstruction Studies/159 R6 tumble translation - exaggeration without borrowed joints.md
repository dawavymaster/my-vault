---
title: "R6 tumble translation - exaggeration without borrowed joints"
date: 2026-10-26
tags: [r6, animation, twelve-principles, contact, source-study]
evidence: sampled-review-and-original-production-guidance
session: 036
---

# R6 tumble translation - exaggeration without borrowed joints

## What was examined

The training-room passage in [ISLE: ALPHA ONE](https://www.youtube.com/watch?v=BkU6nZvDYhg) received 24 chapter samples, 24 closer samples across 470–494 seconds, and every decoded frame in 490.1–491.3. The consecutive set contains 36 frames with recorded presentation timestamps, beginning at 490.12297 and ending at 491.2908. This is a frame-by-frame visual study, not normal-speed playback. Broad source metadata rounds the rate differently; use actual timestamps for this measurement rather than assuming exactly thirty evenly placed frames per second.

At 478.38 a light-clothed actor is inverted above a partition, and at 479.41 the body is more upright. Later, the dark-armored figure appears in the near foreground opposite the light actor. In the consecutive sequence, cyan light overlaps the head/upper-body area in frames 0–2; frame 3 has a large backward body rotation. Frames 8–18 show the torso and held prop sweeping across the image while the head moves below them. During frames 24–35, much of the body moves toward and beyond the top of the image. The background grid and near observer provide useful screen-space reference points. They do not supply camera calibration, mass or world-space acceleration.

Do not label this a physically validated fall. The sequence combines visible rotation, translation and stylized effect emphasis. A reconstruction must decide whether its own actor is recoiling, being launched, recovering with a vault, or falling under gravity. Those are different actions. Merely copying the screen path and adding gravity afterward is likely to produce a contradictory movement.

## Applying all twelve principles to a rigid R6 exercise

| Principle | Concrete action and acceptance question |
|---|---|
| Squash and stretch | Compress and expand the silhouette through torso lean, root height and limb arrangement. Keep body-part dimensions fixed; no invented elbow or knee bends. Does the change read as loading and release? |
| Anticipation | Establish the impending force or the defender's awareness before the large rotation. Can the viewer name the cause before the body is airborne? |
| Staging | Separate head, torso, striking region and observer. Does a low-resolution silhouette still explain the event? |
| Straight ahead and pose to pose | Block support, force, inverted peak and recovery poses first; refine transitional offsets afterward. Are all major actions present before polish? |
| Follow through and overlapping action | Offset head orientation and rigid limbs after torso initiation. Does the offset follow the action instead of producing independent jitter? |
| Slow in and slow out | Choose spacing according to force and support. Avoid applying the same soft ease to launch, collision and free motion. |
| Arcs | Track the head, root and prop separately. Are the curves intentional, continuous and compatible with the chosen action? |
| Secondary action | Let the observer's head turn support the main event. Does it remain subordinate while the launched body crosses the image? |
| Timing | Declare the working frame rate, force event and readable recovery duration. Do not copy elapsed seconds from a sampled sheet as if it were a complete timing chart. |
| Exaggeration | Increase preparation-to-peak contrast and the clarity of the launch direction. Keep contact and support coherent as the pose grows stronger. |
| Solid drawing | In three dimensions, check volume, silhouette, overlap and perspective from another angle. Does the action still make spatial sense outside the hero camera? |
| Appeal | Give the body a clear attitude and purposeful asymmetry. Does the pose express the character rather than looking like six independently rotated blocks? |

## Build the motion in separable layers

First make a body-only rehearsal with a static camera. Use a visible floor grid and a declared support foot. Mark the last supported frame and the first airborne frame. For an actual ballistic phase, choose a coordinate convention and use a consistent acceleration model, such as y(t)=y0+v0*t−0.5*g*t² with upward-positive y. A cinematic suspended beat is an artistic timing choice and must be labeled; it is not evidence of realistic gravity. Keep that choice out of authoritative gameplay physics unless an implementation request explicitly requires it.

Next solve orientation. Rotation around a chosen body center must not make the floor-contact point jump before release. If a prop follows the hand, inspect its local transform through the whole rotation; it should not suddenly switch pivots or reverse direction. Add limb lag only after root and torso are understandable. Then bring back the intended camera and compare the projected motion with the static-camera version.

Finally add the cyan-style accent as an original nonmesh proposal. A short localized flash and sparse spatial streaks can emphasize force, but must not serve as the only evidence of contact. The reference's implementation is unknown. Evaluate the action with that accent disabled. If the body rotates for no visible reason, repair the cause, preparation or contact before adding more particles.

## Required checks for a future implementation

Check foot positions in world space throughout supported intervals, including cumulative drift; a small per-sample change can accumulate into a slide. Preserve the current owner's thresholds and approved locomotion. Check limb intersections, unintended body scaling, root discontinuities, prop attachment and the support-to-airborne transition. Review at intended speed, slow speed and another camera angle. These checks are specified here, not executed in this session. The frame study identifies a useful expressive relationship; it does not certify the source motion as a rigid-R6 or physics template.

## Related work

[158 ISLE Alpha One - readable geography in an ensemble fight](158%20ISLE%20Alpha%20One%20-%20readable%20geography%20in%20an%20ensemble%20fight.md) · [160 ISLE duel - assign the attack the defense and the pause](160%20ISLE%20duel%20-%20assign%20the%20attack%20the%20defense%20and%20the%20pause.md) · [161 Balloon encounter - scale changes and nonmesh effect causality](161%20Balloon%20encounter%20-%20scale%20changes%20and%20nonmesh%20effect%20causality.md) · [164 One scene four beats - a compact Claude directing assignment](164%20One%20scene%20four%20beats%20-%20a%20compact%20Claude%20directing%20assignment.md)

[Session036 register](../Reference%20review%20register%20036.md) · [Current owner preferences](../../99%20Vault%20Administration/Rules/Owner%20preferences.md).
