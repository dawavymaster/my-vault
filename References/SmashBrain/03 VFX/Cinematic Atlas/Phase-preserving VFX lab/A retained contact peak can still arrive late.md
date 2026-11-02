---
title: "A retained contact peak can still arrive late"
date: 2026-10-16
tags: [vfx, sampling, timing, offline-experiment]
status: offline-tested-runtime-untested
---

# A retained contact peak can still arrive late

The controlled revision retains a brighter contact star without repairing the sequence's timing. Sixteen original RGBA frames sample the existing directional effect over 1.2 seconds. The uniform schedule evaluates cell seven at 0.525 seconds. The revised schedule evaluates only that cell at 0.46475 seconds, the highest accent-envelope value found on a ten-microsecond search grid. Every image-generation parameter remains unchanged. This is a test of choosing a different moment from the same effect, not a brighter color, wider star or different animation curve.

The captured scalar envelope rises from approximately 0.56893 to 0.91141 in that selected cell. Direct comparison shows a brighter gold star whose outer arms are more apparent. The cyan streak is also brighter, because the entire image was sampled earlier in its fade. Orange aftermath differs because its particles have a different age. These are important consequences of whole-frame capture: changing one timestamp changes every time-dependent layer in the image. It would be inaccurate to describe the output as an isolated accent-opacity revision.

The other fifteen paired frames have identical decoded pixels. The camera-like diagnostic view, contact panel, geometry, color values, particle identities and seed are fixed. The panel is background context and does not appear in the exported transparent images. This gives the comparison a clear causal boundary. More visible gold is attributable to selecting the peak moment rather than modifying the source design. It does not establish that the stronger cell will read better when inserted into a complete move.

Equal-duration diagnostic playback assigns each cell 75 milliseconds. Cell seven therefore begins at 0.525 seconds in both versions. At the original peak time, both equal-duration rows still display cell six: the cyan streak has arrived, but the gold accent has not appeared. The revised peak is presented 60.25 milliseconds after its source moment. When it appears, it is held until the next cell. Preserving an important image and preserving the time of an important event are different acceptance conditions.

The alternative source-timed diagnostic begins each cell at its declared capture timestamp. That presents the revised peak near its source time, but holds the image until the following sample at 0.600 seconds. The comparison sheet shows an almost unchanged strong star across multiple later observations. A timing correction at the start of a cell can therefore create a duration error at its end. Neither diagnostic policy reproduces the continuous analytic envelope between sparse samples.

The production decision is to keep both exports as evidence rather than announce the revision as finished VFX. The bright-background comparison still weakens the gold star and orange fragments. The stationary cyan tail and flat contact panel remain stylistic limitations inherited from the preceding lab. Author and root inspected the saved sheets, not uninterrupted engine playback. A useful next instruction is to report peak capture, peak display time and peak hold duration separately, then propose a narrowly scoped follow-up for the failed condition. No game effects, approved locomotion or UI were changed.

Evidence: [Capture comparison](Artifacts/capture-comparison.png) · [Playback clocks compared](Artifacts/playback-clock-comparison.png) · [Measured envelopes and timestamps](Artifacts/experiment.json)

Related: [Capture timestamps and playback clocks are different contracts](Capture%20timestamps%20and%20playback%20clocks%20are%20different%20contracts.md) · [Layer-isolated comparisons reveal what a timing revision changed](../Directional%20VFX%20lab/Layer-isolated%20comparisons%20reveal%20what%20a%20timing%20revision%20changed.md)
