---
title: "Extrude"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/editing/mesh/extrude.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/extrude.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/extrude.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

# Extrude

Section anchor. ^rst-c061d0347478dad7

**UI reference**
:Mode:      Edit Mode
:Menu:      **Mesh → Extrude**
:Shortcut:  **Alt-E**
The available operators in this menu depend on the current selection.
Many of them are also available in the [Vertex](../vertex/index.md),
[Edge](../edge/index.md), and [Face](../face/index.md) menus.

## Extrude Faces

Section anchor. ^rst-03f7db0d7ea54f16

Available when at least one face is selected.

See [Extrude Faces](../face/extrude_faces.md).

## Extrude Faces Along Normals

Section anchor. ^rst-9e3cf16a2a21d275

Available when at least one face is selected.

See [Extrude Faces Along Normals](../face/extrude_faces_normal.md).

## Extrude Individual Faces

Section anchor. ^rst-03bb7d984f025273

Available when at least one face is selected.

See [Extrude Individual Faces](../face/extrude_individual_faces.md).

## Extrude Manifold

Section anchor. ^rst-58ed48d9026d266f

Available when at least one face is selected.

See [Extrude Manifold](../../tools/extrude_manifold.md).

## Extrude Edges

Section anchor. ^rst-42d4fa8e90bb8654

Available when at least one edge is selected.

See [Extrude Edges](../edge/extrude_edges.md).

## Extrude Vertices

Section anchor. ^rst-4c8c3b241e293c32

Available when at least one vertex is selected.

See [Extrude Vertices](../vertex/extrude_vertices.md).

Reference anchor: `bpy.ops.mesh.extrude_repeat`. ^rst-8e664fa49afbb610

## Extrude Repeat

Section anchor. ^rst-591bbb44d4bb73dc

**UI reference**
:Mode:      Edit Mode
:Menu:      **Mesh → Extrude → Extrude Repeat**
Repeatedly extrudes the selection along the current viewing direction, away from the
current viewpoint. Works best when using a [top or side view](../../../../editors/3dview/navigate/viewpoint.md)
or a custom viewing direction with [orthographic projection](../../../../editors/3dview/navigate/projections.md).

**Steps**
Number of extrusions.
**Offset X, Y, Z**
Distance between each extrusion.
**Scale Offset**
Multiplication factor for the *Offset*.

## Spin

Section anchor. ^rst-86202962c0c421d5

See [Spin](../../tools/spin.md).

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/extrude.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/editing/mesh/extrude.html)
