---
title: "Inspection"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/inspection.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/inspection.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/inspection.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Inspection
# Inspection

Section anchor. ^rst-3dfb094d5fe7204f

Inspecting intermediate values in a geometry node tree is useful while
building/understanding one or when trying to figure out why something is not working.
Blender provides multiple tools to understand how a node tree is working
or why it is not working.

**Note**
Generally, the inspection tools display data from the last time the node tree has been evaluated.
If it has not been evaluated, no information is available.

Reference anchor: `socket-inspection`. ^rst-5de57634732f006c

## Socket Inspection

Section anchor. ^rst-b6e4fa7682a6f723

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_inspection_socket-inspection.png).
> Figure option: :align: center
Socket Inspection.

Socket inspection shows information about the value in a socket during the last evaluation.
For primitive data types such as integers, vectors, and strings the actual value is shown.
For geometry sockets only some data about the geometry is stored, including the set of
data types the geometry contains, and a count of their elements.

Socket values are only logged from when the node tree was executed, so a node must be
connected to the *Group Output* to have a value for inspection. Values are not logged during
rendering, to improve performance.

Reference anchor: `geometry-nodes-attribute-search`. ^rst-686edb0049fa3b37

## Attribute Search

Section anchor. ^rst-bac24a7ccaccb7fd

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_attribute-reference_search.png).
> Figure option: :align: center
Attribute Search.

The attribute search is shown when clicking on an attribute input in the modifier.
It contains a list of all the attributes that were available at that point in
the modifier or node execution.

## Viewer Node

Section anchor. ^rst-049ba695ccd9800e

The Viewer node is used to display intermediate geometry in the [Spreadsheet Editor](../../editors/spreadsheet.md)
and the Viewport. For more information see [Viewer Node](output/viewer.md).

## Node Warnings

Section anchor. ^rst-b1b5da1bac2ce2f3

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_inspection_node-warning.png).
> Figure option: :align: center
Node Warning.

When the inputs to a node are invalid, it displays a warning in the title.
Hovering over the warning icon shows the error message. These warnings are only
generated when the node is executed, so a node must be connected to the *Group Output*
to have a warning.

Reference anchor: `modeling-geometry_nodes-inspection-timings`. ^rst-cefba8f3f44043e5

## Node Timings Overlay

Section anchor. ^rst-e8db4f5d03b0394b

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_inspection_node-timings.png).
> Figure option: :align: center
The node timings overlay.

Node timings show how long a node took to execute the last time the node group was evaluated.
They can be turned on in the overlays popover on the top right of the node editor.
When a node group is used in multiple places, the timings depend on the context of
the node editor, which is displayed in the path on the top left.

Frame nodes display the total time from all of the contained nodes
and the *Group Output* node displays the total time for the entire node group.

The displayed timings should only be considered an approximation, since they can
also take into account actions like copying or deleting a geometry input that aren't
part of the node's operation. Also, when a node uses multiple CPU cores, the evaluation
system might work on other nodes at the same time. It's also important to remember
that [field nodes](fields.md#^rst-904087017321c736) generally don't do work by themselves,
so their execution time is only added to the data-flow nodes they are connected to.

Reference anchor: `bpy.types.SpaceNodeOverlay.show_named_attributes`. ^rst-00330a932901a861

## Named Attributes Overlay

Section anchor. ^rst-ea84f37c7689dac5

The "Named Attributes" overlay allows displaying when a custom named attribute is used
by a node or a node group. Named attributes can be used by the
[Capture Attribute Node](attribute/capture_attribute.md), the
[Named Attribute Node](geometry/read/named_attribute.md), and the
[Remove Named Attribute Node](attribute/remove_named_attribute.md),
and can be written to, read, or removed.

Using named attributes (as opposed to [anonymous-attributes](attributes_reference.md#^rst-608b0d6fbba84fee)) can be problematic
when the original geometry already has attributes with the specified names. In that case
a geometry node group might mistakenly overwrite some essential data. The overlay helps
to make detecting that situation easy.

The same data is also available in the [modifiers-geometry-nodes-named-attributes](../modifiers/geometry_nodes.md#^rst-4e26666bde0f2ad5) panel
in the modifier's UI.

## Geometry Randomization

Section anchor. ^rst-211b17035c639034

Many nodes don't guarantee the order of elements in which they output things. For example, the order of edges coming
out of the **Triangulate** node is deterministic but not well defined. The order may change between Blender versions.
Therefore, if node setups depend on a specific order, they may break when the Blender implementation changes. Changing
the order can often be necessary in order to fix bugs or improve performance.

"Geometry randomization" can be temporarily enabled to see if a blend-file depends on the indices in unstable ways.
When enabled, various internal algorithms shuffle the result geometry elements so that any dependence on it would not
work anymore. When building setups that are supposed to last a long time, it is recommended to check if they still
work with randomization enabled.

To enable it, first enable **Developer Extras** in the [preferences](../../editors/preferences/interface.md).
Then [search](../../interface/operators.md#^rst-f6bd213212351fe0) for **Set Geometry Randomization**.
The popup allows enabling and disabling the randomization.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/inspection.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/inspection.html)
