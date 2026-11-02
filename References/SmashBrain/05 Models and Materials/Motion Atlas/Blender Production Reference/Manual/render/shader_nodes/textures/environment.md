---
title: "Environment Texture Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/textures/environment.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/textures/environment.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/textures/environment.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ShaderNodeTexEnvironment`. ^rst-1aab6b14e6c6e291

# Environment Texture Node

Section anchor. ^rst-cd2f2447ea9ca72c

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeTexEnvironment.webp).
> Figure option: :align: right
> Figure option: :alt: Environment Texture Node.
The Node *Environmental Texture* is used to light your scene using an environment map image file as a texture.

**Tip**
An *Environment Texture* node can be created by dragging an image file into
the Shader Editor while editing the *World* shader.

## Inputs

Section anchor. ^rst-eaf6780b0f39b54f

**Vector**
Texture coordinate for texture look-up. If this socket is left unconnected,
the image is mapped as environment with the Z axis as up.

## Properties

Section anchor. ^rst-a02d65067e7aa069

**Image**
Image data-block used as the image source.
Additional settings can be found in **Sidebar → Item → Properties**:
These include options to control the alpha channel along with addition options for the color space.
These addition options are documented with the rest of
[Common Image Settings](../../../editors/image/image_settings.md#^rst-6e4ec858e6b09803).
**Color Space**
Type of data that the image contains, either Color or Non-Color Data.
For most color textures the default of Color should be used, but in case of e.g. a bump or alpha map,
the pixel values should be interpreted as Non-Color Data, to avoid doing any unwanted color space conversions.

The list of color spaces depends on the active [OCIO config](../../color_management/opencolorio.md#^rst-d00792367982dbd6).
The default supported color spaces are described in detail here:
[Default OpenColorIO Configuration](../../color_management/color_spaces.md#^rst-d9e160ff99903b4e)

**Texture Interpolation**
Interpolation method used for the environment texture. The following interpolations are available:

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/textures/environment.rst#L48).

- :Linear: Regular quality interpolation.
- :Closest: No interpolation, use closest pixel.
- :Cubic: Smoother, better quality interpolation.
- :Smart: Bicubic when magnifying, otherwise Bilinear is used.
This is only available for [OSL](../../cycles/osl/index.md).

**Projection Method**
Allows you to use different types of environmental maps. The following methods are supported:

- :Equirectangular: Projection from an Equirectangular photo.
- :Mirror Ball: Projection from an orthographic photo or mirror ball.

## Outputs

Section anchor. ^rst-b5805987aaa322bd

**Color**
RGB color from the image.

## Examples

Section anchor. ^rst-6f29f085c21199f2

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_textures_environment_example.jpg).
> Figure option: :width: 200px
HDR image from [OpenFootage.net ](https://www.openfootage.net/?p=986).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/textures/environment.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/textures/environment.html)
