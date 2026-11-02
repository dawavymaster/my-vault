---
title: "Move, Rotate, Scale"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/editing/mesh/transform/basic.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/transform/basic.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/transform/basic.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../../README.md) and [full license](../../../../../../LICENSE.txt).

# Move, Rotate, Scale

Section anchor. ^rst-8f4303f53852d0d1

**UI reference**
:Mode:      Edit Mode
:Tool:      **Toolbar → Move, Rotate, Scale**
:Menu:      **Mesh → Transform → Move, Rotate, Scale**
:Shortcut:  **G**, **R**, **S**
Move **G**, rotate **R**, or scale **S** the selected vertices, edges, or faces.
This can also be done using the [transform gizmos](../../../../../editors/3dview/display/gizmo.md).

**See also**
- [Manipulation in 3D Space](../../../../../scene_layout/object/editing/transform/introduction.md)
- [Transform Orientation](../../../../../editors/3dview/controls/orientation.md)
- [Transform Pivot Point](../../../../../editors/3dview/controls/pivot_point/index.md)

These transformations are affected by [Proportional Editing](../../../../../editors/3dview/controls/proportional_editing.md).

Pressing **G** twice will instead activate
[Vertex Slide](../../vertex/slide_vertices.md)
or [Edge Slide](../../edge/edge_slide.md) depending on the selection.

Reference anchor: `modeling-mesh-transform-panel`. ^rst-8bcd431f17e26cc2

## Transform Panel

Section anchor. ^rst-bb77507b0a2c12a5

**UI reference**
:Mode:      Edit Mode
:Panel:     **Sidebar region → Item → Transform**
This panel shows the properties of the selected vertex or edge.
If more than one item is selected, it shows the average of their properties instead.

**X/Y/Z**
The coordinates of the selected vertex. (When multiple vertices are selected, the label
says "Median," even though technically speaking the panel does *not* show the
[geometric median ](https://en.wikipedia.org/wiki/Geometric_median)
but the [geometric center ](https://en.wikipedia.org/wiki/Centroid).)
**Space**
Whether to show the coordinates in [Local Space](../../../../../glossary/index.md#^rst-7fc1a3e91438d2f2) or [Global Space](../../../../../glossary/index.md#^rst-95eb2486034cb780).

### Vertex Data

Section anchor. ^rst-7a97479234c3b9e0

Reference anchor: `modeling-vertex-bevel-weight`. ^rst-d0f6beab925441ff

**Bevel Weight**
Typically used with the [Bevel Modifier](../../../../modifiers/generate/bevel.md) (with *Affect* set to
*Vertices*). By default, this modifier applies the same bevel amount to all vertices,
but if its *Limit Method* is set to *Weight*, the Bevel Weight of each vertex serves as
a multiplier. This makes it possible to apply a smaller bevel, or no bevel at all,
to specific vertices.

Internally, the Bevel Weight is stored as an
[attribute](../../../../geometry_nodes/attributes_reference.md)
called `bevel_weight_vert`. This means it can also be read by the
[Named Attribute Node](../../../../geometry_nodes/geometry/read/named_attribute.md) in
[geometry nodes](../../../../geometry_nodes/introduction.md).

Reference anchor: `modeling-vertex-crease-subdivision`. ^rst-68df5031e9379cff

**Crease**
A higher Crease value makes the corner at the vertex appear sharper when using the
[Subdivision Surface Modifier](../../../../modifiers/generate/subdivision_surface.md).

Internally, the Crease value is stored as an attribute called `crease_vert`.

**Radius X/Y**
The radii for the [Skin Modifier](../../../../modifiers/generate/skin.md).
Only shown if the mesh has this modifier.

### Edge Data

Section anchor. ^rst-fd251b2355ffd969

When an edge is selected, the following options are available:

Reference anchor: `modeling-edges-bevel-weight`. ^rst-702ab421b2691316

**Bevel Weight**
Typically used with the [Bevel Modifier](../../../../modifiers/generate/bevel.md) (with *Affect* set to
*Edges*). See the vertex *Bevel Weight* above.

Internally, this property is stored as an attribute called `bevel_weight_edge`.
It can also be set using the [bpy.ops.transform.edge_bevelweight](../../edge/edge_data.md#^rst-5a879dd9d4dd3e2f) operator.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/transform/basic.rst#L95).

Reference anchor: `modeling-edges-crease-subdivision`. ^rst-13c9bfed8e7d1d3e

**Crease**
A higher Crease value makes the corner at the edge appear sharper when using the
[Subdivision Surface Modifier](../../../../modifiers/generate/subdivision_surface.md).

Internally, this property is stored as an attribute called `crease_edge`.
It can also be set using the [bpy.ops.transform.edge_crease](../../edge/edge_data.md#^rst-49314f9504b29740) operator.

---

[Reference library index](../../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/mesh/transform/basic.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/editing/mesh/transform/basic.html)
