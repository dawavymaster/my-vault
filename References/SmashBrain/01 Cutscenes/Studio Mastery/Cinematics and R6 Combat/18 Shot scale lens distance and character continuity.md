---
title: "Shot scale lens distance and character continuity"
date: 2026-10-25
type: production-study
tags:
  - smash-universe
  - cinematics
  - r6-animation
  - studio-mastery
  - session002
---

# Shot scale lens distance and character continuity

## A cut can change character even when the pose matches

A close view made by moving the camera toward an R6 head can make the near arm and face dominate. A close view made by narrowing field of view from farther away can keep the same head size while changing the background relationship. Matching a face's height in pixels therefore does not prove the two shots have matching perspective. This distinction matters when a hero suddenly appears toy-like, oversized, or disconnected from a partner after a cut.

Source anchor: in the ASC Onward interview, Adam Habib describes deliberately different lens character for ordinary life and adventure, with separate distortion choices for different focal lengths. That is a production decision, not a prescription to simulate those exact lenses in Roblox. The camera exercise below uses supported framing controls; it does not claim Roblox reproduces a physical anamorphic lens.

## Make the lens decision explicit

The vault already contains a narrower [measured bridge report](../../../02%20R6%20Animation/Directed%20Production/Eclipse%20and%20Animation/03%20Measured%20Blender%20bridge%20checks%20and%20limits.md). It records isolated Blender 4.4.3 source-function and synthetic action-writing checks, including FOV endpoint failures and animated-camera-parent drift. Those results were read here, not rerun. This study adds a perceptual matched-size comparison; it does not replace the technical calibration witness or turn it into proof of an installed-plugin round trip.

For each shot record its purpose, subject size in frame, camera position relative to the subject, viewing angle, field of view, and major background landmarks. If using a Blender camera, also record the sensor-fit and focal-length setup needed to interpret its field of view. A bare millimeter value is insufficient for matching an unfamiliar setup. When transferring through Eclipse, verify the rendered result and the actual available camera properties; do not assume export metadata guarantees identical framing.

Choose a small family of framing behaviors for a scene. A confrontational approach may permit stronger perspective expansion. A quiet reaction may need a less intrusive camera. A deliberate change should coincide with a story change. Random field-of-view pulses on every emphasis can make the viewer feel a discontinuity even if the animation keys are clean.

## Controlled matched-size exercise

Place a rigid R6 subject, a partner two steps behind, and three simple set landmarks at different depths. Make camera A a closer, wider view and camera B a farther, narrower view. Adjust until the subject's head occupies approximately the same vertical frame fraction. Keep the character pose and lighting unchanged. Compare near-hand size, distance between subject and partner on screen, visibility of the far cheek, and the apparent spacing between background landmarks.

This is a proposed experiment, not a measured result. Save both framing settings and label them by camera distance and field of view rather than “cinematic” versus “bad.” Neither arrangement is inherently correct. The useful question is which spatial impression serves this moment and whether it conflicts with the surrounding coverage.

Now cut from a two-person medium shot to the chosen close view and back. Watch whether the subject seems to jump toward the partner or rotate around them. If the impression changes unintentionally, first compare camera position and axis. Do not compensate immediately by changing the character's model scale or translating the partner. Those fixes can create a worse mismatch in later angles and alter contact distances.

## Authoring constraints and repair order

For SMASH, maintain the approved blocky R6 proportions and catalog hair. Camera polish cannot become an excuse for stretching heads, remodeling hair, or changing the female rig. Keep gameplay locomotion unchanged; cinematic staging should use an explicit isolated take and a documented return state. A large physical prop may require a wider shot, but that does not authorize changing an ability's actual reach.

When a cut feels wrong, compare pose timing first, then camera side, height, distance, field of view, and finally focus or effects. This order separates performance mismatch from projection mismatch. An expanding energy flash can obscure a faulty cut during work but should not be the only reason the two shots connect.

Acceptance requires the viewer to identify the same actor relationship before and after the cut, with any change in power or intimacy intentionally specified. Review the actual crop at normal speed and with effects disabled. Record whether the close view changes perceived scale by design. No exact focal length, universal “AAA lens,” or automatic FOV conversion is asserted here.

## Sources

- [Jay Holben interviewing Sharon Calahan and Adam Habib — Onward: Quest for Magic](https://theasc.com/article/onward-quest-for-magic/) — primary cinematographer interview read; two article stills downloaded and visually inspected.

Related:

- [Existing camera calibration and shot continuity guidance](../../../02%20R6%20Animation/Directed%20Production/Eclipse%20and%20Animation/08%20Camera%20calibration%20and%20shot-to-shot%20continuity.md)
- [Cinematics and R6 Combat index](INDEX.md)
- [03 Camera coverage that proves height and direction](03%20Camera%20coverage%20that%20proves%20height%20and%20direction.md)
- [12 Cutscene and trailer delivery review by actual export](12%20Cutscene%20and%20trailer%20delivery%20review%20by%20actual%20export.md)
- [16 Spatial continuity across cuts and changing combat axes](16%20Spatial%20continuity%20across%20cuts%20and%20changing%20combat%20axes.md)
- [22 Foreground occlusion and the finaling pass](22%20Foreground%20occlusion%20and%20the%20finaling%20pass.md)
- [Session 002 source and visual evidence limits](Session%20002%20evidence.md)
