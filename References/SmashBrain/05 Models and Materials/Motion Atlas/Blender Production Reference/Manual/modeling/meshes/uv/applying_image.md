---
title: "Using UV Maps"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/uv/applying_image.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/uv/applying_image.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/uv/applying_image.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Using UV Maps

Section anchor. ^rst-e850040c66083873

Sooner or later, you may want to use an image texture on your model.
The UV Editor allows you to map textures directly to the mesh faces.
The 3D Viewport shows you the object being textured.
If you set the 3D Viewport into Textured viewport shading,
you will immediately see any changes made in the UV Editor, and vice versa.
This is because no real rendering is taking place; it is all just viewport shading.
If you were to apply an image to UVs then render, the texture would not show up by default.
So to render an image, you must:

- Create a Material for the object.
- Tell Blender to use the UV textures on faces when rendering.

To create a Material, you have to click *Add New* Material in the Shading context.

There are two ways to tell Blender to use the UV texture when rendering;
the quick way and the proper way.

The quick way is to use generated UV coordinates. Generated coordinates is used by
default by all [Texture nodes](../../../render/shader_nodes/textures/index.md),
with the exception of Image textures that use UV coordinates by default.
To use generated coordinates for images as well use the *Generated* output of
the [Texture Coordinate node](../../../render/shader_nodes/input/texture_coordinate.md).

The proper way is to use [UV Unwrapping](unwrapping/index.md)
to manually generate UV coordinates. To use UV mapping,
use the [Texture Coordinate node](../../../render/shader_nodes/input/texture_coordinate.md)
(UV output) or the [UV Map node](../../../render/shader_nodes/input/uv_map.md)
and select the UV map to use, "UVMap" by default.

Full details of using Image textures are on
the [Image Textures](../../../render/materials/legacy_textures/types/image_movie.md) page.

**Note: Material is Required for Rendering**
You can perform UV texturing on a mesh within Blender without assigning a material,
and you will even see it in your 3D Viewport in textured viewport mode. However, when you render,
you will just get a default gray if the object does not have a Material assigned.
You will get a black if you do not load an image. If you do not create a texture that uses the image,
your object will render according to the procedural material settings.

## Using the Test Grid

Section anchor. ^rst-99c1463dfa358c61

If your image is a base uniform pattern and
you want the application of that image to your model to look like cloth,
you do **not** want any stretching (unless you want the cloth to look like spandex).
You may also need to test your UV mapping with a test image:

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_uv_applying-image_test-grid-uvs.png).
> Figure option: :width: 320px
The test grid applied to the UVs.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_uv_applying-image_test-grid-geometry.png).
> Figure option: :width: 320px
A preview of the texture on the geometry.

When you render, the mesh will have the test grid as its colors,
and the UV texture will be the size image you specified.
Note that Blender has a built-in test image. To use it, press the New button of the data-block menu
in the Image editor header and change the *Generated Type* to UV Grid.

### Modifying Your Image Texture

Section anchor. ^rst-d9da06b4c3cd1a65

**See also**
- [Render Bake](../../../render/cycles/baking.md)
- [Texture Paint](../../../sculpt_paint/texture_paint/introduction.md)

The advantage to saving as a separate file is that you can easily switch textures just by
copying other image files over it, and you can use external editing programs to work on it.
The advantage of packing is that your whole project is kept in the blend-file,
and that you only have to manage one file.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/uv/applying_image.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/uv/applying_image.html)
