---
title: "Shading"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: scene_layout/object/editing/shading.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/shading.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/shading.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Shading

Section anchor. ^rst-a36586623cc13ff0

Reference anchor: `bpy.ops.object.shade_smooth`. ^rst-00db34d9826fe1c6

## Shade Smooth

Section anchor. ^rst-6003098fd23c61e0

**UI reference**
:Mode:      Object Mode
:Menu:      **Object → Shade Smooth**
Sets an entire object as smooth or faceted.
This forces the assignment of the "smoothing" attribute to each face in the mesh,
including when you add or delete geometry.

This operator will also remove any [Smooth By Angle Modifiers](../../../modeling/modifiers/normals/smooth_by_angle.md).

Notice that the outline of the object is still strongly faceted.
Activating the smoothing features does not actually modify the object's geometry;
it changes the way the shading is calculated across the surfaces (normals will be interpolated),
giving the illusion of a smooth surface.

Using [bpy.ops.object.shade_flat](shading.md#^rst-4307767059abc85e) will revert the shading back (normals will be constant)
to that shown in the first image below.

**Table: Example mesh flat (left) and smooth-shaded (right). — structured rows**
**Row 1**
**Column 1:**
[Sample blend-file ](https://archive.blender.org/wiki/2015/index.php/File:25-manual-meshsmooth-example.blend).

**Row 2**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/scene-layout_object_editing_shading_example-flat.png).
> Figure option: :width: 200px
**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/scene-layout_object_editing_shading_example-smooth.png).
> Figure option: :width: 200px
**Keep Sharp Edges**
Do not clear [Sharp](../../../modeling/meshes/editing/edge/edge_data.md#^rst-c489de310315e868) edges (which are redundant with objects shaded as flat).
This option is useful to not destroy data in case you want to revert changes later.

Reference anchor: `bpy.ops.object.shade_auto_smooth`. ^rst-82ff2780319b5ab1

## Shade Auto Smooth

Section anchor. ^rst-a0845fc3cbb7f003

**UI reference**
:Mode:      Object Mode
:Menu:      **Object → Shade Auto Smooth**
Adds a [Smooth By Angle Modifier](../../../modeling/modifiers/normals/smooth_by_angle.md) to automatically set
the sharpness of mesh edges based on the angle between the neighboring faces.
Note, the modifier will be [pinned](../../../modeling/modifiers/introduction.md#^rst-9183a3ba0d48ddfd) to be the last modifier.

**Auto Smooth**
If disabled, any [Smooth By Angle Modifiers](../../../modeling/modifiers/normals/smooth_by_angle.md) are removed.
**Angle**
Maximum angle between face normals that will be considered as smooth.

Reference anchor: `bpy.ops.object.shade_flat`. ^rst-4307767059abc85e

## Shade Flat

Section anchor. ^rst-0d31df1ba889bb14

**UI reference**
:Mode:      Object Mode
:Menu:      **Object → Shade Flat**
Signify the object to render and display faces uniformly,
using the [Face Normal's](../../../modeling/meshes/structure.md#^rst-fb1b94549a36d557) direction.
This is usually desirable for objects with flat surfaces.

This operator will also remove any [Smooth By Angle Modifiers](../../../modeling/modifiers/normals/smooth_by_angle.md)

**Keep Sharp Edges**
Do not clear [Sharp](../../../modeling/meshes/editing/edge/edge_data.md#^rst-c489de310315e868) edges (which are redundant with objects shaded as flat).
This option is useful to not destroy data in case you want to revert changes later.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/shading.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/scene_layout/object/editing/shading.html)
