---
title: "Post Processing"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/output/properties/post_processing.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/output/properties/post_processing.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/output/properties/post_processing.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Post Processing

Section anchor. ^rst-a13e8f86a93d6653

**UI reference**
:Panel:     **Properties → Output → Post Processing**
The Post Processing panel is used to control different options used to process your image after rendering.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_output_properties_post-processing_panel.png).
> Figure option: :align: right
Post Processing panel.

Reference anchor: `bpy.types.RenderSettings.use_compositing`. ^rst-1666512db7e26e68

**Pipeline -- Compositing**
Renders the output from the compositing node setup,
and then applies the Composite node tree on all images,
displaying the image inputted in the Group Output node.

Reference anchor: `bpy.types.RenderSettings.use_sequencer`. ^rst-4f96d5e619499042

**Pipeline -- Sequencer**
Renders the output of the Video Sequence editor, instead of the view from the 3D scene's active camera.
If the sequence contains Scene strips, these will also be rendered as part of the pipeline.
If *Compositing* is also enabled, the Scene strip will be the output of the Compositor.

Reference anchor: `bpy.types.RenderSettings.dither_intensity`. ^rst-5815d585b3b0e1ec

**Dither**
Dithering is a technique for blurring pixels to prevent banding that is seen in areas of
gradients, where stair-stepping appears between colors.
Banding artifacts are more noticeable when gradients are longer, or less steep.
Dithering was developed for graphics with low bit depths,
meaning they had a limited range of possible colors.

Dithering works by taking pixel values and comparing them with a threshold and
neighboring pixels then does calculations to generate the appropriate color.
Dithering creates the perceived effect of a larger color palette by creating a sort of visual color mixing.
For example, if you take a grid and distribute red and yellow pixels evenly across it,
the image would appear to be orange.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/output/properties/post_processing.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/output/properties/post_processing.html)
