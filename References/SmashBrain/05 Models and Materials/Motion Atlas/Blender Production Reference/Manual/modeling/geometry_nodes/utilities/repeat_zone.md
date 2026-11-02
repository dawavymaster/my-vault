---
title: "Repeat Zone"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/utilities/repeat_zone.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/repeat_zone.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/repeat_zone.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Repeat
Reference anchor: `bpy.types.GeometryNodeRepeatInput`. ^rst-ccacf46cb66b6fa8

Reference anchor: `bpy.types.GeometryNodeRepeatOutput`. ^rst-4c5dcc5c2447fd6e

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/repeat_zone.rst#L4).

# Repeat Zone

Section anchor. ^rst-db9440975a79e6d1

A *Repeat Zone* executes a set of nodes multiple times.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_repeat-zone.png).
> Figure option: :align: center
The zone consists of an input node on the left, an output node on the right,
and an orange area in the middle for placing the nodes to repeat. When the zone executes
for the first time, it evaluates its inputs and forwards them to its inner nodes.
These inner nodes can then write to the output node for providing inputs to the next
iteration, and for providing the result of the zone after the last iteration.

The nodes inside the zone can also take inputs from nodes outside the zone -- these
inputs are then the same in every iteration. However, nodes inside the zone can't
send their outputs to nodes outside the zone.

## Inputs

Section anchor. ^rst-3c913407e636edd1

**Iterations**
Number of times to execute the zone. The *Iteration* socket gives the index of
the current iteration, starting from 0.

**Geometry**
Default geometry input. Further inputs can be added by connecting a node's output
to the zone's blank input, or by using the *Repeat Items* list in the node's
*Properties* panel.

The inputs can be renamed by clicking them with **Ctrl-LMB** in the zone
itself or in the *Repeat Items* list. The latter also accepts double clicking.

## Properties

Section anchor. ^rst-2dfeacc64da3dc7f

**UI reference**
:Menu: **Sidebar → Node → Properties**
**Repeat Items**
[ui-list-view](../../../interface/controls/templates/list_view.md#^rst-30b0b2b861105e66) for adding, removing, reordering, and renaming the inputs of the zone.

**Socket Type**
The [data type](../attributes_reference.md#^rst-633b14f2afe27db7) of the selected input.

**Inspection Index**
The number of the iteration to show in [socket inspection](../inspection.md#^rst-5de57634732f006c)
and in the [Viewer Node](../output/viewer.md).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/repeat_zone.rst#L59).

## Example

Section anchor. ^rst-f1fa2e31a387e610

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_repeat-zone_example.png).
> Figure option: :align: center
The above example generates a pyramid with a configurable number of levels.
Each iteration creates a cube, brings it into position, and
[joins](../geometry/join_geometry.md) it with the result of
the previous iteration.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/repeat_zone.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/utilities/repeat_zone.html)
