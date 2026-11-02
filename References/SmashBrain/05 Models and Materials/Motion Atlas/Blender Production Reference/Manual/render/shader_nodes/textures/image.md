---
title: "Image Texture Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/textures/image.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/textures/image.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/textures/image.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ShaderNodeTexImage`. ^rst-9c812abcecb4cabb

# Image Texture Node

Section anchor. ^rst-9c4920c8c1e6b84b

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeTexImage.webp).
> Figure option: :align: right
> Figure option: :alt: Image Texture Node.
Used for applying an image as a texture.

## Inputs

Section anchor. ^rst-17811d4e6e40dd4f

**Vector**
3D coordinate that's projected onto the 2D image using the selected *Projection* method.
The node then outputs the color and alpha at this projected point.

This slot is usually connected to an output of the [Texture Coordinate Node](../input/texture_coordinate.md).
If left unconnected, the coordinate is taken from the object's active UV map (with Z = 0).

## Properties

Section anchor. ^rst-ce94b80f3fc45034

**Image**
Image data-block to use.

**Interpolation**
Method to scale images up or down for rendering.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/textures/image.rst#L34).

- :Linear: Regular quality interpolation.
- :Cubic: Smoother, better quality interpolation. Bump maps should use this for best results.
- :Closest: No interpolation (nearest neighbor). Useful for rendering pixel art.
- :Smart: **Cycles Only**
Only for Open Shading Language. Use cubic interpolation when scaling up and linear when scaling down,
for better performance and sharpness.

**Projection**
How to project *Vector* onto the image for arriving at a color.

**:Flat:**
Place the image in a unit square (stretching from (0, 0, 0) to (1, 1, 0))
and project the *Vector* vertically onto it. This projection is typically used in combination
with UV maps.
**:Box:**
Place the image on each side of a unit cube (stretching from (0, 0, 0) to (1, 1, 1))
and project the *Vector* onto this cube, along the axis that's closest to the mesh normal.
This projection is commonly used in architectural models considering these have lots of
box-shaped objects.

**Blend**
Rather than projecting onto just one side (which creates sharp transitions), project onto
multiple sides and blend the results together. The higher the value, the more blending and
the smoother the result.

**:Sphere:**
Wrap the image around a sphere with origin (0.5, 0.5, 0.5), and project the *Vector* from
this origin onto this sphere. This projection is, of course, perfect for spherical objects
such as planets, and is also useful for organic objects.
**:Tube:**
Wrap the image around a cylinder with base (0.5, 0.5, 0) and height 1, and project the
*Vector* horizontally from the central axis onto this cylinder. This projection is useful for
a label on a bottle, for example. However, it's not suited for the top or bottom side of objects.

**Table — structured rows**
**Row 1**
**Column 1:**
Projections demonstrated using "Object" texture coordinates

**Row 2**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_textures_image_projection-flat.png).
Flat projection

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_textures_image_projection-box.png).
Box projection

**Row 3**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_textures_image_projection-sphere.png).
Sphere projection

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_textures_image_projection-tube.png).
Tube projection

**Extension**
How the image is extrapolated if *Vector* lies outside the regular (0, 0, 0) to (1, 1, 1) bounds:

- :Repeat: Repeat the image horizontally and vertically (tiling).
- :Extend: Extend the image by repeating the pixels on its edges.
- :Clip: Clip to the original image size and set all the exterior pixels values to transparent black.
- :Mirror: Repeatedly flip the image horizontally and vertically.

**Source**
Type of image (Single Image, Movie...). See [Image Settings](../../../editors/image/image_settings.md).

**Frames**
How many frames of the Movie-type image (video) to play. Past this point, the video will be paused
(unless *Cyclic* is enabled).

If you want to play the whole video, you can click
[Match Movie Length](../../../editors/image/image_settings.md#^rst-3f444627522b19a5) in the Image Editor's Sidebar,
then copy the *Frames* from there to the node.

**Start Frame**
Scene frame at which the video should start playing.

**Offset**
Number of frames to offset the video to an earlier point in time.
(Put differently: how many frames at the start of the video to skip.)

**Hint**
Blender plays video textures at the scene frame rate, not their original frame rate,
meaning they'll be faster or slower than intended if these frame rates don't match up.
You can put a [Driver](../../../animation/drivers/introduction.md) on the Offset to work
around this. Simply type the following into the field, replacing *StartFrame*,
*VideoFrameRate* and *SceneFrameRate* by their respective numbers:

#(frame - StartFrame) * (VideoFrameRate - SceneFrameRate) / SceneFrameRate

**Cyclic**
Start over after the last frame to create a continuous loop.

**Auto Refresh**
Update the video texture in the 3D Viewport when moving through the timeline.

**Color Space**
The [Color Space](../../../glossary/index.md#^rst-cfa5ec2cb224adbe) the image file was saved in.
See [Image Settings](../../../editors/image/image_settings.md#^rst-8c00008f6943d5dc) for details.

**Alpha**
How the image uses its [Alpha Channel](../../../glossary/index.md#^rst-d714d34d3fc1b4f7).
See [Image Settings](../../../editors/image/image_settings.md#^rst-a356ad17fe25afee) for details.

## Outputs

Section anchor. ^rst-667fd8ec41a65e71

**Color**
RGB color from image. If the image has transparency, the color is premultiplied if the Alpha output is used,
and non-premultiplied (straight) otherwise.
**Alpha**
Alpha channel from image.

## Examples

Section anchor. ^rst-31cb3f0c48578704

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_textures_image_example.jpg).
Image texture from [GoodTextures.com ](https://goodtextures.com/).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/textures/image.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/textures/image.html)
