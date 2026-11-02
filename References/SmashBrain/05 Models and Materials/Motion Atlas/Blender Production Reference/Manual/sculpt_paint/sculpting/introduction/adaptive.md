---
title: "Adaptive Resolution"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: sculpt_paint/sculpting/introduction/adaptive.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/introduction/adaptive.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/introduction/adaptive.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Adaptive Resolution

Section anchor. ^rst-7431e788bb7a0202

In order for sculpting to give accurate and predictable results, Blender needs enough geometry.
Instead of starting out with a highly subdivided mesh, add geometry dynamically
by using either of the following adaptive sculpting methods.

## Voxel Remesher

Section anchor. ^rst-9ca217f372e01fd4

"Voxel remeshing" rebuilds the geometry with a perfectly even distributed topology.
Depending on the set voxel size, this will lead to a lower or higher resolution.

This technique is especially useful to block out the initial shape of an object.
It also has the advantage of removing any overlapping geometry and creating a manifold volume as a result.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_sculpt_voxel_merge.png).
Any currently used mask, face sets and color attributes will be re-projected on the remeshed result.
Reaching high vertex counts should still be achievable with this technique, depending on the used hardware.

**Note**
This technique will not work on objects that do not have an enclosed volume.
Make sure to fill any holes in the mesh before remeshing.
Or avoid any holes in the mesh/volume that are larger than the defined voxel size.

**Tip**
If in doubt, you can fill all holes in edit mode or by using the
[Mask Slice and Fill Holes](../editing/mask.md#^rst-6ee06b92a6ee4dc8)
operation to fill all holes in the mesh. If nothing is masked, it only fills any holes.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/introduction/adaptive.rst#L37).

To more easily access this feature, use the shortcuts **R** to define the resolution,
and **Ctrl-R** to execute the remeshing.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_sculpt_voxel_grid.png).
**See also**
More information at [Remesh](../tool_settings/remesh.md).

Reference anchor: `dyntopo_introduction`. ^rst-ae8086cd90aef38a

## Dyntopo

Section anchor. ^rst-b952654e468dc54c

Dynamic topology (aka Dyntopo) is a dynamic tessellation
sculpting method that automatically adds and removes topology under the brush.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_sculpt_dyntopo_example.png).
Unlike the Voxel Remesher, this makes it possible to sculpt complex shapes
without thinking about the resolution or topology.
It also allows to define a different resolution wherever necessary.
Much more complex base mesh sculpting is especially useful with this technique.

The disadvantages of this technique are a slower performance and limited support for some sculpt mode features.
Custom attributes like Color Attributes, UV Maps and Face Sets are also lost or corrupted when using Dyntopo.

This feature shares the same shortcuts with voxel remeshing when enabled.
Use **R** to define the resolution and **Ctrl-R** to flood fill the resolution (if Constant Detail is used).

**Note**
Because Dyntopo and the Voxel Remesher are mutually exclusive and cannot be used at the same time,
both use the same shortcut to define the remeshing resolution.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_sculpt_dyntopo_detail.png).
Brushes like [Density](../brushes/simplify.md),
[Snake Hook](../brushes/snake_hook.md)
and [Clay Strips](../brushes/clay_strips.md) work especially well with this feature.

**See also**
More information at [Dyntopo](../tool_settings/dyntopo.md).

## Multiresolution

Section anchor. ^rst-718ccf73853b8487

The Multiresolution Modifier can be used for subdivision based sculpting.
This means the object will be subdivided, similar to the
[Subdivision Surface Modifier](../../../modeling/modifiers/generate/subdivision_surface.md),
only that the subdivisions can be freely sculpted for very high resolution detailing.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_sculpt_multires_example.png).
**Note**
For this technique it is highly recommended to use on a clean topology base mesh.
This means the base mesh should be only made of quads
and avoid non-manifold faces, as well as poles with two connected edges.
More information at [bpy.ops.object.quadriflow_remesh](../../../modeling/meshes/retopology.md#^rst-fe048f0105ec06b4) Remeshing for an automatic retopology method.

This technique has the advantage of sculpting with multiple resolutions,
meaning you have the ability to sculpt on any level of subdivision.
This allows to add a much higher resolution of details for rendering and sculpting,
while displaying lower resolutions for better viewport performance.
It also allows sculpting on lower resolutions any time for broader changes.

As an example, you can sculpt general proportions in subdivision level 1,
add high resolution details in level 4 and switch back to subdivision 1 to correct the shape further.

The disadvantages are that you may end up with some mesh distortions
because the topology is not dynamic like voxel remeshing and dyntopo.
The topology should also not be changed once already subdivided,
since any edits to the base mesh will result in corrupted subdivision details.

**Tip**
Pay attention to the topology that you sculpt and how much it gets stretched.
If more resolution is needed you can always subdivide another time,
but there will be worse performance and slower level switching once more than 5 subdivisions are used.
Alternatively use the [Slide Relax](../brushes/slide_relax.md)
brush to slide topology to where it is needed.

Additional brushes like the [Multires Eraser](../brushes/multires_displacement_eraser.md) and
[Multires Smear](../brushes/multires_displacement_smear.md) are recommended for adjustments.

Here are general shortcuts to use the feature.

- Step up one multires level **Alt-2**
- Step down one multires level **Alt-1**
- Set multires level / Create multires modifier **Ctrl-0** to **Ctrl-5**

**See also**
More information at [Multiresolution Modifier](../../../modeling/modifiers/generate/multiresolution.md).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/introduction/adaptive.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/sculpt_paint/sculpting/introduction/adaptive.html)
