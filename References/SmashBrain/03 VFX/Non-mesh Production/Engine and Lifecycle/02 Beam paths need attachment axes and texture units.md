---
title: "Beam paths need attachment axes and texture units"
date: 2026-10-16
tags: [vfx, non-mesh, beams, curves, attachments, texture-flow]
status: researched-production-guidance
implementation: false
---

# Beam paths need attachment axes and texture units

## A beam has geometry even without an imported mesh

A Roblox Beam draws a textured strip between two attachments. Its cubic Bézier path uses the endpoint positions and control points displaced along the attachments' local X axes: the first offset is positive X at Attachment0, the second is negative X at Attachment1. CurveSize0 and CurveSize1 determine those offsets. The guide also explains that FaceCamera changes the strip's facing; it does not convert the effect into a solid tube. [Beam guide](https://create.roblox.com/docs/effects/beams).

These facts matter when an AI author places two endpoints correctly but receives an unexpected arc. The usual debugging target is the endpoint frame, not an arbitrary increase in curve size. Draw each attachment's X direction. A hand's visual forward direction may be a different local axis. A body turn changes those axes unless the effect intentionally maintains a world-oriented frame.

## Establish a path contract

For each beam, specify source and destination owners, endpoint coordinate frames, control-offset meaning, width profile, facing policy, texture direction, and the interval when it is visible. A proposed energy tether might connect a fixed world target to a moving hand. A sword crescent might use endpoints and tangents that evolve during the swing. These are different path problems; naming both "slash" does not determine their control frames.

Use a neutral texture and visible attachment markers to validate the path first. Animate the endpoint positions without texture scrolling. Then add the intended attachment orientation changes. Only after the centerline is correct should the flow pattern and luminous edge be tuned. This isolates a path reversal from a UV-flow reversal, which can look similar in a busy final effect.

Segment count is a sampling decision. Increase it only when the visible curve or property variation needs more resolution from the intended camera. Inspect a sharp bend with the actual width. A centerline that seems smooth while thin can reveal angular strip edges after widening. Conversely, an effect visible for a brief distant accent may not benefit from excessive segmentation. This note proposes comparison, not a universal segment budget.

## Keep texture movement in explicit units

The Beam API defines TextureSpeed in texture cycles per second, not directly in studs per second. Positive flow goes from Attachment0 toward Attachment1, and TextureMode plus TextureLength affect the spatial distance represented by a cycle. [Beam texture controls](https://create.roblox.com/docs/reference/engine/classes/Beam/Texture). Therefore, a changing beam length can alter perceived flow when the texture mapping stretches with the span.

Make a temporary texture with a clear arrow and a marked repeat boundary. Test a stationary short beam, a long beam, and a beam whose length changes. Record whether the design wants a fixed count of motifs across the span or a stable motif scale in world space. The correct mode follows that decision. If a magic stream accelerates visually when the endpoints separate, determine whether that is intentional or an artifact of the mapping.

Treat UV scrolling and movement of the whole beam as separate motion channels. A beam can move forward while its texture flows backward, producing either an attractive countercurrent or a confusing contradiction. Direct this relationship; do not assume positive TextureSpeed always equals the intended force direction after endpoint reassignment.

## Lifecycle and visual checks

When reusing a beam, restore its endpoints, widths, curve settings, facing policy, texture state, transparency, and enabled state from a known preset. A pooled beam that remembers a previous target can briefly reveal an unrelated connection. Keep it disabled while assigning the new relationship. Cancellation must stop the current effect's updates and retire its visual state without allowing a delayed callback to reconnect it.

Review from attacker, target, side, and oblique views. Look for edge-on collapse, a conspicuous camera-facing ribbon, endpoint penetration, and a bright band crossing the character's face. A second strip may improve one angle but add clutter and overdraw elsewhere. Add it only after the missing visual responsibility is identified.

Claude prompt: "Show attachment axes and the Bézier control interpretation. Verify the path before texture flow. State texture speed units and the intended behavior when the span length changes. Review reuse and cancellation, then disclose where the strip illusion fails."

No beam was constructed or profiled in this research pass. The contract supports a later authorized prototype and does not prove compatibility with any current custom VFX runtime.

Related: [Engine and lifecycle index](INDEX.md) · [Particle frames](01%20Specify%20particle%20birth%20and%20carrier%20motion%20separately.md) · [Cancellation and replay](05%20Separate%20effect%20birth%20cancellation%20and%20replay%20authority.md) · [Forge transfer contract](07%20Verify%20Forge%20editor%20runtime%20and%20export%20as%20separate%20contracts.md)

<!-- nonmesh-review-primary-source -->
For recoverable native property descriptions, also consult the [official Beam API documentation source](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/Beam.yaml). The TextureSpeed contract is UV cycles per second; this does not establish the units of a similarly named Forge curve.
<!-- /nonmesh-review-primary-source -->
