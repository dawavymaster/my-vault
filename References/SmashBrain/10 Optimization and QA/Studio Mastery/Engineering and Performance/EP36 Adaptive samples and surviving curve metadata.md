---
title: "EP36 Adaptive samples and surviving curve metadata"
date: 2026-10-25
tags: [smashbrain, engineering, eclipse, blender, optimization]
review_state: original-study-with-isolated-source-function-execution
---

# EP36 Adaptive samples and surviving curve metadata

## Two executed pulses with different outcomes

The isolated source-function witness created a camera translation pulse on real Blender FCurves. One version reaches one unit at source frame 24.125 and returns at 24.25. The producer’s sampled take reaches the full one-unit peak. A second version peaks at 24.0625 and returns at 24.125. Its sampled take has a maximum X of zero, even though the authored source contains the one-unit peak.

These are deliberately tiny diagnostic events. They are not recommended artistic timings. They test whether a sampling strategy can miss a narrow change whose neighboring samples agree. Both scenes use a 30-rate integer-base timebase and the same broader range, so the comparison does not depend on the fractional-rate glTF issue from the previous session.

The [producer](https://github.com/riftkuro/eclipse-blender/blob/7a55be9f5cd29d6279c1fd65e05ae5777ee18c41/engine.py) rounds authored times into take positions. The [interpolation module](https://github.com/riftkuro/eclipse-blender/blob/7a55be9f5cd29d6279c1fd65e05ae5777ee18c41/interpolation.py) supplies quarter-frame samples and midpoint refinement. The source facts explain which boundary was investigated; the actual generated dictionaries provide the observed outcomes.

## Why the result is not a destination-loss claim

The off-grid take retained the original fractional key at 24.0625 in its raw curve records. Its sampled transforms missed the peak, but another part of the payload preserved relevant authored information. The installed Eclipse consumer was not operated or inspected in this session. Therefore the result does not prove that Eclipse loses the pulse.

This distinction is a practical engineering lesson. A payload can contain both a sampled fallback and a richer representation. Examining only the sampled stream can produce a false negative for the complete route. Examining only the raw keys can produce a false positive if the recipient ignores them or cannot reproduce their evaluation context. Acceptance requires knowing which representation actually controls destination playback.

## Original adaptation for animation production

Define the feature that must survive before choosing sampling density. For a punch this might be the last anticipatory hold, the direction change into contact or a sharp recoil. For a camera it might be a whip, a settle or the start of a readable hold. The goal is not to preserve every accidental wobble; it is to preserve deliberate motion and expose unwanted changes without smoothing away the performance.

A midpoint test can miss a feature located away from the midpoint. That is true even when the local error estimator is very accurate at the point it examines. Use authored knots and declared event landmarks as independent witnesses. For driven or constrained motion, include additional evidence because the visible feature may not coincide with a directly authored key on the output object.

Do not solve this by blindly maximizing keys. More samples can increase payload size, editor work and transfer cost. First establish whether the destination uses exact curve records, sampled transforms or both. If a specific authored knot is omitted from the fallback representation, a bounded union of important times is a more explainable experiment than an indiscriminate density increase. Any correction needs a fresh source/destination comparison.

## Failure signatures and acceptance checks

Compare four things separately: source-authored times, producer sampling positions, evaluated samples and richer curve metadata. In the negative case, the authored list contains both 24.0625 and 24.125, the rounded positions collapse them, the sampled X remains zero and the raw curve list retains them. That four-part record makes the limitation concrete without overstating the final effect.

The positive midpoint control matters because it demonstrates that refinement actually ran and detected a feature under different placement. A checker that merely reports every export as suspicious would be less useful. The current tests distinguish a captured peak, a missed sampled peak and retained metadata.

For eventual artistic acceptance, inspect normal-speed destination motion and the known failure interval. No such playback was reviewed here. The tiny pulses are numerical witnesses; they cannot establish fluidity, quality or whether an intentional anime accent is readable to a player.

## Claude task prompt

When a sampled export seems to flatten an accent, inspect all representations in the take before declaring information lost. Record authored knots, sampling times, evaluated values and curve records. Include a difficult off-center event and a captured positive control. Require installed-destination playback to establish which representation wins. Preserve the intended action and avoid replacing a transfer diagnosis with arbitrary smoothing or key inflation.

Evidence: [Companion witness guide](Tools/Eclipse%20producer%20witness%20guide.md), [executed receipt](Tools/BridgeEvidence/session005-v2/results.json), [source ledger](Records/session005-sources.json).

Related: [EP31 Integer frame agreement misses subframe accents](EP31%20Integer%20frame%20agreement%20misses%20subframe%20accents.md), [EP35 The Eclipse companion take is not a glTF export](EP35%20The%20Eclipse%20companion%20take%20is%20not%20a%20glTF%20export.md), [EP37 Driver motion needs an explicit sampling domain](EP37%20Driver%20motion%20needs%20an%20explicit%20sampling%20domain.md), [Batch index](INDEX.md).
