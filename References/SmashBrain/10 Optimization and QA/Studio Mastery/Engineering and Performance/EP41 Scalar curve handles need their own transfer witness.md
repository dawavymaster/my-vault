---
title: "EP41 Scalar curve handles need their own transfer witness"
date: 2026-10-25
tags: [smashbrain, engineering, eclipse, blender, interpolation]
review_state: original-study-with-isolated-curve-execution
---

# EP41 Scalar curve handles need their own transfer witness

## Executed comparison against Blender evaluation

A second disposable Blender fixture created a scalar location curve with two keys, free Bezier handles and crossing handle projections. It called the pinned companion’s segment function, then reconstructed the returned cubic curve with an independent evaluator. The evaluator did not call the companion’s split or parameter functions to calculate the destination values. This provides a useful second implementation against which to compare the serialized result.

Nine declared sample positions were checked for each of three cases: the full interval, a clipped interior interval, and the clipped interval with time multiplied by 2.5. Maximum absolute scalar error was approximately 1.9722e-6, 1.6077e-6 and 1.6077e-6 respectively. All passed the fixture’s declared 1e-4 tolerance. These are scalar values in the diagnostic curve, not degrees, studs, pixels or an artistic score.

The [interpolation source](https://github.com/riftkuro/eclipse-blender/blob/7a55be9f5cd29d6279c1fd65e05ae5777ee18c41/interpolation.py) clips Bezier segments and serializes curve metadata. The tested source was selected by AST without registering the addon. The [curve witness receipt](Records/session005-curve-witness.json) preserves actual input/output comparisons, file hashes and seven executed assertions. No Eclipse destination was operated.

## Positive evidence and its boundary

This result gives a narrower and more useful claim than saying that all curve transfer is approximate or all transfer is exact. The selected scalar handle serialization agrees closely with Blender evaluation at the declared times in these cases. The preceding sampled-motion witness can still miss a narrow feature in its transform stream. Different representations within the same take deserve different evidence.

The fixture deliberately uses handles whose time projections cross. Simplifying them merely because they look unusual could change the artist’s spacing. The successful result supports retaining the reviewed serialization behavior for this case rather than replacing it with an untested generic ease. It does not establish all handle configurations, arbitrary curve modifiers or every destination implementation.

## Original production reasoning

Animation fidelity involves more than key values. Handles determine how a value changes between keys. A source and destination can agree at contact and recovery poses while disagreeing about acceleration, overshoot or settle. For a camera or body control, that can change the perceived weight of an action even if a sparse pose checklist passes.

When preserving an authored curve, first identify the scalar property and its evaluation context. A local translation component is not automatically the final world-space trajectory. Parent motion, constraints and rotations can transform its visible consequence. This scalar witness is therefore a component test, not a full pose or contact test. Pair it with evaluated geometry or framing when the claim concerns what a player sees.

A useful transfer experiment uses a distinctive ease and an interior clip. Cutting a section from a curve should preserve its values over that interval rather than regenerate a similar-looking ease. Retiming should change the time domain while preserving the declared value correspondence. The three executed cases separate those requirements instead of combining them into one vague visual comparison.

## Cases where the richer metadata is withheld

The fixture inserted another key inside a requested interval; the segment function then returned no single-segment representation for that interval. This prevents interpreting a span across an additional authored knot as one cubic segment. The lack of a segment is a meaningful result, not an empty field to replace with invented handles.

Two further assertions exercised metadata coverage. An ordinary active action supplied evaluated values and segment records. Adding an active curve modifier omitted those fields. Moving the action into NLA retained timing metadata while omitting the same exact-segment fields. The raw records remained available, but their presence did not mean that the consumer could treat them as a fully evaluated final curve.

These distinctions matter for Claude’s handoff descriptions. State which representation is present, which context it assumes, and which fallback or destination evaluation remains unverified. Do not label every raw key list an exact bake. Conversely, do not discard rich curve data because the sampled fallback alone looks imperfect.

## Acceptance and task prompt

For curve-sensitive animation, compare an independently evaluated serialized segment with actual source evaluation at endpoints and purposeful interior positions. Include clipping, retiming and a difficult handle arrangement. Separately test conditions that should decline an exact representation, such as an additional knot or active modifier. Then verify the actual destination and visible motion before approving the production result.

Ask Claude to preserve authored intent while diagnosing each boundary: source scalar curve, evaluated object, exported representation and destination playback. Require units and coordinate labels, retain failed or unsupported cases, and avoid changing the rig or adding fake R6 joints to compensate for a curve-transfer issue. The current successful component test does not authorize any live animation change.

Related: [Sampled motion and raw curves](EP36%20Adaptive%20samples%20and%20surviving%20curve%20metadata.md), [NLA scene timing](EP38%20NLA%20time%20maps%20must%20be%20checked%20in%20scene%20time.md), [Quaternion spacing witness](EP34%20Quaternion%20midpoints%20can%20hide%20destination%20spacing%20changes.md), [Companion witness guide](Tools/Eclipse%20producer%20witness%20guide.md), [Batch index](INDEX.md).
