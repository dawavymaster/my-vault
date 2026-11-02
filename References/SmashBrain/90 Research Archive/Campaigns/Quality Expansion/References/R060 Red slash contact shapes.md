---
title: "R060 — Red slash contact shapes"
tags: [research, visual-reference, vfx, modeling, quality-expansion]
date: 2026-10-14
---

# R060 — Red slash contact shapes

Related: [Reference index](../Reference%20index.md)

[Original creator source](https://www.youtube.com/watch?v=tfc93R2sGgw) · [Saved video](../../../../03%20VFX/References/vfx-reference-hunt-20261014/videos/tfc93R2sGgw.mp4) · [Reviewed samples](../../../../03%20VFX/References/vfx-reference-hunt-20261014/studies/tfc93R2sGgw_contact_sheet.jpg)

## Evidence and review limits

Creator: DanutJMK. Saved source-frame resolution: 720 × 405 pixels. Inspected samples at 0.73s, 2.19s, 3.66s, 5.12s, 6.58s, 8.05s, 9.51s, 10.97s, 12.44s, 13.90s, 15.36s, 16.83s, 18.29s, 19.75s, 21.22s, 22.68s. Sampled visual review only; no claim of continuous playback, complete tutorial review, audio analysis, or gameplay/performance testing. Technical implementation is unverified unless explicitly attributed to a creator explanation.

## Original visual analysis and application

The red-slash samples are particularly useful because the same general effect is shown from different orientations. Some frames present a curling crescent around a sphere; others compress the form into a narrow bright vertical or diagonal shape. The enlarged side-oriented sample shows a broad curved wake beside a concentrated bright edge. This demonstrates a central problem in effect design: a three-dimensional arrangement can project into very different two-dimensional silhouettes. A good slash must be designed for the camera angles the game will actually use, not only for its most flattering view.

Begin an original study by separating the action plane from the camera plane. The action plane describes the sweep of the weapon or limb. The camera plane describes what the viewer sees. When those planes nearly align edge-on, a wide slash can become a thin line. That may be exciting if the line acts as a sharp accent, but it can become confusing if the attack's reach disappears. Draw both planes in a simple blocking scene. Use a neutral arc first, then examine how its projected width changes as the camera moves around the actor.

The reference's concentrated bright edge and broader curling region suggest two different visual roles. The edge can identify the decisive action, while the curl can communicate the path that led into or away from it. In an adaptation, avoid making both equally bright and equally detailed. A readable leading edge should remain dominant, with the wake acting as supporting information. If the wake becomes a thick luminous ring, the effect may begin to read as a spinning shield or area attack. Shape hierarchy should preserve the intended action even when the camera compresses depth.

The sphere in the demonstration provides a stable spatial reference. It helps reveal whether the arc passes in front of, around, or behind a central object. A practical study should use a similarly simple target before moving to a complex character. The target makes depth-order errors obvious. If a supposedly rearward part of the slash draws over the target, the illusion breaks. Once the simple case works, test with an animated body, accessories, and a weapon. More detailed geometry can create overlaps that were absent from the neutral study, especially near hands and shoulders.

Dark trailing forms can increase the apparent depth of a bright red slash. They provide a body against which the luminous edge can stand out. However, dark forms are not automatically visible on every map. In a night scene they may disappear, leaving only a thin red line; in daylight they may become heavy opaque shapes that distract from the actor. Compare both contexts. A subtle edge treatment or restrained internal variation may be more useful than increasing the whole trail's opacity. The correct balance depends on whether the effect represents energy, smoke, or a physical construct.

The contact point should not be inferred solely from where the slash is brightest. A weapon swing can have a bright leading edge without hitting anything. For gameplay clarity, a separate contact accent should be tied to the actual confirmed impact. A future authorized prototype should compare the attack with no target, a missed target, and a successful hit. The slash path may remain similar, while the compact contact event appears only when appropriate. This distinction helps prevent decorative effects from misleading players about whether damage occurred. It also keeps the animation and combat logic conceptually separate.

For geometry, test the arc's thickness and visible sides before adding surface complexity. A very thin sheet may look convincing from one angle and disappear from another. A small amount of modeled depth can help, but excessive thickness can make the slash resemble a solid blade-shaped object. A hybrid may preserve a subtle central surface while using image-based edges for softness. The source's construction remains unverified from samples, so this is an original comparison proposal. The choice should follow the required viewing range rather than a blanket preference for meshes or particles.

UV and pivot decisions influence the effect's apparent path. A pivot placed at the wrong center can make a slash sweep too widely or drift away from the hand. A texture mapped inconsistently can make the bright edge appear to crawl against the intended motion. Use temporary diagnostic colors to identify the beginning, middle, and end of the arc. Keep these diagnostics out of the final imported art. For an animation-driven effect, evaluate the attachment relationship at the key contact pose and at the fastest part of the swing, where small offsets become more noticeable.

An original camera exercise should capture the same short action from front, side, high three-quarter, and near-axis views. Use the same timing and effect parameters in every view. Identify which view loses the action's meaning and why. The answer might be insufficient thickness, excessive occlusion, or a wake that overwhelms the leading edge. Fix the underlying relationship before adding camera movement. A moving camera can hide weaknesses temporarily, but it can also expose them unexpectedly during gameplay. The desired result is a slash with a stable identity across the views that matter.

The final design should also have a deliberate ending. A slash that remains suspended after the attack can feel like an unrelated decoration, while an abrupt disappearance can look unfinished. Choose a short residual shape that carries the direction forward without extending the perceived active attack indefinitely. Review the effect with the animation slowed for diagnosis and then at normal speed for judgment. The sampled showcase supports careful silhouette and projection analysis, but not exact timing claims or implementation guarantees. For this project, it is a reference for future authorized work, preserving existing approved combat behavior until a specific change is requested.

<!-- knowledge:topics -->
## Knowledge connections

Specific production questions related to this study:

- [Weapon arcs and motion spacing](../../../../14%20Studio%20Production/Knowledge/Concepts/Weapon%20arcs%20and%20motion%20spacing.md)
- [Confirmed outcomes and visual feedback](../../../../14%20Studio%20Production/Knowledge/Concepts/Confirmed%20outcomes%20and%20visual%20feedback.md)

Compare the evidence with:

- [Slash silhouette versus confirmed impact](../../../../14%20Studio%20Production/Knowledge/Comparisons/Slash%20silhouette%20versus%20confirmed%20impact.md) — Compare a readable swing silhouette with camera projection and confirmed hit feedback.
- [R053 Red slash hierarchy](R053%20Red%20slash%20hierarchy.md) — Compare a readable swing silhouette with camera projection and confirmed hit feedback.

These are connections between subjects and written studies. The original viewing and implementation status above remains unchanged.
<!-- /knowledge:topics -->
