---
title: Atlas integrity and temporal sampling counterexamples
tags: [research, vfx, non-mesh, experiment, texture, alpha]
date: 2026-10-16
---

# Atlas integrity and temporal sampling counterexamples

This is a new bounded offline experiment in original mathematical image generation, frame packing and temporal sampling. It complements the first pass's scheduling/ownership model. It does not run Roblox, After Effects or Blender, and does not certify artistic quality or device performance. [Editable source](expansion_lab.py), [results](results.json), [sampling ledger](sampling.json), [RGBA atlas](atlas-4x4.png), [comparison board](comparison.png).

## Inputs and purpose

The generator creates sixteen 128 by 128 RGBA cells containing an expanding analytic ring. A sinusoidal angular variation and an explicit opacity envelope make the cells distinct. The center stays fixed, and every cell reserves an eight-pixel transparent border. The cells are packed into a four-by-four atlas, then decoded and compared with the original arrays. The ring is a test signal, not a proposed final hero texture.

This choice isolates useful production failures. A ring makes center movement and edge contact easy to detect. A controlled frame count makes row order testable. Known alpha values make hidden-color contamination measurable. None of these checks require an imported asset or imply that a simple ring is high-quality VFX. The [original flipbook catalog study](../Visual%20Studies/02%20Flipbook%20library%20previews%20reveal%20contour%20and%20context%20differences.md) explains why contour design and character context remain separate judgments.

## Eight checks with failing controls

| Question | Candidate result | Deliberately bad control |
| --- | --- | --- |
| Does packing preserve cell bytes and alpha mode? | RGBA reload and all sixteen cells match | Wrong channel/layout assumptions would fail the round trip |
| Can row reversal be detected? | All sixteen intended positions known | Reversing tile rows mismatches all sixteen cells |
| Are borders actually transparent? | Zero alpha throughout every eight-pixel border | Border values are checked, not assumed from preview |
| Does oversize content reach a cell edge? | Normal frames stay inside | An oversized ring reaches 46 top-border samples |
| Can a duplicated frame hide in the count? | Sixteen unique cell hashes | Copying cell seven into eight leaves fifteen unique hashes |
| Can registration jitter be exposed? | Zero injected center displacement | Alternating synthetic offsets create a thirteen-pixel adjacent jump |
| Does hidden RGB affect a naive filter? | Alpha-weighted calculation retains the intended red | Naive averaging introduces blue contamination |
| Can a short peak be skipped? | Peak cell appears in a 60 Hz schedule | The same cell is absent in the tested 30 Hz schedule |

All eight checks passed for the saved experiment, meaning the intended counterexamples were detected. A passing check does not mean the bad controls became acceptable. The registration check measures deliberately injected offsets; it is not a general-purpose feature tracker or a claim that every changing contour should have a constant centroid.

## Alpha arithmetic and its limits

The [W3C PNG specification](https://www.w3.org/TR/png/) defines PNG color samples as unassociated with alpha. [Pillow's mode documentation](https://pillow.readthedocs.io/en/stable/handbook/concepts.html) distinguishes RGBA from its premultiplied RGBa mode. These facts justify being explicit about data representation. They do not establish the exact internal filter, compression or blend operation used by Roblox.

The synthetic filter averages opaque red and transparent blue in linear numerical channels. Averaging RGB and alpha independently produces a purple-tinted composite: approximately 0.35, 0.10, 0.35 over a 0.2 gray background. Weighting color by alpha before averaging gives approximately 0.60, 0.10, 0.10 after compositing. The board displays these controls as swatches. This is a demonstration of why transparent RGB and filtering assumptions matter, not an accusation that the engine uses the naive method.

The [texture-alpha production contract](../Engine%20and%20Lifecycle/01%20Texture%20alpha%20is%20a%20production%20contract%20not%20a%20glow%20fix.md) should therefore require a decoded-asset check, alpha-only preview and actual engine inspection. An eight-pixel border is an input to this experiment, not a universal safe gutter for every resolution or mip chain. The test does not simulate neighboring-cell contamination after GPU compression, so that remains an engine-facing review task.

## Temporal sampling result

A second model maps sixteen cells across a 0.4-second one-shot timeline. Cell seven is designated as the sole peak. With the chosen zero-phase schedules it appears zero times at 30 Hz, once at 60 Hz and three times at 144 Hz. This establishes a counterexample to the assumption that every authored atlas cell will be displayed. Changing start phase or duration can change the result. It is not a universal statement that all 30 Hz effects miss cell seven.

For production, do not put the only essential impact cue into a single fragile cell without checking playback. Widen the meaningful phase, use a separate event-driven accent, or adjust the texture sequence while preserving the attack's intended rhythm. Test the actual representation. The [earlier timing experiment](../../Lab/Logical%20timing%20does%20not%20guarantee%20identical%20rendering.md) makes the complementary point that a correct logical event ledger does not reconstruct historical native particles after a hitch.

## Visual findings and storage interpretation

The comparison board was inspected. The light-background version loses some contrast in early and late thin rings; the middle cells remain easier to see. This is an observed weakness of the synthetic example, not a finished look. The dark/light composites and all sixteen cells are retained so a later improvement can be compared directly. No continuous motion review was performed for the generated sequence.

The decoded 512 by 512 RGBA array occupies 1,048,576 bytes. That arithmetic is not the compressed PNG size or measured GPU residency. Do not claim a memory budget from one of those quantities while labeling it as another. The [quality-tier contract](../../Engine%20and%20Lifecycle/06%20Measure%20non-mesh%20cost%20without%20erasing%20the%20attack.md) requires actual device evidence for runtime claims.

Claude should keep the failed controls when adapting this experiment. Return the exact frame ordering, border measurements, duplicate detection and timing assumptions alongside visual comparisons. Use the [lightning authoring study](../Visual%20Studies/03%20Lightning%20flipbook%20authoring%20from%20path%20to%20engine%20preview.md) for an authored-texture application and the [failure-driven protocol](../Prompts/Claude%20non-mesh%20failure-driven%20authoring%20protocol.md) for acceptance. Passing automated checks is necessary evidence for these narrow contracts, not a substitute for compelling appearance.

Related: [Expansion index](../INDEX.md) · [Lab index](INDEX.md) · [Original flipbook lifecycle study](../../Engine%20and%20Lifecycle/04%20Flipbook%20lifetime%20and%20texture%20sampling%20change%20the%20performance.md)
