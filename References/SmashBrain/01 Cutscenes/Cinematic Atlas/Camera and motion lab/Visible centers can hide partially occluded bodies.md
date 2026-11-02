---
title: "Visible centers can hide partially occluded bodies"
tags: [research, cinematography, animation, ai, evidence]
date: 2026-10-16
implementation_tested: false
offline_experiment: true
---

# Visible centers can hide partially occluded bodies

The opposite-side camera keeps the cyan actor's torso center visible, yet a pillar covers part of the body. Four of eight torso-corner rays hit the landmark while the center ray reaches the actor. This is the central finding of the visibility probe: a single successful center ray is weak evidence for a readable silhouette. It can pass precisely when the parts that communicate an action are obscured.

The study also rejected two tempting conclusions. The center was not blocked at the measured contact frame. The projected body bounds were not outside the image at the five probed frames. In the safe contact view, the lower projected boundary is approximately 0.000547 in normalized image height, which is only about 0.20 pixel above the bottom at a 360-pixel render. That is a very tight margin, but it is still inside. Calling it clipping would overstate what the numbers show.

The probes sampled two actors, three cameras and five timeline positions, producing 30 actor-camera-frame records. Each record contains a center ray, eight torso-corner first hits and projected object bounds. Some corner rays return no hit, which can occur at edges and is not a clean certificate of empty space around every body part. These discrete probes do not measure a complete visible-area percentage. They also do not test every frame, every aspect ratio or every possible gameplay camera.

A robust review should combine three kinds of evidence. Bounds reveal whether the tested geometry fits in the image. Rays reveal whether selected points have intervening geometry. The actual render reveals shape, contrast and which body parts matter to the action. None subsumes the others. A figure can fit entirely within the frame and still be hidden by a foreground object. It can be geometrically unobstructed and still disappear against a similar-value background.

For a future rigged shot, choose landmarks by intent: the attacking hand, target surface, both faces if acting matters, support foot if weight matters, and the silhouette extremities that define the pose. Save the selected landmark names rather than assuming all torso corners are equally important. When an effect is added, review both geometry-only and effect-composited images. A transparent flash can obscure the hand even when a geometric ray reaches it; this lab did not model that additional case.

Margin requirements should be chosen for the intended output. This experiment's near-zero lower margin is a useful warning for cropping, small viewport changes and later pose revisions. It is not a measured failure on all devices. The next test should render the same critical poses at the actual supported aspect ratios, including any interface-safe region, then inspect whether the essential action remains readable. That test remains proposed; no Roblox device viewport was exercised here.

An AI reviewer should state the failed hypothesis as clearly as the successful observation: 'The center remains visible; partial obstruction exists at four probed torso corners; all measured bounds remain inside.' This wording prevents a future repair from solving the wrong problem. Moving the camera upward to fix nonexistent clipping could create a new contact-angle problem, while the actual pillar overlap remains.

## Evidence and related work

- [Current experiment package](Artifacts/package.json) · [saved scene](Artifacts/contact_camera_blocking.blend) · [three-second original preview](Artifacts/blocking-preview.mp4) · [independent review](Artifacts/session04-camera-review.json)
- [Historical official projection API reference](https://docs.blender.org/api/blender_python_api_2_72_0/bpy_extras.object_utils.html) — Indexed official reference describes normalized camera coordinates. The current experiment executed projection and ray queries in Blender 4.4.3; historical documentation alone is not treated as proof of current behavior.
- [Camera clearance as a swept volume problem](../../Development%20Studies/Cinematography/Camera%20clearance%20as%20a%20swept%20volume%20problem.md)
- [Action-safe framing across viewport shapes](../../Development%20Studies/Cinematography/Action-safe%20framing%20across%20viewport%20shapes.md)
- [Three shots need a usable ending](Three%20shots%20need%20a%20usable%20ending.md)
- [Camera and motion lab index](INDEX.md)
