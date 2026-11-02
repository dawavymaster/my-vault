---
title: "Node-Based Tools"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/tools.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/tools.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/tools.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Tools
Reference anchor: `bpy.types.GeometryNodeTree`. ^rst-bb4d356e56f73c05

# Node-Based Tools

Section anchor. ^rst-52735080bee12cc7

Geometry [node groups](../../interface/controls/nodes/groups.md) can not just be applied to
an object using a modifier. It's also possible to turn them into tools that can be invoked
from the Blender menu.

You can create such tools in the [tool_context](tools.md#^rst-ae0e9531332d51a2), after which they appear in the
*Non-Assets* menu of the 3D Viewport. If you want to move them to a different menu,
reuse them in other blend-files, or share them with someone else, you need to turn
them into an asset as described below.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_tools.png).
> Figure option: :align: center
Node group tools integrated in the Curves menu.

Reference anchor: `tool_context`. ^rst-ae0e9531332d51a2

## Tool Context

Section anchor. ^rst-882fe2644b3fc2ca

Because tool node groups have different settings than modifier node groups, you need to change
the [bpy.types.SpaceNodeEditor.node_tree_sub_type](../../editors/geometry_node.md#^rst-80abe505270376c6) in the Geometry Node Editor's header
to *Tool* in order to edit them.

When this type is selected, the [data-block menu](../../interface/controls/templates/data_block.md#^rst-00f0f25bd9d2ab5a) in the editor's
header will only show the node groups that have the
[Tool Usage](../../interface/controls/nodes/groups.md#^rst-d6cec608e5cb4e77) enabled.

- If you create a new node group while in the *Tool* editor type, the *Tool* Usage will be
enabled automatically.
- If you want to convert an existing modifier node group, you need to manually enable the
*Tool* Usage in the Sidebar (and optionally disable the *Modifier* Usage) before switching
to the *Tool* editor type. Also make sure to set up the [modeling-geometry_nodes-tools_contexts](tools.md#^rst-57d81c5e985b2938).

**Note**
The [inspection](inspection.md)
features are not supported in the *Tool* context.

## Asset

Section anchor. ^rst-947971f023c84449

If you want to move a tool into a menu of your choice, reuse it in other blend-files,
or share it with other people, you need to turn it into an
[asset](../../files/asset_libraries/introduction.md). Simply right-click the node group name
in the Geometry Node Editor's header and choose *Mark as Asset*.

Once this is done, the node group will appear in the [Asset Browser](../../editors/asset_browser.md)'s
*Unassigned* [catalog](../../files/asset_libraries/catalogs.md). You can then move it into a catalog
named after a menu to make it appear at the end of that menu.

Finally, you can save the blend-file as an [asset bundle](../../editors/asset_browser.md#^rst-38179da9d5cbcc71) and copy it into
an asset library (described on linked page). From then on, the tool will be available in any
blend-file you work with. You can also share the asset bundle file with others.

## Tool Settings

Section anchor. ^rst-632bcbae86ae1150

If your tool requires any input from the user apart from the geometry to transform,
you can [add sockets](../../interface/controls/nodes/groups.md#^rst-3727601b9fc70a88) to the *Group Input* node.
These will be exposed in the [bpy.ops.screen.redo_last](../../interface/undo_redo.md#^rst-aef268894086f8e8) panel when running the tool.

Reference anchor: `modeling-geometry_nodes-tools_contexts`. ^rst-57d81c5e985b2938

## Supported Modes & Object Types

Section anchor. ^rst-eaec30af0471df56

Node groups must specify which modes and object types they support.
This can be configured using the popover menus in the header of the
[Geometry Node Editor](../../editors/geometry_node.md#^rst-0ea522feb0eca4da).

**Important**
For mesh objects, [shape keys](../../animation/shape_keys/introduction.md) are not supported.
They will be removed if you run a node tool on the object.

## Tool-specific Nodes

Section anchor. ^rst-03ab09bf3f1979a5

The following nodes are only supported in the *Tool* context:

- [3D Cursor Node](input/scene/3d_cursor.md)
- [Mouse Position Node](input/scene/mouse_position.md)
- [Viewport Transform Node](input/scene/viewport_transform.md)
- [Active Element Node](geometry/read/active_element.md)
- [Selection Node](geometry/read/selection.md)
- [Set Selection Node](geometry/write/set_selection.md)
- [Face Set Node](mesh/read/face_set.md)
- [Set Face Set Node](mesh/write/set_face_set.md)

**Note**
The [Self Object](input/scene/self_object.md)
node returns the Active object when inside a *Tool* node group.

## Non-supported Nodes

Section anchor. ^rst-f36f96776ab53a90

These nodes are only supported in the *Modifier* context:

- [Simulation Zone](simulation/simulation_zone.md)
- [Viewer Node](output/viewer.md)

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/tools.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/tools.html)
