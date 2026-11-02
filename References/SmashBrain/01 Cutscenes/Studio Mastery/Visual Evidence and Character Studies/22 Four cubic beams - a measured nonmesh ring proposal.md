---
title: Four cubic beams - a measured nonmesh ring proposal
date: 2026-10-25
tags: [nonmesh, beams, geometry, original-experiment, vfx]
evidence: primary-api-and-executed-original-mathematics
runtime_tested: false
---
# Four cubic beams - a measured nonmesh ring proposal

## What was actually calculated

This study supplies an original geometric starting point for a circular nonmesh energy ring. The accompanying Python calculation evaluated four cubic centerlines, their joins, a wrong-axis counterexample and a simplified polyline approximation. Eight diagnostic assertions passed. No Beam was created in Studio, no Forge module ran, and no visual or performance acceptance is claimed. [Calculation receipt](Records/beam-geometry005.json) · [Reproducible calculation](Records/beam_geometry005.py).

The relevant API anchor is narrow: Roblox defines a Beam's cubic control points using the start position, the start attachment's positive X direction, the end attachment's negative X direction and the end position. This makes tangent direction part of the authoring contract. [Official Beam guide](https://create.roblox.com/docs/effects/beams).

## Derive one quadrant before duplicating it

In an XY construction plane, choose radius R and a center at the origin. The first quadrant starts at (R, 0, 0) and ends at (0, R, 0). Use a start tangent along positive Y and an end tangent along negative X. Let k = 4/3 × tan(π/8), approximately 0.55228475. The two internal control points are (R, kR, 0) and (kR, R, 0). This gives a circular approximation with matching endpoint tangents when rotated into the other three quadrants.

For an eight-unit radius, the proposed curve distances are approximately 4.418278 units. The first start attachment's positive X axis therefore points along positive Y in this construction plane. The first end attachment's positive X axis points along negative X. Keep those explicit directions in the packet; arbitrary Euler angles are easy to misinterpret after parenting or export. A different orientation convention requires a corresponding basis conversion, not a guessed rotation.

Repeat the quadrant at ninety-degree increments around the same center. The original calculation found join gaps and endpoint derivative disagreement below 1e-12 in double precision. Sampling each quadrant at 10,001 parameter values produced a maximum radial deviation of approximately 0.00218024 units, or 0.027253 percent of the chosen radius. This is a dense numerical result for that centerline, not a proof of a global analytic bound or a renderer's exact output.

The quarter midpoint lies on the ideal circle in the calculation. That does not make the entire cubic a mathematically exact circle. A report should retain the approximation error rather than rounding the claim into perfection. At a game camera distance, the visible texture and tessellation may dominate this small centerline difference, but that remains a visual question to test.

## A wrong tangent is not a detail problem

The diagnostic reversed the end control direction while leaving both endpoints unchanged. At the quarter midpoint, the resulting curve differed from the intended one by approximately 3.313708 units. This is a large shape change despite perfect endpoint positions. More texture detail, stronger bloom or more segments cannot correct the sign error. The acceptance packet must therefore include endpoint axes or control points as well as endpoint coordinates.

Rotate and translate the entire construction as one rigid system before attaching it to a hero or impact location. The calculation applied a nontrivial three-dimensional rotation and translation and verified that radial error relative to the transformed center stayed unchanged. This checks the mathematical construction's coordinate consistency. It does not test Roblox CFrame serialization, attachment parenting, Forge scaling or destination export.

## Separate curve approximation from renderer segmentation

The lab also joined uniformly spaced parameter samples with straight chords. For two, four, eight and sixteen chords per quadrant, the maximum sampled radial errors were approximately 0.608964, 0.158217, 0.040338 and 0.010179 units respectively. This demonstrates why a good analytic curve can still look angular when approximated sparsely. The experiment does not establish that Roblox's Segments property uses this exact sampling or that sixteen is an appropriate production value.

Use the measurements to form a question for a later engine test: which actual segment setting preserves the silhouette at the closest approved camera while staying within the measured effect budget? Capture the low and high quality settings as well. Do not convert a geometric convergence result into a device-performance recommendation. Texture seams, changing widths and view-facing behavior require separate inspection.

## Turn the ring into a spatial effect deliberately

Four centerlines in one plane remain a planar construction. Moving them through space does not make them a solid volume. A proposed energy field may combine a principal ring with a tilted secondary ring, brief particles and a directional release, but every additional layer should explain a spatial relationship. A pile of identical concentric circles can become a flat target graphic instead of a convincing three-dimensional event.

Choose the principal ring's narrative role: charge boundary, compression plane, portal edge or release front. Then decide whether its center follows the hand, the torso or a world impact point. A release front usually needs a deliberate ownership transition; a charge indicator may remain actor-relative. The visual proposal must not change damage, collision, locomotion or stun rules merely because its shape suggests a field.

For a candidate test, place an R6 silhouette beside the ring and inspect front, side and moving-camera views. Record where the ring crosses the body and where its opening leaves the face readable. Keep its color and detail subordinate to the intended action. Ordinary energy stays nonmesh; the existing exception for Green Lantern constructs does not authorize mesh replacements for every character.

## Claude execution packet

Use the four control-point groups in the receipt as a mathematical reference. Verify axis conversion in an isolated authorized destination, then tune width, texture continuity and timing around the actual shot. Report geometry checks separately from rendered appearance and runtime cost. Preserve a failing tangent example so a future reviewer can recognize the error quickly. Deliver the authored effect only after the intended camera and an oblique witness agree on its placement and readability.

Related: [Visual index](INDEX.md), [Beam parameter trace](20%20Trace%20Forge%20beam%20parameters%20before%20correcting%20the%20preview.md), [BONES layer study](21%20BONES%20follow-up%20-%20inspect%20the%20layer%20behind%20the%20light.md), [Geometry receipt](Records/beam-geometry005.json), [Nonmesh authoring playbook](../../../13%20Tools%20and%20Plugins/Plugin%20Training/Forge%20non-mesh%20authoring%20playbook.md)
