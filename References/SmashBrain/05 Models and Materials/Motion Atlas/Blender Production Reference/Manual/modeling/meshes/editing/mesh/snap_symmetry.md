---
title: "Snap to Symmetry"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/editing/mesh/snap_symmetry.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/snap_symmetry.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/snap_symmetry.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.mesh.symmetry_snap`. ^rst-0fd01dc66267959b

# Snap to Symmetry

Section anchor. ^rst-0e3247b44476c9c3

**UI reference**
:Mode:      Edit Mode
:Menu:      **Mesh → Snap to Symmetry**
The *Snap to Symmetry* operator gives perfect symmetry to a mesh that was only approximately
symmetrical before. Unlike [Symmetrize](symmetrize.md), which deletes
one half of the mesh and mirrors the other, *Snap to Symmetry* matches up pairs of vertices
based on their position, then repositions them.

This is useful after, for example, moving a few vertices while accidentally having
[Mesh Symmetry](../../tools/tool_settings.md#^rst-74290481f9ca7bb2) disabled.

## Options

Section anchor. ^rst-44d340da7e05782a

**Direction**
The axis and direction of the effect, in the object's [Local Space](../../../../glossary/index.md#^rst-7fc1a3e91438d2f2).
For example, *-X to +X* goes over vertices to the left of the
[object origin](../../../../scene_layout/object/origin.md) (negative X coordinate)
and matches them up with vertices on the right (positive X coordinate).
**Threshold**
The search radius for finding matching vertices.
**Factor**
When set to 1, both vertices in each matching pair receive the position of the vertex on the "from"
side of the *Direction*. When set to 0, both receive the position of the vertex on the "to" side.
Other values result in interpolation: with a value of 0.5, for example, both vertices are
moved to their averaged position.
**Center**
Move vertices that are near the symmetry plane so they're exactly on that plane (by setting their
coordinate for the *Direction* axis to zero).

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_snap-symmetry_before.png).
> Figure option: :width: 320px
Before Snap to Symmetry.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_mesh_snap-symmetry_after.png).
> Figure option: :width: 320px
After Snap to Symmetry.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/snap_symmetry.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/editing/mesh/snap_symmetry.html)
