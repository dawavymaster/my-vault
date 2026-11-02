---
title: "Test temporal sample density before increasing texture resolution"
date: 2026-10-16
tags: [vfx, sampling, timing, offline-experiment]
status: offline-tested-runtime-untested
---

# Test temporal sample density before increasing texture resolution

More pixels in each frame would not have recovered the omitted contact moment in this experiment. The missing information lies between sampled times. To separate spatial detail from temporal coverage, a second offline calculation evaluates the same analytic accent envelope using eight, sixteen, thirty-two and sixty-four capture cells over the same 1.2-second duration. No new textures or atlases were generated for this sweep. Its outputs are numeric source-sampling measurements, not four additional effects or tested runtime configurations.

With the capture origin fixed at zero, the strongest stored envelope is approximately 0.18946 for eight cells, 0.56893 for sixteen, 0.77945 for thirty-two and 0.88858 for sixty-four. The diagnostic threshold is 0.8. Doubling sixteen to thirty-two cells improves capture but still misses that selected threshold at the original alignment. Sixty-four cells pass it in this calculation. This is a concrete reason to inspect what an increased frame count actually captures instead of treating a larger number as a universal guarantee of readability.

The threshold is an authoring probe, not a perceptual law. It refers to one scalar multiplier inside the original effect, before background compositing and display. A person could notice a lower value, miss a higher value, or interpret the strongest star as the wrong event. The light-background comparison remains weak even when the peak is stored. Numeric coverage should narrow the next question; it should not be promoted into a human detection score, an accessibility claim or an engine brightness measurement.

The sweep also shifts the source grid across 1,001 offsets within one sampling interval. For sixteen cells, captured maxima range from approximately 0.52543 to 0.91141. Three hundred of those enumerated offsets meet the chosen threshold. For thirty-two cells, six hundred do; for sixty-four, all 1,001 tested offsets do. These are counts from a deterministic grid of source alignments, not probabilities measured in a game. They do not model dropped frames, randomized particle birth, network delay or a viewer's attention.

This result changes how a production brief should request optimization. First identify which phases must survive and the temporal error that is acceptable. Then compare candidate cell counts at the same source duration and origin, followed by a bounded offset sweep if alignment is uncertain. Preserve the highest-resolution source representation so a lower-cost export can be regenerated. Record both the best and worst tested offsets, because a single lucky alignment can conceal a fragile sampling strategy.

The official Roblox guide describes several flipbook layouts, spacing requirements and memory considerations. Those constraints matter when selecting a real texture budget, but no GPU memory or rendering performance was measured here. A higher cell count may demand different spatial resolution, storage or authoring choices; that tradeoff requires an integration trial. The present decision is narrower: do not spend a texture-resolution increase on a temporal omission without first showing the missing phase. Keep count, capture spacing and native payload size as separate variables in the manifest and in any AI revision request.

Evidence: [Numeric sensitivity sweep](Artifacts/sampling-sensitivity.json) · [Executable sweep](Artifacts/sampling_sensitivity.py) · [Roblox particle guide](https://create.roblox.com/docs/effects/particle-emitters)

Related: [A retained contact peak can still arrive late](A%20retained%20contact%20peak%20can%20still%20arrive%20late.md) · [Export validation must travel with the capture schedule](Export%20validation%20must%20travel%20with%20the%20capture%20schedule.md)
