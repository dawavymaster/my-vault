---
title: "Reference fidelity needs independent evidence"
tags: [studio-practice, animation, blender, evaluation]
date: 2026-10-24
status: applied-research-and-bounded-tests
---

# Reference fidelity needs independent evidence

Related: [Track index](INDEX.md) · [Camera fit](../../../03%20VFX/Studio%20Practice/Art%20VFX%20and%20Audio/01%20Reference-fit%20cameras%20before%20geometry.md) · [Comparison tool](../../../../Blender/SmashProductionToolkit/scripts/reference_compare.py)

An accurate-looking image can come from an inaccurate model. A camera can hide missing depth, a crop can omit a wrong extremity, and dramatic light can erase a structural mismatch. The purpose of the reference packet is to stop those confounds from being silently traded against each other. This note is original production guidance supported by the local comparison experiment, not an automatic judge of style.

## The measured experiment

The isolated Blender fixture contains a simple upright prop and crossbar. The reference and two candidates share front, side and three-quarter cameras. The deliberately wrong candidate widens the stem and thickens the crossbar. Its silhouette intersection-over-union was about 0.646 in front, 0.941 from the side and 0.716 in three-quarter view. Restoring the known fixture dimensions produced 1.0 in all three views. This controlled case demonstrates why one favorable view is insufficient: the side score barely exposes the wider stem.

These numbers are not acceptance thresholds for SMASH art. A 0.94 score could describe a severe identity error in a small but important region, while a much lower score could arise from occluded reference pixels that should never have been included. The fixture has known geometry and a known camera. Real references need an artist to identify what is actually comparable. A mask generated from the wrong object, or a landmark placed on a shadow rather than an edge, measures the wrong question precisely.

## Decide what must match

For a Wolverine claw assembly, first distinguish the selected character version and the requested stylization. Decide which landmarks carry identity: count and spacing of blades, curvature, projection from the hand, guard relationship and silhouette at gameplay distance. Do not assume that brighter metal or more scratches compensate for wrong spacing. For an architectural reference, compare mass hierarchy, openings and street proportions before adding litter or emissive signs. For a character head, preserve silhouette and major facial masses before subdividing tiny surface features.

Record uncertainty beside each feature. Hidden backs, foreshortened lengths and deliberately exaggerated drawings cannot be recovered uniquely. Choose a plausible construction and label it as such. If a second reference contradicts the first, determine whether they are different versions, different projection or inconsistent art. Averaging all of them can remove the intended identity.

## Keep comparisons honest

The toolkit's renderer requires named existing cameras and records their transform, lens/projection, sensor, shift, clip range, resolution and pixel aspect. Each output is hashed. The comparison tool can verify that its masks are those recorded images and that the camera contracts agree. A changed lens or unrelated image cannot reuse the same receipt to claim a fair improvement. For manual photographic masks without a renderer receipt, the tool explicitly leaves camera verification unresolved.

No automatic alignment or resizing is applied. This is deliberate: a tool that quietly rescales every candidate could hide a wrong overall size. If a crop or camera revision is necessary, make it explicit and regenerate the comparison. Then inspect the overlay: white is agreement, red is missing candidate coverage and cyan is excess candidate coverage. The diagnostic colors are not a new texture or finished artwork.

## Claude review exercise

Give Claude two reference views and a flawed blockout. Ask it to name the three highest-impact mismatches, one alternative explanation for each and the evidence that distinguishes geometry from projection. Require one revision at a time. Review the first view, the independent view and a gameplay-distance view after each change. Refuse a verdict based only on an aggregate score. A successful handoff explains which identity features improved, which uncertainty remains and which surface/export checks have not yet occurred.

The aim is a causal editing loop: observation, hypothesis, bounded change, comparable evidence, decision. That loop is more useful than repeatedly appending adjectives such as accurate, detailed or AAA to a prompt.
