---
title: "Vector Blur Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/filter/blur/vector_blur.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/filter/blur/vector_blur.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/filter/blur/vector_blur.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Vector Blur
Reference anchor: `bpy.types.CompositorNodeVecBlur`. ^rst-cc614e6a9067695f

# Vector Blur Node

Section anchor. ^rst-655ef66c9d56756f

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeVecBlur.webp).
> Figure option: :align: right
> Figure option: :alt: Vector Blur Node.
The Vector Blur node is a fast method for simulating [Motion Blur](../../../../glossary/index.md#^rst-d0c9142d1430bf2e) in compositing.
It uses the vector speed render pass to blur the image pixels in 2D.

## Inputs

Section anchor. ^rst-063e38d98d6ffe50

**Image**
Image input, to be linked to the "Combined" render pass.
**Speed**
Input for the "Vector" render pass.
See [Cycles render passes](../../../../render/layers/passes.md).
**Z**
Z depth, to be linked to the "Depth" render pass.
**Samples**
Quality factor.
**Shutter**
Duration of the motion blur in seconds, corresponding to the exposure time simulated for each frame.

## Outputs

Section anchor. ^rst-9327edf4fa2dc434

**Image**
Motion blurred image output.

## Usage

Section anchor. ^rst-c8dc0fd9795d6850

Even with a correct compositing setup with Image, Z and Speed nodes all linked to the appropriate passes,
there may still be artifacts. The 2D render passes do not contain 3D information,
and so the information what is behind a moving object or outside the camera view is lost.

Better results can be achieved by rendering the scene into multiple render layers,
applying vector blur to each render layer, and then compositing the results together.
Typically an animated character would be rendered in a separate render layer than the background set.
Especially if hair or transparency is involved this is important.

For other artifacts it can help to slightly blur the Speed pass or to set a Maximum Speed limit.
This helps to smoothen out the motion, but too much blurring leads to its own problems.

## Example

Section anchor. ^rst-170a982af139cb82

The *speed vector* in this example was created by animating the patterned sphere horizontally and
using a frame at the mid-point of the sequence.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_filter_vector-blur_example-base.jpg).
> Figure option: :width: 300px
Render result, no post-processing.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_filter_vector-blur_example-1.jpg).
> Figure option: :width: 300px
Composite, with Samples set to 32 and Blur set to 1.0.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/filter/blur/vector_blur.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/filter/blur/vector_blur.html)
