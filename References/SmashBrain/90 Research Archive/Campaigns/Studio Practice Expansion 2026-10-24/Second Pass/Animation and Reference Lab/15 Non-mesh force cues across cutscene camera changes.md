---
title: "15 Non-mesh force cues across cutscene camera changes"
tags: [smash-universe, research, animation, studio-practice, second-pass]
date: 2026-10-24
---

# 15 Non-mesh force cues across cutscene camera changes

Related: [Lab index](INDEX.md) | [04 Frame origins and motion sampling across tools](04%20Frame%20origins%20and%20motion%20sampling%20across%20tools.md) | [12 Optimization study through visible quality tiers](12%20Optimization%20study%20through%20visible%20quality%20tiers.md) | [14 Comic adaptation study for a cinematic effects plan](14%20Comic%20adaptation%20study%20for%20a%20cinematic%20effects%20plan.md)

## Verified engine distinctions

Roblox documents a Beam as a textured surface between attachments, with curvature and endpoint widths; its orientation and camera-facing option affect visibility. Trails record the movement behind their attachment pair, while particle emitters place textured particles into the world. The documentation also warns that transparent screen coverage and overlapping particles affect cost. These are spatial effects, but the individual rendered surfaces are not volumetric solids. Sources: [Beams](https://create.roblox.com/docs/effects/beams), [Trails](https://create.roblox.com/docs/effects/trails), and [Particle emitters](https://create.roblox.com/docs/effects/particle-emitters).

## Original camera-cut experiment

Author a single force cue in a disposable scene and inspect it from the attacker's view, target's side, and a wider audience view. Keep its world path fixed. The question is whether each camera conveys the same direction and contact location. A ribbon that becomes invisible edge-on may need a different orientation strategy; a camera-facing ribbon may remain visible but appear to rotate in an unwanted way at the cut.

Do not solve every angle by adding more layers. First establish the cue's job. A beam can describe a connection or controlled arc. A trail can describe the actual history of a moving attachment. A particle burst can describe a contact or dispersal. Choosing the wrong representation creates compensating complexity, such as forcing a beam to imitate an entire history of motion.

## Ownership and timing

Attach an effect to the entity that actually owns its motion. For a hand charge, that may be the hand attachment. For a world-space impact, it may be a temporary anchor at the confirmed contact location. A hit effect parented to the attacker can slide away from the struck surface during recovery. A persistent trail can also bridge an unintended teleport or reset unless its lifecycle is handled deliberately.

Make a timing sheet that distinguishes anticipation, committed travel, contact, follow-through, and dissipation. Turn on the minimum useful layer at each phase. The sheet should use the same time mapping as the animation handoff. Do not compensate for an imported one-frame error by shifting every unrelated effect.

## Low-quality and small-screen checks

Review the force cue against both a dark and a bright background, with a moving opponent nearby. Test low and high graphics settings in the actual engine. Make sure that reducing decorative layers preserves the cue's meaning. A dense flash that looks impressive at full resolution can erase the target on a phone.

For SMASH, preserve the current non-mesh preference and explicit character exceptions. This research does not enable new Flash afterimages or change live combat behavior. VFX Forge is the preferred authoring tool where applicable, but its exact installed workflow must be verified rather than invented from engine documentation.

## Delivery

Provide the three-camera comparison, the attachment ownership diagram, the phase sheet, and a short list of visual failures. Mark the implementation as proposed until the disposable effect test has actually run. The sources establish engine capabilities; they do not validate the quality or performance of a new effect merely because it uses those classes.


<!-- studio-second-pass-20261024-peer -->
Applied connection: [View-dependent effect treatment](../Art%20and%20World%20Production/14%20Perspective-specific%20VFX%20dialects.md).
<!-- /studio-second-pass-20261024-peer -->
