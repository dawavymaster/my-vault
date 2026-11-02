---
title: "Format"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/output/properties/format.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/output/properties/format.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/output/properties/format.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Format

Section anchor. ^rst-f67576aa77dbc280

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_output_properties_format_panel.png).
Format panel.

Several render presets exist with common resolution and frame rates
for TVs and screens can be selected in the panel header.

Reference anchor: `bpy.types.RenderSettings.resolution_x`. ^rst-9c357f9e1e67a23d

Reference anchor: `bpy.types.RenderSettings.resolution_y`. ^rst-ab057129416c37a0

**Resolution X, Y**
The number of pixels horizontally and vertically in the image.

Reference anchor: `bpy.ops.render.swap_dimensions`. ^rst-f55228ff893f58fd

**Tip**
The image can be quickly switched between landscape and portrait orientation
by right-clicking the resolution fields and choosing *Swap Dimensions*.

Reference anchor: `bpy.types.RenderSettings.resolution_percentage`. ^rst-00c049ebaf618a46

**Percentage**
Slider to reduce or increase the size of the rendered image relative to the *Resolution* values.
This is useful for small test renders that have the same proportions as the final image.

Reference anchor: `bpy.types.RenderSettings.pixel_aspect_x`. ^rst-c0c410af3cccbc87

Reference anchor: `bpy.types.RenderSettings.pixel_aspect_y`. ^rst-5969a9a031cf9eff

**Aspect X, Y**
Older televisions may have non-square pixels,
so this can be used to control the shape of the pixels along the respective axis.
This will *pre-distort* the images which will look stretched on a computer screen,
but which will display correctly on a TV set.
It is important that you use the correct pixel aspect ratio when rendering to prevent re-scaling,
resulting in lowered image quality.

Reference anchor: `bpy.types.RenderSettings.use_border`. ^rst-63e82cd722eda79f

**Render Region**
Renders just a portion of the view instead of the entire frame.
See the [Render Region](../../../editors/3dview/navigate/regions.md#^rst-a2de2ac5f8bb6b54)
documentation to see how to define the size of the render region.

Reference anchor: `bpy.types.RenderSettings.use_crop_to_border`. ^rst-aa27bdb836411ef8

**Crop to Render Region**
Crops the rendered image to the size of the render region,
instead of rendering a transparent background around it.

Reference anchor: `bpy.types.RenderSettings.fps`. ^rst-0f7d0b8d36df4ac8

Reference anchor: `bpy.types.RenderSettings.fps_base`. ^rst-2cffa9a9f9f7e88c

**Frame Rate**
The number of frames that are displayed per second, relevant for [Animation](../animation.md).
The menu gives several common frame rates, custom frame rates can be used by selecting *Custom*
which gives access to the following properties:

**FPS**
The frame rate, expressed in frames per second.
**Base**
Some standards require a more precise frame rate, for example NTSC.
These can be represent as a fraction where the *Base* value
is used as the fraction's denominator and the FPS being the numerator:
$\frac{FPS}{Base}$.

**See also**
[Viewport Playback Frame Rate Limited](../../../troubleshooting/3d_view.md#^rst-9027d80858c9519e)

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/output/properties/format.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/output/properties/format.html)
