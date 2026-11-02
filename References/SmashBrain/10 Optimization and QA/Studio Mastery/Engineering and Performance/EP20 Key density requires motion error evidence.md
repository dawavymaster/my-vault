---
title: "Key density requires motion error evidence"
date: 2026-10-25
tags: [smashbrain, engineering, eclipse, animation, sampling, performance]
review_state: pinned-source-reading-and-original-synthesis
runtime_tested: false
---

# Key density requires motion error evidence

## Evidence and question

A community report describes slowdown and crashes while adding Eclipse animation keys. The campaign frontier treats that as an unverified experience, with no inspected attached footage or reproduced key limit. Primary source gives a narrower useful fact: the inspected Eclipse companion has sampling and split decisions that consider transforms and camera FOV, and its receiver converts time using source/destination frame-rate information. Sources: [interpolation.py](https://github.com/riftkuro/eclipse-blender/blob/7a55be9f5cd29d6279c1fd65e05ae5777ee18c41/interpolation.py), [receiver.py](https://github.com/riftkuro/eclipse-blender/blob/7a55be9f5cd29d6279c1fd65e05ae5777ee18c41/receiver.py), reviewed at a pinned commit on 2026-10-25. This is not an installed performance benchmark.

## Original optimization question

The useful target is preserved motion at lower measured authoring or playback cost. Fewer keys is not the quality criterion, and more keys is not proof of fidelity. Establish which work is slow: selecting keys, scrubbing, evaluating constraints, transferring samples, loading a timeline or playing the destination. Those stages can have different bottlenecks and require different remedies.

Record the exact scene and versions before a future benchmark. Include animated object count, track count, authored keys, sampled keys, active effects, constraints, scene size and output duration. Change one variable at a time. A larger file might be slower because it contains more objects or effects, even if key count also increased. Do not infer a universal ceiling from one crash or from an unrelated machine.

## Motion preservation needs interior samples

Endpoint agreement is especially weak for spins, impacts and brief contact holds. A full turn can begin and end at the same orientation; retaining only those endpoints can erase the entire turn. A foot can match at the beginning and end of a support interval while sliding in the middle. A sharp camera-FOV pulse can vanish if only shot boundaries are compared. Choose samples around the actual failure-sensitive intervals, not merely evenly spaced thumbnails.

The original offline negative control goes further: two full turns agree with a stationary identity rotation at the beginning, midpoint and end, yet differ by a half-turn at the quarter points. Thus adding one midpoint is not a universal guarantee. Preserve intended winding and inspect interior motion. This counterexample does not demonstrate a defect in Eclipse's actual sampler, whose broader sample selection was not executed here.

Use a preservation ledger for root travel, support contact, silhouette, prop contact, camera framing and event timing. Define appropriate error measures for each. A small numerical joint error may be visibly large at a long prop tip, while a small root translation can break a planted foot. Event markers need timing preservation even if the interpolated pose remains close.

The offline camera witness verifies frame-rate conversion with fractional rate bases and exposes a camera that matches initially but diverges under parent motion. These are isolated mathematical cases. They do not execute Eclipse interpolation or establish a safe key-reduction threshold. A later implementation should compare the actual source curves and exported destination behavior, preserving discontinuities and intentionally sharp timing.

## Controlled candidate exercise

Choose one short action containing a held support foot, a fast strike, a rotation and recovery. Save the accepted source. Create a candidate that changes only the relevant sampling or key representation. Measure the same editing operation and export stage under comparable conditions. Then inspect source and candidate continuously at normal speed, followed by targeted frame review near contact and transitions.

If performance improves but the full spin disappears, the candidate fails. If a dense bake faithfully preserves motion but makes editing painful, retain an editable source and a separately generated delivery artifact rather than making the baked copy the only master. That workflow must remain compatible with Eclipse as primary and the actual bridge contract; it is not a reason to multiply masters without ownership.

## Failure signatures and acceptance

Look for a motion that passes endpoints but misses its interior action, a frame-rate conversion that changes duration, a support foot sliding after reduction, and camera pulses becoming broad ramps. Acceptance requires measured improvement in the identified stage plus preserved motion and event behavior at the destination. Report crashes with the exact reproduction and source artifacts; do not label them a confirmed plugin defect without isolation.

No key-density benchmark, plugin crash reproduction or motion viewing occurred in this session. The completed work is a testable research design and focused source interpretation. Its value is preventing an assistant from trading the owner's animation quality for an arbitrary reduction percentage.

## Claude task prompt

“Identify the slow operation and control scene, object, effect and key counts. Preserve a master, then test one sampling change. Compare interior spin, support, contact, camera-FOV and event intervals in continuous source/destination playback. Reject endpoint-only equivalence and report performance evidence separately from motion quality.”

Related: [R6 writer diagnosis](EP03%20R6%20twitch%20from%20competing%20pose%20writers.md), [Camera parent motion](EP18%20Camera%20world%20transforms%20and%20parent%20motion.md), [Frame pacing](EP06%20Frame%20pacing%20across%20hitstop%20and%20effects.md), [Index](INDEX.md)
