---
title: "Node Editors"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: interface/controls/nodes/node_editors.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/node_editors.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/node_editors.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.SpaceNodeEditor`. ^rst-82662c2a18be60aa

# Node Editors

Section anchor. ^rst-c1bfb2e68af6aa2f

## Header

Section anchor. ^rst-39924aa683b54491

The *Header* contains various menus, buttons and options, partially based on the current node tree type.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_controls_nodes_introduction_header.png).
Common node editor header options.

**View**
This menu changes your view of the editor.
**Select**
This menu allows you to select a node or groups of nodes.
**Add**
This menu allows you to add nodes.
**Node**
This menu allows you to do things with selected nodes.

Reference anchor: `bpy.types.SpaceNodeEditor.pin`. ^rst-6226c39fdaae81eb

**[icon omitted: pinned] Pinned**
When enabled, the editor always displays the currently selected node tree,
regardless of changes in the active object or scene.
This allows you to edit a material, texture, or compositor node tree independently
of what is selected in the 3D Viewport or which scene is active.
Useful when working across multiple objects or scenes but wanting to keep the editor
focused on one specific node tree.
**Parent Node Tree**
Leaves the current [node group](groups.md) and returns to the parent node group/tree.
**Snapping**
Change options for snapping node positions to achieve a cleaner node tree layout.
See [Arranging Nodes](arranging.md).

Reference anchor: `bpy.types.SpaceNodeOverlay.show_overlays`. ^rst-e6a47c8a69656ed5

## Overlays

Section anchor. ^rst-553f543c143fc1e4

Overlays are information that is displayed on top of the nodes and node trees.
There is a toggle to show or hide all overlays for the node editor next to the overlay popover.

Reference anchor: `bpy.types.SpaceNodeOverlay.show_wire_color`. ^rst-08f7295077986c81

**Wire Colors**
Color node links based on their connected sockets.

Reference anchor: `bpy.types.SpaceNodeOverlay.show_reroute_auto_labels`. ^rst-850824dd8294e512

**Reroute Auto Labels**
Label [Reroute Nodes](types/layout/reroute.md)
based on the label of connected reroute nodes.

Reference anchor: `bpy.types.SpaceNodeOverlay.show_context_path`. ^rst-886ffaccfe33eba2

**Context Path**
Display breadcrumbs in the upper left corner indicating the hierarchy location
of the node tree/group that's currently being displayed.

Reference anchor: `bpy.types.SpaceNodeEditor.show_annotation`. ^rst-6439092f3c3cf706

**Annotations**
Displays [Annotations](../../annotate_tool.md) in the preview region.

Reference anchor: `bpy.types.SpaceNodeOverlay.show_previews`. ^rst-98922d256e8dd1c5

**Previews**
Display each node's [interface-nodes-parts-preview](parts.md#^rst-e3eaef097648b4a2) if the node's preview is also toggled.

Reference anchor: `bpy.types.SpaceNodeOverlay.show_timing`. ^rst-d16a15eae421148d

**Timings**
Display each node's last execution time.
This option is only available for compositing and geometry nodes.

In the context of geometry nodes, see [modeling-geometry_nodes-inspection-timings](../../../modeling/geometry_nodes/inspection.md#^rst-cefba8f3f44043e5).

Reference anchor: `bpy.types.SpaceNodeOverlay.show_render_size`. ^rst-92ee607efac59986

**Render Region**
Displays a border showing the final render region defined in the scene.
Space outside the render region appear shaded for reference.

Reference anchor: `bpy.types.SpaceNodeOverlay.passepartout_alpha`. ^rst-8d1a54d2dab266de

**Passepartout Alpha**
Controls the opacity of the shaded area outside the render region.
Higher values darken the outside area more, making the render region stand out.

## Toolbar

Section anchor. ^rst-30b154368e1c2d91

The *Toolbar* contains a set of tools that can be used in the node editor.

**[Select](../../selecting.md#^rst-c4f89ae9f1d6befc)**
Select or move nodes and links.

**[Select Box](../../selecting.md#^rst-f42d4cf6d347da01)**
Select nodes or links by dragging a box around them.

**[Select Circle](../../selecting.md#^rst-d9e1d5be3d69e6f7)**
Select nodes or links by clicking or dragging with a circular brush.

**[Select Lasso](../../selecting.md#^rst-068bcebe14fcaa6f)**
Select nodes or links by drawing a free-form lasso.

**[Annotate](../../annotate_tool.md#^rst-2f717fd91341f86a)**
Draw free-hand annotation.

**[Annotate Line](../../annotate_tool.md#^rst-bd3802186903537a)**
Draw straight line annotation.
**[Annotate Polygon](../../annotate_tool.md#^rst-2dbbee2d5e1d7a01)**
Draw a polygon annotation.
**[Annotate Eraser](../../annotate_tool.md#^rst-29a41536d62d255a)**
Erase previous drawn annotations.

**Link Cuts**
Delete connections between nodes by drawing a line across the links.
See [bpy.ops.node.links_cut](editing.md#^rst-9949e1db5cbae039) for more information.

**Mute Links**
Mute connections between nodes by drawing a line across the links.
Muted links are kept in place but ignored in evaluation.
See [bpy.ops.node.links_mute](editing.md#^rst-6595ced4924f28e2) for more information.

**Add Reroute**
Insert a [Reroute Node](types/layout/reroute.md)
point on links by drawing a line across them.
Reroute nodes help organize complex node trees by redirecting connections.

## Sidebar

Section anchor. ^rst-eb81bf613f82f180

The Sidebar region contains properties for
the currently selected node as well as node editor-specific settings.

### Node

Section anchor. ^rst-5287d9986ac73e3a

**UI reference**
:Panel:     **Sidebar → Node**
The *Node* tab in the Sidebar contains properties that control the behavior
and appearance of the active node. Available options depend on the node
type and the editor.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_controls_nodes_sidebar_item.png).
> Figure option: :align: center
Node tab with a compositing Render Layers node selected.

#### Node

Section anchor. ^rst-75e278cc7dc97bc7

Reference anchor: `bpy.types.Node.name`. ^rst-f9baeb99c69639bc

**Name**
A unique identifier for the node within its node tree.
This name must be unique and is used internally for references.

Reference anchor: `bpy.types.Node.label`. ^rst-fbd220c35505e749

**Label**
A custom title displayed at the top of the node.
Unlike the Name, this does not need to be unique and is useful
for organizing complex node trees.

Reference anchor: `bpy.types.Node.use_custom_color`. ^rst-1518b22c81a49395

Reference anchor: `bpy.types.Node.color`. ^rst-b4626392da9ee5f3

**Color**
By default, the node background color is defined by the current theme.
Enable this option to override it with a custom color.

Custom colors can provide visual cues to distinguish related nodes
or highlight important parts of a node tree.

The preset button next to the color field allows saving and reusing
custom colors.

**Node Color Specials**
Contains [Operators](../../operators.md) related to custom node colors.

Reference anchor: `bpy.ops.node.node_copy_color`. ^rst-0766d858fce77021

**Copy to Selected**
Copies the color of the [Active](../../../glossary/index.md#^rst-ba5d4c21c3e5957a) node to all selected nodes.

Reference anchor: `bpy.types.Node.show_options`. ^rst-9037bc32c51d0637

**Show Options**
Shows or hides additional node-specific options in the node header,
when available for that node type.

Reference anchor: `bpy.types.Node.mute`. ^rst-e58040c6831d5e28

**Mute**
Temporarily disables the node without removing it.
When possible, the node is bypassed and its inputs are passed directly to its outputs.

Reference anchor: `bpy.types.Node.warning_propagation`. ^rst-c2d714de19508f8f

**Propagation **Geometry Nodes****
Controls which messages from this node are propagated to the parent
node group or modifier.

- :All Messages: Propagate informational messages, warnings, and errors.
- :Errors and Warnings: Propagate only warnings and errors.
- :Errors: Propagate only error messages.
- :None: Do not propagate any messages.

#### Properties

Section anchor. ^rst-f0b805da5ff513d2

The properties that are shown depend on the type of node selected,
e.g. a Mix node has different properties than a Mask node.

#### Custom Properties

Section anchor. ^rst-adc848e5d67095c7

Create and manage your own properties to store data in the active node.
See the [Custom Properties](../../../files/custom_properties.md#^rst-180c031bb6ccd1fb) page for more information.

### Tool

Section anchor. ^rst-f16c9427af8e48d8

**UI reference**
:Panel:     **Sidebar region → Tool**
#### Active Tool

Section anchor. ^rst-1cea3c0656e50ebb

The info in this panel changes with the selected tool.

### View

Section anchor. ^rst-5b47e6338107ca30

**UI reference**
:Panel:     **Sidebar region → View**
#### Annotations

Section anchor. ^rst-dc9ba900c3218265

You can select the Annotate tool in the Toolbar to make annotations in the node editor.
See [Annotate Tool](../../annotate_tool.md) for more info.

## Navigating

Section anchor. ^rst-7bfe191105307a7a

Navigating the node editors is done with the use of both mouse movement and keyboard shortcuts.

**Pan **MMB****
Move the view up, down, left and right.
**Zoom **Ctrl-MMB**, **Wheel****
Move the camera forwards and backwards.
**Frame Selected **NumpadPeriod****
Adjusts the zooms to fit only the selected nodes in the view.
**Frame All **Home****
Adjusts the zoom to fit all nodes in the view.

## Adding Nodes

Section anchor. ^rst-ceab994e1a90fbc6

**UI reference**
:Menu:      **Add**
:Shortcut:  **Shift-A**
Nodes are added via the *Add* menu in the editor's header or using a keyboard shortcut.

Nodes can also be added by dragging a connection from an existing node's input or output socket
and dropping the connection above an empty space instead of connecting to another socket.
This action will open a search menu with a list of compatible nodes
and their sockets that can be added and connected to the existing node.
Confirming the menu selection will add the node which can then be moved and placed.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/node_editors.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/interface/controls/nodes/node_editors.html)
