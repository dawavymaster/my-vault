---
title: "Introduction"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: sculpt_paint/texture_paint/introduction.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/texture_paint/introduction.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/texture_paint/introduction.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Introduction

Section anchor. ^rst-f9f3ac60d58e51b9

A UV texture is a picture (image, sequence or movie)
that is used to color the surface of a mesh.
The UV texture is mapped to the mesh through one or more UV maps.
There are three ways to establish the image used by the UV texture:

1. Use any image editing program to create an image. In the Image Editor,
    select the UV texture and load the image. Blender will then use
    that texture's UV map to transfer the colors to the faces of the mesh.
1. Paint a flat image in the Image Editor onto the currently selected UV texture,
    using its UV map to transfer the colors to the faces of the mesh.
1. Paint the mesh in the 3D Viewport, and let Blender use
    the currently selected UV map to update the UV texture
    (as discussed below).

Blender features a built-in paint mode called *Texture Paint* which is designed
specifically to help you edit your UV textures and images quickly and
easily in either the Image Editor or the 3D Viewport.
Since a UV texture is just a special-purpose image,
you can also use any external paint program, like GIMP or Krita.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_texture-paint_introduction_example.png).
> Figure option: :align: right
> Figure option: :width: 430px
Texture painting in Blender.

Since a mesh can have layers of UV textures, there may be many images that color the mesh.
However, each UV texture only has one image.

*Texture Paint* works in both a 3D Viewport and the Image Editor.
In the 3D Viewport in Texture Paint Mode, you paint directly on the mesh by projecting onto the UVs.

**Tip: Memory Optimization**
*Texture Paint* is fast and responsive when working in the 3D Viewport and
when your image is sized as a square where the side lengths are a power of two,
e.g. 256×256, 512×512, 1024×1024, etc.

## Getting Started

Section anchor. ^rst-0a6a6723fbfc4251

The object to be painted on must first be [unwrapped](../../modeling/meshes/uv/unwrapping/introduction.md).
UVs can be added traditionally, with standard [Unwrapping Tools](../../modeling/meshes/editing/uv.md),
or by adding [Simple UVs](tool_settings/texture_slots.md#^rst-8e0ae7bf6c16c1ee) in Texture Paint mode.

**Note**
When no UV layers can be detected, Blender will display a warning message.

Once you have unwrapped your model to a UV map, you can begin the texturing process.
To use texture paint you may do any of the following:

- Activate the Texture Paint workspace. Here the 3D Viewport has the Texture Paint Mode enabled
and the Image Editor is already switched to Paint mode.
- In the 3D Viewport, select Texture Paint Mode from the mode selector in the header,
and you can paint directly onto the mesh.
- In the Image Editor, switch the mode to Paint (shown in the image to the right).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_texture-paint_introduction_paint-mode.png).
> Figure option: :align: right
Enabling Paint mode.

Once you enable Texture Painting, your mouse becomes a brush.
As soon as you enable Texture Painting or switch to Texture Paint Mode,
different tools become available in the Toolbar.

In the Image Editor, you paint on a flat canvas that is wrapped around the mesh using UV coordinates.
Any changes made in the Image Editor show up immediately in the 3D Viewport, and vice versa.

To work with the UV layout (for example, to move coordinates) you must use the [UV Editor](../../editors/uv/index.md).

A full complement of brushes and colors can be selected from the Sidebar region in the Image Editor.
Brush changes made in either panel are immediately reflected in the other panel.
However, the modified texture will **not** be saved automatically;
you must explicitly do so with [Save Image](../../editors/image/editing.md#^rst-bf1a58cdcad44673).

## Texture Preview

Section anchor. ^rst-83871213d965c620

If your texture is already used to color, bump map, displace, alpha-transparent, etc.,
a surface of a model in your scene (in other technical words,
is mapped to some aspect of a texture via a texture channel using UV as a map input),
you can see the effects of your painting in the context of your scene as you paint.

To do this, set up side-by-side areas, one Area in 3D Viewport set to *Texture* shading option,
and in the second Area the Image Editor loaded with your image.
Position the 3D Viewport to show the object that is UV-mapped to the loaded image.
In the image to the right, the texture being painted is mapped to the "Normal" attribute,
and is called "bump mapping", where the grayscale image is used to make the flat surface appear bumpy.
See Texture Mapping Output for more information on bump mapping.

## Saving

Section anchor. ^rst-0f1d14e3a51af93b

If the header menu item Image has an asterisk next to it
means that the image has been changed, but not saved.
Use [Save Image](../../editors/image/editing.md#^rst-bf1a58cdcad44673) or [Save Image As](../../editors/image/editing.md#^rst-b587e08908230d3c)
to save your work with a different name or overwrite the original image.

**Note: UV Textures**
Since images used as UV textures are functionally different from other images,
you should keep them in a directory separate from other images.

The image format for saving is independent of the format for rendering.
The format for saving a UV image is selected in the header of the File Browser,
and defaults to `PNG` (`.png`).

If Packing is enabled in the File Browser's header, or if you [manually pack](../../editors/image/editing.md#^rst-b4fa37f0175c72fd),
saving your images to a separate file is not necessary.

## Using an External Image Editor

Section anchor. ^rst-95bfea0e4d89cca3

If you use an external program to edit your UV texture, you must:

1. Run that paint program (GIMP, Krita, etc.).
1. Load the image or create a new one.
1. Change the image.
1. And re-save it within that program.
1. Back in Blender, you reload the image in the Image Editor.

You want to use an external program if you have teams of people using different programs
that are developing the UV textures, or if you want to apply any special effects
that Texture Paint does not feature, or if you are much more familiar with
your favorite paint program.

## Known Limitations

Section anchor. ^rst-14b0a51596d46878

### UV Overlap

Section anchor. ^rst-c43cb1eea3afe2b6

In general overlapping UVs are not supported (as with texture baking).

However, this is only a problem when a single brush stroke paints onto multiple faces
that share a texture.

### Perspective View & Faces Behind the View

Section anchor. ^rst-2ee52ba928246284

When painting onto a face which is partially behind the view (in perspective mode),
the face cannot be painted on.
To avoid this, zoom out or use an orthographic viewport.

### Perspective View & Low Poly

Section anchor. ^rst-dd5d73a24fd379e6

When painting onto a face in perspective mode onto a low-poly object with
normals pointing away from the view, painting may fail; to workaround disable
the [Normal Falloff](../brush/falloff.md#^rst-6803d9445db434a0) option in the stroke settings.

Typically this happens when painting onto the side of a cube
(see [Blender bug #34665 ](https://projects.blender.org/blender/blender/issues/34665)).

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/texture_paint/introduction.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/sculpt_paint/texture_paint/introduction.html)
