---
title: "Introduction"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/uv/introduction.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/uv/introduction.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/uv/introduction.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

**Source index terms:** Editors; UV Editor
# Introduction

Section anchor. ^rst-c6786ff71aeb56f1

The UV Editor is used for editing UV maps, which describe how a 2D image should be mapped
onto a 3D object.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_uv_introduction_main.png).
UV Editor with a UV map and a test grid texture.

Image textures are typically needed when the desired look is hard to achieve with procedural textures,
or if the texture is not uniform. For example, a car would only have scratches in a few places where they make sense,
not in random places all over its body.

Blender offers a number of projections (Box, Sphere...) that automatically apply a 2D image to a 3D object,
but these tend to only work for simple meshes. For more complex ones, you need to create a UV map instead.
This is a flat area where each face of the 3D object is laid out on the 2D image, specifying which part of the
image it should be textured with. This gives you complete control over the mapping process.

The name "UV" refers to the axes of the map: U for horizontal, V for vertical. These letters were chosen to
avoid confusion with "X" and "Y", which refer to axes in 3D space instead.

## UVs Explained

Section anchor. ^rst-e6126d22536b5432

The best analogy to understand UV mapping is cutting up a cardboard box.
If you were to take a pair of scissors and cut along its edges,
you would be able to spread it out flat on a tabletop. As you are looking down at the table,
we could say that U is the left-right direction, and V is the up-down direction.

As a next step, you could put the spread-out box on top of a poster, cut the poster
to match its shape, glue the poster to the box, and finally reassemble the box.
You now have a 3D box textured with a 2D image.

A UV map thus describes how the mesh's faces are laid out on the texture.
You have complete freedom in how to do this: if you wanted to, you could cut each face loose
and position, rotate, scale, and even skew it on the texture independently of the others.
What's more, faces can overlap in the UV map, making them share the same part of the texture.

### Example

Section anchor. ^rst-50dd798809b1fa7e

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_uv_introduction_3d-uv-space.png).
> Figure option: :width: 620px
3D space (XYZ) versus UV space.

In the above image, a dome in 3D space is flattened into a disc in UV space.
Each 3D face is then textured with the part of the image it covers in the UV map.

The image also demonstrates a common problem in UV maps: distortion. Notice how,
even though the checkered squares in the 2D texture are all the same size,
they get different sizes when applied to the 3D dome (they're smaller at the base
than at the top). This is because the faces in the UV map have different relative
sizes than in 3D space, which is a result of the flattening process.

You'll typically want to minimize this distortion by manually guiding and tweaking
the flattening, using [seams](../../modeling/meshes/uv/unwrapping/seams.md) for example.
However, it's not always possible to eliminate it completely.

## Interface

Section anchor. ^rst-155b8214e96d4817

### Header

Section anchor. ^rst-83c420a05afa709c

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_uv_introduction_texturing-header.png).
UV Editor header.

The header contains several menus and options for working with UVs.

**Sync Selection**
Synchronizes the selection between the UV Editor and the 3D Viewport.
See [Sync Selection](selecting.md#^rst-6bbc1ecc6e73a915) for more details.

**Selection Mode**
The UV element type to select.
See [Selection Mode](selecting.md#^rst-f05506a6a39102d2) for more details.

**Sticky Selection Mode**
Which other vertices to select automatically.
See [Sticky Selection Mode](selecting.md#^rst-de300cbd39cbccf1) for more details.

**View**
Tools for controlling how the content is displayed in the editor.
See [Navigating](navigating.md).

**Select**
Tools for [selecting UVs](selecting.md).

**Image**
Tools for opening and manipulating images.
See [Editing Images](../image/editing.md).

**UV**
Contains tools for [Unwrapping Meshes](../../modeling/meshes/uv/unwrapping/introduction.md)
and [Editing UVs](../../modeling/meshes/uv/editing.md).

**Pivot **Period****
See [Transform Pivot Point](../3dview/controls/pivot_point/index.md).

**Snap **Shift-Tab****
See [Snapping](controls/snapping.md).

**Proportional Editing **O****
See [Proportional Editing](../3dview/controls/proportional_editing.md).

**Image**
A [data-block menu](../../interface/controls/templates/data_block.md#^rst-00f0f25bd9d2ab5a) used for selecting images.
When an image has been loaded or created in the UV Editor,
the [Image panel](../image/image_settings.md) appears in the Sidebar region.

**Image Pin**
When enabled the current image remains visible regardless of the object selection.
This switching only happens if the 3D Viewport is in Edit Mode or Texture Paint Mode.

This can be useful to enable when an image is used as a reference.

**[icon omitted: gizmo] (Show Gizmo)**
Lets you show/hide all gizmos using the toggle button, or specific gizmos using
the drop-down arrow.

**Navigate**
Enable/disable the gizmos used to pan or zoom the 2D viewport.
See [Navigation Gizmos](navigating.md#^rst-fb7a8c198abe1035) for more information.

**Show Overlays**
Lets you show/hide all overlays using the toggle button, or specific overlays
using the drop-down arrow. See [UV Overlays](overlays.md).

**Active UV Map Layer**
Select which UV map to use.

**Display Channels**
Select what color channels are displayed.

**:Color & Alpha:**
Enables transparency and shows a checkerboard behind the image.
**:Color:**
Displays the colored image, without alpha channel.
**:Alpha:**
Displays the alpha channel as a grayscale image. White areas are opaque, black areas are transparent.
**:Z-Buffer:**
Displays the depth from the camera, from Clip Start to Clip End,
as specified in the [Camera settings](../../render/cameras.md).
**:Red, Green, Blue:**
Single color channel visualized as a grayscale image.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/uv/introduction.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/uv/introduction.html)
