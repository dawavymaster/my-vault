---
title: "Grid Fill"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/editing/face/grid_fill.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/face/grid_fill.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/face/grid_fill.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.mesh.fill_grid`. ^rst-3de6b72b14c309d2

# Grid Fill

Section anchor. ^rst-ec6ae8e78fdae19d

**UI reference**
:Mode:      Edit Mode
:Menu:      **Face → Grid Fill**
Generates a grid of quads. Two types of input are supported:

- If a (roughly) rectangular loop of edges is selected -- or just two opposing sides of such a loop --
it generates a grid inside those edges.
- If a (roughly) rectangular patch of faces is selected, it generates a grid replacing those faces.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_face_grid-fill_before.png).
> Figure option: :width: 320px
Input.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_editing_face_grid-fill_after.png).
> Figure option: :width: 320px
Grid Fill result.

The operator gives the best results if each pair of opposing sides has the same number of vertices.
However, this is not required.

## Options

Section anchor. ^rst-811271f58222e9f6

**Span**
The number of columns in the grid. (The number of rows is calculated automatically based on this.)
**Offset**
Determines which vertex is the first corner of the grid.
By default, this is the active vertex. Use this to rotate the grid layout.
**Simple Blending**
Use a simpler interpolation algorithm for generating grid geometry.
This method is better suited for flat surfaces or cases where preserving curvature gives undesirable results.

**Tip**
Blender may give an error such as "Loops are not connected by wire/boundary edges." The "loops" here
can be confusing as it is Blender terminology for "chains," not "closed loops." As such, this error
really means "The selected *edge chains* are not connected to each other; please create more edges
to form a closed loop."

**See also**
[Bridge Edge Loops](../edge/bridge_edge_loops.md)

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/face/grid_fill.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/editing/face/grid_fill.html)
