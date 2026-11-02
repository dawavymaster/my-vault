---
title: "Changing trail persistence does not change the source journey"
date: 2026-10-16
tags: [vfx, motion, trail, offline-experiment]
status: offline-tested-runtime-untested
---

# Changing trail persistence does not change the source journey

The new experiment separates the moving source from the history it leaves behind. A cyan head travels along an original quadratic path from pixel position (25,184) to (211,139), shaped by the control point (93,31). Travel begins at 0.100 seconds and stops at 0.700. Blue segments are deposited every 25 milliseconds along the traveled path. Two variants change only the segment lifetime: 0.120 seconds versus 0.300 seconds. Path, emission cadence, colors, drift, seed, head timing and output sampling remain fixed.

Direct inspection shows a compact short tail in the first variant and a longer curved history in the second. The cyan head occupies the same place at matched times, and isolated head images are pixel-identical across the comparison. At 0.825 seconds, the short effect is blank while the long version still contains blue residue without a cyan head. The result demonstrates persistence after travel, rather than a slower source or an additional projectile. The separate layer sheet makes that distinction visible without relying on a narrative description.

Lifetime is one independent input, but it has several visible consequences. Segment opacity and width are functions of normalized age, so a longer lifetime preserves their youthful values for longer as well as retaining older segments. At 0.400 seconds, the short variant has five living segment records and the long one has twelve. Some records can have zero alpha at birth, so a living-record count is not a count of clearly visible shapes. The longer history is both more extensive and denser in the image; it is not a pure length-only edit.

The longer result also exposes a stylistic weakness. Independent normal drift and separate aging make the blue path look like a chain of short marks. It is a segmented energy trace, not a smooth ribbon or a demonstrated fluid effect. On the light diagnostic background, the faint blue tail loses strength even though the cyan head remains visible. These observations constrain the interpretation of the experiment. Longer persistence is useful when the design needs a remembered path, but it is not automatically a quality improvement.

The controlled decision is to preserve both versions without simultaneously changing drift, width, cadence or color. Any of those changes could improve continuity, but combining them here would obscure the reason the two images differ. A later smoothing experiment could keep the long lifetime and compare one specified join or drift policy. It should retain the current segmented result as its baseline, rather than overwrite the evidence and retrospectively claim the first version was already a continuous streak.

For a character move, choose the visual responsibility of the history before choosing a lifetime. A brief weapon slash may need only enough persistence to reveal direction, while a magical projectile might leave a longer fading path. That choice must still respect visibility of the actor and gameplay. This prototype contains no collision, damage, world lighting or multiplayer state. It tests a small authoring relationship in native RGBA images; the current notes do not certify a final combat effect or authorize changes to approved movement.

Evidence: [Matched lifetime comparison](Artifacts/persistence-comparison.png) · [Isolated layers](Artifacts/layer-clock-comparison.png) · [Experiment measurements](Artifacts/experiment.json)

Related: [A deposited segment belongs to its birth position](A%20deposited%20segment%20belongs%20to%20its%20birth%20position.md) · [Layer-isolated comparisons reveal what a timing revision changed](../Directional%20VFX%20lab/Layer-isolated%20comparisons%20reveal%20what%20a%20timing%20revision%20changed.md)
