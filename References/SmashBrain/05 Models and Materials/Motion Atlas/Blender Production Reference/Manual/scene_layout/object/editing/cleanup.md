---
title: "Clean Up"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: scene_layout/object/editing/cleanup.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/cleanup.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/cleanup.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Clean Up

Section anchor. ^rst-b0fae409db5a0b97

## Clean Vertex Group Weights

Section anchor. ^rst-e5c1213361cc77e4

**UI reference**
:Mode:      Object Mode
:Menu:      **Object → Clean Up → Clean Vertex Group Weights**
Clean Vertex Group Weights unassigns vertices from
[Vertex Groups](../../../modeling/meshes/properties/vertex_groups/index.md)
whose weights are below the *Limit*. Removes weights below a given threshold.
This tool is useful for clearing your weight groups of very low (or zero) weights.

In the example shown, a cutoff value of 0.2 is used (see operator options below)
so all blue parts are cleaned out.

Note, the images use the *Show Zero weights* Active option
so that unreferenced Weights are shown in Black.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_weight-paint_editing_clean-example.png).
Clean example.

**Subset**
Restrict the tool to a subset.
See above [The Subset Option](../../../sculpt_paint/weight_paint/editing.md#^rst-8b66b3d1b815ba43) for how subsets are defined.
**Limit**
This is the minimum weight value that will be kept in the group.
Weights below this value will be removed from the group.
**Keep Single**
Ensure that the *Clean Vertex Group Weights* tool will not create completely unreferenced vertices
(which are vertices that are not assigned to any vertex group), so each vertex will
keep at least one weight, even if it is below the limit value!

## Limit Total Vertex Groups

Section anchor. ^rst-e49be843fee1af6c

**UI reference**
:Mode:      Object Mode
:Menu:      **Object → Clean Up → Limit Total Vertex Groups**
Reduce the number of weight groups per vertex to the specified Limit.
The tool removes lowest weights first until the limit is reached.

**Hint**
The tool can only work reasonably when more than one weight group is selected.

**Subset**
Restrict the tool to a subset.
See above [The Subset Option](../../../sculpt_paint/weight_paint/editing.md#^rst-8b66b3d1b815ba43) for how subsets are defined.
**Limit**
Maximum number of weights allowed on each vertex.

Reference anchor: `bpy.ops.object.material_slot_remove_unused`. ^rst-80a2f2038ba9c8f4

## Remove Unused Material Slots

Section anchor. ^rst-3161826072bf3c59

**UI reference**
:Mode:      Object Mode
:Menu:      **Object → Clean Up → Remove Unused Material Slots**
Removes unused [material slots](../../../render/materials/assignment.md#^rst-4e7d3faf2c55032c).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/cleanup.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/scene_layout/object/editing/cleanup.html)
