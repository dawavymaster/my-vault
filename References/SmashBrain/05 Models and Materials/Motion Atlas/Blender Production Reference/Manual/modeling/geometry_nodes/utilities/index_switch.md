---
title: "Index Switch Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/utilities/index_switch.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/index_switch.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/index_switch.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Index Switch
Reference anchor: `bpy.types.GeometryNodeIndexSwitch`. ^rst-d86d394de08525a3

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/index_switch.rst#L3).

# Index Switch Node

Section anchor. ^rst-7acdcb6dce33262f

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeIndexSwitch.webp).
> Figure option: :align: right
> Figure option: :alt: Index Switch Node.
The *Index Switch* node outputs one of its inputs based on an integer *Index* value.
Only the selected input is evaluated, making this node useful for switching between
multiple data inputs efficiently.

**See also**
The [Menu Switch](menu_switch.md) node provides similar functionality,
but exposes the selection as a user-friendly menu rather than an index.

## Inputs

Section anchor. ^rst-d289e2f817e758e0

**Index**
Determines which of the following input sockets is passed through to the output.
The index is zero-based (i.e., the first input corresponds to index 0).

Each socket represents a possible input to select from.
The active input is determined by the *Index* value.

Additional input sockets can be added by either:
- Dragging a connection onto the empty socket at the bottom of the list.
- Clicking the [icon omitted: add] icon in the node header.

**Tip**
When the *Index* input is connected to a [Menu Switch](menu_switch.md) node
set to *Integer* *Type*, the corresponding menu labels will automatically be shown next to the index value.
This provides a clearer context for what each numeric index represents, making node networks more readable.

## Properties

Section anchor. ^rst-f99e1ea573546a0d

**Type**
Determines the type of the data that is handled by the node.

## Outputs

Section anchor. ^rst-2a97b16e1a7dd610

**Output**
Outputs the value from the input corresponding to the current *Index* value,
without any modification.
If the *Index* value is outside the range of available inputs, the output defaults
to the first input or a zero-equivalent value, depending on the data type.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/index_switch.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/utilities/index_switch.html)
