---
title: "EP31 Integer frame agreement misses subframe accents"
date: 2026-10-25
tags: [smashbrain, engineering, blender, animation, evidence]
review_state: original-study-with-isolated-blender-execution
---

# EP31 Integer frame agreement misses subframe accents

## The executed negative control

The source fixture includes a magenta block whose local position returns to the same value at frames 24 and 25 but moves one unit at frame 24.5. Export sampling was explicitly one frame. All tested integer-frame geometry agreed after roundtrip to approximately 0.000001019 scene units. At the half-frame sample, the maximum discrepancy was 1.0000006264562602 units. The short excursion was absent from the delivery representation even though ordinary integer-frame tests passed.

This is direct source/destination evidence, not a claim that a production animator should create half-frame pulses. The deliberately constructed event is a negative control: it tests whether the validation method can notice motion that falls between its usual samples. The installed exporter exposes an integer sampling step, while the [glTF sampler specification](https://github.com/KhronosGroup/glTF/blob/main/specification/2.0/Specification.adoc) describes time samples and interpolation. The missing excursion was measured from the produced file, not inferred solely from an option label.

A second case multiplied the source timeline and frame rate by four. The intended two-second duration stayed unchanged, but original quarter-frame moments became integer samples in the 120-rate source. All declared quarter samples then matched within approximately 0.000001019 units. This is a bounded control showing that denser sampling preserved these particular witnesses. It is not a recommendation to export every animation at 120 FPS.

## An additional failed assumption retained

The first completed diagnostic run expected all nonpulse geometry to remain within 0.0001 units even between integer samples. That expectation failed: the largest nonpulse discrepancy was approximately 0.0182316 units. The failed result and script are retained in the v2 folder. The revised v3 assertion reports that the dense control substantially reduces this observed discrepancy; it does not pretend that the original route preserved every subframe.

Installed importer code creates component curves and maps LINEAR input to Blender’s LINEAR interpolation. The initial fixture did not isolate every interpolation operation sufficiently to assign exclusive causality. A subsequent [read-only rotation probe](EP34%20Quaternion%20midpoints%20can%20hide%20destination%20spacing%20changes.md) narrowed the local single-axis discrepancy: source samples match the spherical control and destination samples match normalized component interpolation. This bounded result is stronger than a guess, but is not a universal explanation for arbitrary multi-axis animation.

## Original production reasoning

Strong anime-style action contains brief changes in direction, pose emphasis and spacing. A fast accent can be intentional. Automatically smoothing every discontinuity can destroy that intent; validating only large key poses can miss transfer damage. The solution is to define which motion features must survive and sample around them, rather than choosing a universal key density.

For an R6 punch, nominate anticipation exit, contact approach, contact, recoil and support transitions. Include a few interior samples in rapid intervals and examine a continuous preview at intended speed. For a camera, nominate overshoot, settle, a deliberate whip and the final hold. A torso that passes endpoint checks can still take a different path between them. A camera can arrive at the correct framing after revealing an unintended region during the transition.

Keep the source performance unchanged while testing export changes. If a denser bake fixes transfer, compare its size, editability and destination behavior before adopting it. An enormous bake can burden later editing without improving visible quality. Conversely, a smaller file is not a quality win when it loses the only readable contact accent. The relevant decision is a tradeoff measured against the authored motion contract.

## Acceptance and review limits

Acceptance should include both expected passes and expected failures. The integer-only check is intentionally insufficient here; the subframe pulse must fail the baseline transfer comparison. The dense control must preserve the declared samples and intended duration. No check claims that unsampled times are correct. The evidence consists of ten declared sample times per case, not every possible instant.

Three actual stills were visually inspected: baseline source half-frame, baseline destination half-frame and dense destination half-frame. The magenta block changes screen position in the baseline destination and returns to its source position in the dense control. These are diagnostic previews, not cinematic art approval. No continuous video, sound, Eclipse playback or Roblox runtime was reviewed.

## Claude task prompt

Choose motion witnesses from the animation’s intended accents before optimizing keys or exporting. Include an interior-motion negative control that endpoint checks would miss. Preserve the source, measure the destination at declared times, and inspect a continuous preview when available. If denser sampling helps, report exactly which errors it reduced and which times remain untested. Never replace evidence of timing fidelity with a claim that more keys automatically mean better animation.

Evidence: [Fixture guide](Tools/Blender%20interchange%20guide.md), [v3 results](Tools/BlenderEvidence/session004-v3/results.json), [source review receipt](Records/session004-sources.json).

Related: [EP20 Key density requires motion error evidence](EP20%20Key%20density%20requires%20motion%20error%20evidence.md), [EP26 R6 support contact in the moving surface frame](EP26%20R6%20support%20contact%20in%20the%20moving%20surface%20frame.md), [EP33 Evidence receipts and limits for destination animation](EP33%20Evidence%20receipts%20and%20limits%20for%20destination%20animation.md), [Batch index](INDEX.md).
