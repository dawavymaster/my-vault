---
title: "Bokeh Blur Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/filter/blur/bokeh_blur.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/filter/blur/bokeh_blur.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/filter/blur/bokeh_blur.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Bokeh Blur
Reference anchor: `bpy.types.CompositorNodeBokehBlur`. ^rst-73cfb0e2d1fffa79

# Bokeh Blur Node

Section anchor. ^rst-90f9ccca51914f43

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeBokehBlur.webp).
> Figure option: :align: right
> Figure option: :alt: Bokeh Blur Node.
The Bokeh Blur node generates a bokeh type blur similar to Defocus.
Unlike defocus an in-focus region is defined in the Compositor.
There is also more flexibility in the type of blur applied through
the [Bokeh Image](../../input/bokeh_image.md) node.

Several performance optimizations are also available such as calculation area restriction and masking.

## Inputs

Section anchor. ^rst-5a5f0c955a473853

**Image**
Standard color input.
**Bokeh**
This is an input for the [Bokeh Image](../../input/bokeh_image.md) node.
**Size**
The amount of blur, measured in pixels.
Size can either be a single value across the entire image or a variable value controlled by an input image.
**Bounding Box**
This can be used with a [Box Mask](../../mask/box_mask.md)
matte node or with a [Mask](../../input/mask.md)
input node to restrict the area of the image the blur is applied to. This could be helpful, for example,
when developing a node system by allowing only a small area of the image to be filtered
thus saving composite time each time adjustments are made.

## Outputs

Section anchor. ^rst-150843fd17d35476

**Image**
Standard color output.

## Examples

Section anchor. ^rst-00457088353ec191

Three examples of how the size input may be used follow.

An [ID masked](../../mask/id_mask.md)
alpha image can be used so that a background is blurred while foreground objects remain in focus.
To prevent strange edges the [Dilate Node](../dilate_erode.md) should be used.

The Z pass can be visualized using a [Map Range](../../utilities/math/map_range.md) node
and a [Color Ramp](../../color/color_ramp.md) node
as described in [Render Layers](../../input/scene/render_layers.md).
A *multiply* [Math](../../utilities/math/math.md) node can be used following the color ramp
so that a blur value greater than one is used for objects outside the focal range.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_filter_bokeh-blur_example-1.png).
> Figure option: :width: 640px
Z pass used.

A manually created grayscale image can be used to define the sharp and blurry areas of a preexisting image.
Again, a Multiply Node can be used so that a blur value greater than one is used.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_filter_bokeh-blur_example-2.png).
> Figure option: :width: 640px
Image used.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_filter_bokeh-blur_example-1-render.jpg).
Z pass used.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_filter_bokeh-blur_example-2-render.jpg).
Image used.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/filter/blur/bokeh_blur.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/filter/blur/bokeh_blur.html)
