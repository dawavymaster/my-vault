---
title: "Bokeh Image Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/input/bokeh_image.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/input/bokeh_image.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/input/bokeh_image.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Bokeh Image
Reference anchor: `bpy.types.CompositorNodeBokehImage`. ^rst-6962d0e658fdbd38

# Bokeh Image Node

Section anchor. ^rst-c375f5afbc882a79

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeBokehImage.webp).
> Figure option: :align: right
> Figure option: :alt: Bokeh Image Node.
The *Bokeh Image* node generates a special input image for use with
the [Bokeh Blur](../filter/blur/bokeh_blur.md) filter node.

The *Bokeh Image* node is designed to create a reference image which simulates optical parameters
such as aperture shape and lens distortions which have important impacts on bokeh in real cameras.

## Inputs

Section anchor. ^rst-eaf6780b0f39b54f

The first three settings simulate the aperture of the camera.

**Flaps**
Sets an integer number of blades for the cameras iris diaphragm.
**Angle**
Gives these blades an angular offset relative to the image plane.
**Roundness**
Sets the curvature of the blades with (0 to 1) from straight to bringing them to a perfect circle.
**Catadioptric Size**
Provides a type of distortion found in mirror lenses and some telescopes.
This can be useful to produce a visual complex bokeh.
**Color Shift**
Introduces chromatic aberration into the blur such as would be caused by a tilt-shift lens.

## Outputs

Section anchor. ^rst-cbd295bca3cd25dc

**Image**
The generated bokeh image.

## Example

Section anchor. ^rst-a37ba6ac016c5cef

In the example below the *Bokeh Image* is used to define the shape of the bokeh for
the [Bokeh Blur](../filter/blur/bokeh_blur.md) node.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_filter_bokeh-blur_example-1.png).
> Figure option: :width: 640px
Example of *Bokeh Image* node.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/input/bokeh_image.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/input/bokeh_image.html)
