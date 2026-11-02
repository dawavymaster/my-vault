---
title: "Symmetry"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: sculpt_paint/weight_paint/tool_settings/symmetry.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/weight_paint/tool_settings/symmetry.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/weight_paint/tool_settings/symmetry.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Symmetry

Section anchor. ^rst-fb580c2d24594b09

**UI reference**
:Mode:      Vertex Paint Mode
:Tool:      **Toolbar → Tool → Symmetry**
Reference anchor: `bpy.types.Mesh.use_mirror_vertex_groups`. ^rst-d4bd286d78d16d93

**Mirror Vertex Groups**
Use this option for mirrored painting on groups that have symmetrical names,
like with suffix ".R"/ ".L" or "_R" / "_L". If a group has no mirrored counterpart,
it will paint symmetrically on the active group itself.
You can read more about the naming convention in
[Editing Armatures: Naming conventions](../../../animation/armatures/bones/editing/naming.md#^rst-42b7e2b2dcd06d0c).
The conventions for armatures/bones apply here as well.

**Mirror X, Y, Z**
Mirror the brush strokes across the selected local axes.
Note that if you want to alter the directions the axes point in,
you must rotate the model in Edit Mode and not in Object Mode.

**Radial X, Y, Z**
These settings allow for radial symmetry in the desired axes.
The number determines how many times the stroke will be repeated
within 360 degrees around the central axes.

**Topology Mirror**
Use topology-based mirroring, for when both sides of a mesh have matching mirrored topology.
See [here](../../../modeling/meshes/tools/tool_settings.md#^rst-7e87f9a7ee58dfcd) for more information.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/weight_paint/tool_settings/symmetry.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/sculpt_paint/weight_paint/tool_settings/symmetry.html)
