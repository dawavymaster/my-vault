---
title: A contact fix must survive fractional frames and transfer
tags: [animation, interpolation, validation, blender, eclipse]
date: 2026-10-26
---
# A contact fix must survive fractional frames and transfer

## A useful limit in a passing experiment

The compensated pivot fixture is extremely close to its target at integer frames but has a larger, still small error at quarter-frame samples. Its root positions are authored at integer frames and interpolated between them, so exact values at those keys do not imply exact continuous preservation. The saved result separates those measurements. [Fixture record](PivotLab011/result.json).

Both versions share the same rotation schedule and declared duration. The comparison changes the root-position sampling, not the intended turn speed. The script's three assertion groups check endpoint agreement, the contrast between the two maximum errors, and compensated integer-frame accuracy. They are three diagnostic groups, not hundreds of independent gameplay tests.

## Original verification method

Separate authored-key checks from evaluated-motion checks. Authored-key checks establish what values were stored. Evaluated-motion checks establish what a chosen system produces at particular times after parenting and interpolation. A final transfer check establishes what the destination produces. Passing one layer does not automatically pass the others.

For a contact-sensitive interval, choose times that can reveal an interior failure. Include the beginning, end, expected maximum rotation, changes in support and some times between authored keys. State the sampling schedule and tolerance before interpreting the result. A dense schedule can reduce the chance of missing a defect, but a finite sample set does not prove all continuous times.

Use units that match the measurement. The current fixture reports arbitrary Blender study units; those values are not Roblox studs or screen pixels. A production tolerance should be motivated by the actual rig scale, contact type and presentation. Reusing the fixture's 0.0001 threshold as a universal animation quality standard would be unsupported.

## Transfer can change the result

The existing Eclipse companion studies already separate scalar curve metadata, sampled transforms and destination behavior. Apply that distinction to contact: the destination may interpret time, axes, parent relationships or interpolation differently from the source. A source-only contact pass cannot certify a destination take.

Compare the final world-space marker in both systems at matched times. If there is a difference, isolate the boundary responsible. First verify units and frame mapping, then parent transforms, then the curve representation. Do not compensate for a transfer error by distorting the rigid body or adding a hidden joint. That can make one view look better while concealing the underlying mismatch.

## More keys are a choice with costs

The compensated fixture deliberately uses more keys to expose a mathematical relationship. It is not a recommendation to replace authored spacing with indiscriminate dense baking. A constrained authoring rig, a suitable curve representation or a different pose design may be a better production solution. The chosen method must preserve intent and survive the actual destination.

Dense keys also deserve review for unwanted noise, editability and data cost. A clean contact trace can coexist with stiff acting, awkward timing or an unnatural free leg. Keep those artistic reviews separate from the numerical contact result. The fixture was not graded for appeal and was not watched continuously.

## Handoff requirement

Store the declared contact state, marker definition, source and destination timing, actual evaluated samples and known limitations beside the take. Include a failing example so a future checker can demonstrate that it detects drift rather than merely returning success. This turns a vague instruction to make animation smooth into a reproducible diagnostic task, while leaving artistic judgment and runtime validation visible as remaining work.

Related: [Pivot counterexample](42%20Matching%20endpoints%20can%20hide%20a%20sliding%20pivot.md), [Scalar transfer witness](../../../10%20Optimization%20and%20QA/Studio%20Mastery/Engineering%20and%20Performance/EP41%20Scalar%20curve%20handles%20need%20their%20own%20transfer%20witness.md), [Eclipse reference mapping](46%20Eclipse%20reference%20playback%20is%20evidence%20rather%20than%20motion%20capture.md).
