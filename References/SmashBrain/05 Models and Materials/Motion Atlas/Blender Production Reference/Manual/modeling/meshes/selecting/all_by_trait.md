---
title: "Select All by Trait"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/selecting/all_by_trait.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/selecting/all_by_trait.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/selecting/all_by_trait.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Select All by Trait

Section anchor. ^rst-82d62eabf5a8a0f1

Reference anchor: `bpy.ops.mesh.select_non_manifold`. ^rst-24c74b9735570b20

## Non Manifold

Section anchor. ^rst-e755c28dffbdd6e4

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → Select All by Trait → Non Manifold**
Selects the [Non-manifold](../../../glossary/index.md#^rst-7e4ad345ea173bd9) geometry of a mesh.
This entry is only available in the *Vertex* and *Edge*
[selection modes](introduction.md#^rst-62d87789d63347fb).

### Options

Section anchor. ^rst-44d340da7e05782a

**Extend**
Adds to the current selection instead of replacing it.
**Wire**
Selects edges that do not belong to any face.
**Boundaries**
Selects edges at boundaries and holes.
**Multiple Faces**
Selects edges that belong to three or more faces.
**Non Contiguous**
Selects edges that belong to exactly two faces with opposite normals.
**Vertices**
Selects vertices that are isolated, belong to an edge that's a *Wire*
or has *Multiple Faces*, or are the only vertex connecting two faces.

Reference anchor: `bpy.ops.mesh.select_loose`. ^rst-9701c169288ce14e

## Loose Geometry

Section anchor. ^rst-aed7185df1d89022

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → Select All by Trait → Loose Geometry**
Depending on the [selection mode](introduction.md#^rst-62d87789d63347fb),
this operator selects vertices that are not part of any edge, edges that are not
part of any face, or faces that do not share an edge with any other face.

Reference anchor: `bpy.ops.mesh.select_interior_faces`. ^rst-1ecf96e8924114de

## Interior Faces

Section anchor. ^rst-8cda21723ac63740

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → Select All by Trait → Interior Faces**
Selects faces that may have been accidentally created inside the mesh instead of
on the mesh's surface. Specifically, it selects faces with "abnormal" neighbors
(multiple neighbors connected to the same edge), as well as any "normal" neighbors
of those faces.

Reference anchor: `bpy.ops.mesh.select_face_by_sides`. ^rst-9a4d9b91d98a431d

## Faces by Sides

Section anchor. ^rst-0b42b08e30275412

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → Select All by Trait → Faces by Sides**
Selects all faces that have a certain number of edges.
The number can be specified in the [bpy.ops.screen.redo_last](../../../interface/undo_redo.md#^rst-aef268894086f8e8) panel.

Reference anchor: `bpy.ops.mesh.select_by_pole_count`. ^rst-87ecefc4cf546da9

## Poles by Count

Section anchor. ^rst-f3c5149eda32bfc8

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → Select All by Trait → Poles by Count**
Finds vertices that are a [Pole](../../../glossary/index.md#^rst-bcc0477a2d5fcc46), namely vertices that are connected to an irregular
number of edges. Then, selects either those poles (in vertex selection mode) or the
edges/faces connected to them (in edge/face selection mode).

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_face_select_by_pole_count_before.webp).
Before selecting poles.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_face_select_by_pole_count_after.webp).
After selecting poles.

### Options

Section anchor. ^rst-c1f8df9dc1e7c690

**Pole Count**
Specifies the number of edges a vertex must (not) have to be considered a pole.

**Type**
Defines the comparison method for determining poles:

- :Less Than: Find vertices that have fewer edges than *Pole Count*.
- :Equal To: Find vertices that have exactly *Pole Count* edges.
- :Greater Than: Find vertices that have more edges than *Pole Count*.
- :Not Equal To: Find vertices that have more or fewer edges than *Pole Count*.

**Extend**
Adds to the existing selection rather than replacing it.

**Exclude Non Manifold**
Skips poles that are part of [Non-manifold](../../../glossary/index.md#^rst-7e4ad345ea173bd9) geometry.

**Hint**
Poles can cause ugly pinching when using the [Subdivision Surface Modifier](../../modifiers/generate/subdivision_surface.md),
so this operator is useful for finding them.

Reference anchor: `bpy.ops.mesh.select_ungrouped`. ^rst-72ac54b347f65595

## Ungrouped Vertices

Section anchor. ^rst-b0834fc3f76c8217

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → Select All by Trait → Ungrouped Vertices**
Selects all vertices that are not part of any
[vertex group](../properties/vertex_groups/introduction.md).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/selecting/all_by_trait.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/selecting/all_by_trait.html)
