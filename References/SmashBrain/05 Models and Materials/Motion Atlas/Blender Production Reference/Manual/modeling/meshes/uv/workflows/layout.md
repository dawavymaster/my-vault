---
title: "Layout Workflow"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/uv/workflows/layout.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/uv/workflows/layout.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/uv/workflows/layout.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

# Layout Workflow

Section anchor. ^rst-c04610e102e77898

This page contains various unwrapping tips.

## Unwrapping in Multiple Steps

Section anchor. ^rst-d5d5f25a18d46ae2

If you unwrap an entire mesh in one go, the resulting UV map may look rather messy.
In the example below, the ear and facial features are squashed and the neck is stretched
out way too far:

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_uv_workflows_layout_combining-uv-maps-1.png).
Bad unwrap, note ear and neck.

While you could of course start fixing this UV map by hand, it's probably a better
idea to drop it and unwrap the mesh differently. We'll divide it into pieces,
unwrapping each one separately with the most suitable projection.

We start by selecting just the head -- excluding the eyes, ears, and neck --
and unwrapping it using [bpy.ops.uv.sphere_project](../../editing/uv.md#^rst-3f36a4647149b3b8):

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_uv_workflows_layout_combining-uv-maps-2.png).
Unwrapping just the head.

Next, select the ear, align the 3D Viewport view to look straight at it,
and unwrap it using [bpy.ops.uv.project_from_view](../../editing/uv.md#^rst-094504c50bb781e4).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_uv_workflows_layout_combining-uv-maps-3.png).
Unwrapping the ear.

The UV Editor only shows the ear at this point, but don't worry: the UV coordinates
for the head are still there, just hidden. To make them visible again, either
select the head in the 3D Viewport again or enable
[bpy.types.ToolSettings.use_uv_select_sync](../../../../editors/uv/selecting.md#^rst-6bbc1ecc6e73a915) in the UV Editor.

Next, you can unwrap the neck using [bpy.ops.uv.cylinder_project](../../editing/uv.md#^rst-24a6049ea4328f09).

**Hint**
Instead of selecting and unwrapping each piece individually, you can also
use [Seams](../unwrapping/seams.md) to mark cutting lines
around the ear and neck, then run a single [bpy.ops.uv.unwrap](../../editing/uv.md#^rst-096a8fb178231215)
to map all three parts in one go.

Once everything is unwrapped, you can select the whole mesh in the 3D Viewport to
see the full UV map. Most likely, the different UV parts or "islands" will be
overlapping; you can fix this in the following ways:

- For each island, select a vertex and press **Ctrl-L** to select all the vertices
it's connected (Linked) to. You can also hover over the vertex and press **L**,
or simply set the [bpy.ops.uv.select_mode](../../../../editors/uv/selecting.md#^rst-ac8cd3c3fbadc610) to *Island*.
Once the island is selected, scale it down and move it to a place where it no
longer overlaps the others.
- Alternatively, you can simply click [bpy.ops.uv.pack_islands](../editing.md#^rst-8620d4b2aca9e97c) in the menu
to have Blender lay out the islands automatically.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_uv_workflows_layout_combining-uv-maps-4.png).
UV maps arranged together and stitched.

As a final step, you can align the islands to each other by moving and scaling,
then connect them using [bpy.ops.uv.weld](../editing.md#^rst-91b73a011584cf51) -- or better yet, [bpy.ops.uv.stitch](../editing.md#^rst-5a3ea0de0a38a07f).

## Refining the Layout

Section anchor. ^rst-85d91d2947f15467

After using the unwrapping tools, you may want to manually tweak the UV map,
for example scaling up an area so it receives more pixels of the texture
and can thus be more detailed. You can also use [bpy.ops.uv.minimize_stretch](../editing.md#^rst-ccc0d924ba896a4b)
if the UV map is too warped compared to the 3D mesh.

## Multiple UV Maps

Section anchor. ^rst-8b12d10481761324

A mesh can have more than one UV map, where each map can assign different UV coordinates
to the same 3D vertex. This is useful if, say, you need one UV map for textures and another
for storing [prebaked lighting](../../editing/uv.md#^rst-2161b2f4a3f9dc17).

You can add and remove UV maps in the [UV Maps panel](../uv_texture_spaces.md#^rst-0192a80ca8874779).

## Transferring UV Maps

Section anchor. ^rst-d90858aa5467421c

You can copy a UV map from one mesh to another in several ways. If the meshes have
the exact same topology and only differ in vertex positions, you can use
[bpy.ops.object.join_uvs](../../../../scene_layout/object/editing/link_transfer/link_data.md#^rst-14e3872039711397). If they have (approximately) the same surface
but different topology, you can instead use
[Transfer Mesh Data](../../../../scene_layout/object/editing/link_transfer/transfer_mesh_data.md).

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/uv/workflows/layout.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/uv/workflows/layout.html)
