---
title: "Kuwahara Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/creative/kuwahara.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/creative/kuwahara.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/creative/kuwahara.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Kuwahara
Reference anchor: `bpy.types.CompositorNodeKuwahara`. ^rst-757b6f04e1f61878

# Kuwahara Node

Section anchor. ^rst-af4e43b488de67e5

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeKuwahara.webp).
> Figure option: :align: right
> Figure option: :alt: Kuwahara Node.
The Kuwahara node implements the Kuwahara filter as well as its anisotropic
variant. The Kuwahara filter is a smoothing filter that tries to preserve the
edges in the image. The smoothing effect of the anisotropic variant is similar
to brush strokes, so the node can be used to create stylized painting effects.

## Inputs

Section anchor. ^rst-91a080332db7fa43

**Image**
Standard color input.

**Size**
Controls the size of the smoothing neighborhood. Large values may introduce
artifacts for highly detailed areas. For the anisotropic method, the larger
the size, the slower the filter.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_filter_kuwahara-node_original.webp).
Original.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_filter_kuwahara-node_size3.webp).
Size: 3.

**Row 2**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_filter_kuwahara-node_size6.webp).
Size: 6.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_filter_kuwahara-node_size9.webp).
Size: 9.

**Type**
- :Classic: A simple smoothing method that averages the local square
neighborhood of the image while preserving edges. Produces blocky results
due to the square neighborhood and provides no tuning parameters, but is
faster to compute.
- :Anisotropic: A complex smoothing method that averages the local
neighborhood of the image in the direction of the flow of the edges,
thus preserving the edges in the output. Produces painterly-like results
and provides multiple tuning parameters, while being slower to compute.

**Uniformity**
Controls the uniformity of the directions of the edges of the image. Non
uniform directions are nearly never desirable, so this should typically be
increased until the user notices the result is no longer changing in a
significant way. Further increases would produces worst results and increase
compute time.

**Sharpness**
Controls the sharpness of the edges of the image.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_filter_kuwahara-node_original.webp).
Original.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_filter_kuwahara-node_sharpness0.webp).
Sharpness: 0.

**Row 2**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_filter_kuwahara-node_sharpness05.webp).
Sharpness: 0.5.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_filter_kuwahara-node_sharpness1.webp).
Sharpness: 1.

**Eccentricity**
Controls how thin and directional the filter is. Low eccentricity corresponds
to circular omnidirectional features while high eccentricity corresponds to
thin directional features.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_filter_kuwahara-node_original.webp).
Original.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_filter_kuwahara-node_eccentricity0.webp).
Eccentricity: 0.

**Row 2**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_filter_kuwahara-node_eccentricity1.webp).
Eccentricity: 1.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_filter_kuwahara-node_eccentricity2.webp).
Eccentricity: 2.

**High Precision **Classic****
Uses a more precise but slower method. Use if the output contains undesirable noise.

## Outputs

Section anchor. ^rst-c7e450f2a873ffb0

**Image**
Standard color output.

## Notes

Section anchor. ^rst-91f420c1b8336b94

**Iterations**
The filter can be applied multiple times by chaining the node multiple times.
This chaining can produce more flat filtering.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_filter_kuwahara-node_original.webp).
Original.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_filter_kuwahara-node_iterations1.webp).
Iterations: 1.

**Row 2**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_filter_kuwahara-node_iterations2.webp).
Iterations: 2.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_filter_kuwahara-node_iterations3.webp).
Iterations: 3.

**Performance**
The filter can be expensive to compute for high size input and high resolution
images. To improve performance, consider scaling down the image, applying the
filter, then scaling it up again. This can work well because the filter
already attenuates low frequency details.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/creative/kuwahara.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/creative/kuwahara.html)
