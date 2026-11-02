---
title: "Node Groups"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: interface/controls/nodes/groups.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/groups.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/groups.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.NodeGroup`. ^rst-342cc9120b694670

# Node Groups

Section anchor. ^rst-5a61c04280a54cfb

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_controls_nodes_groups_example.png).
> Figure option: :align: right
Example of a node group.

Grouping nodes can simplify a node tree by hiding complexity and reusing common functionality.
A node group is visually identified by its green title bar.

Conceptually, node groups allow you to treat a *set* of nodes as a single unit.
They are similar to functions in programming: reusable, composable, and parametrizable.

For example, suppose you create a "Wood" material and want to use it in multiple colors.
You could duplicate the entire node setup for each color, but maintaining those duplicates
would be tedious if you later decide to change the wood grain detail.
Instead, you can move the nodes that generate the wood pattern into a node group.
Each material can then reuse this group and supply a custom color as input.
Any updates to the grain detail need to be made only once—inside the node group.

Node groups can be nested; that is, a group can contain other groups.

**Note**
Recursive node groups are prohibited to avoid infinite recursion.
A group cannot contain itself, directly or indirectly.

**Tip**
Like other data-blocks, node groups with names that start with `.` are hidden
from [menus and lists](../templates/data_block.md#^rst-00f0f25bd9d2ab5a) and can only be accessed via search.
This is useful for node asset authors who want to hide internal utility groups from end users.

*Group Input* and *Group Output* nodes are used to represent data flowing into and out of the group.

The *Group Input* node provides access to the group's input sockets from within the node group.
These sockets act as parameters that control the behavior of the group from the outside.
You can connect them to internal nodes to drive values such as factors, colors, or geometry inputs.

**Note**
Input values that do not affect the output will be grayed out.

The *Group Output* node defines the data that is passed out of the node group.
Only sockets connected to this node will be available as outputs on the group itself.

**Important**
Avoid using output nodes such as Material Output inside node groups.
These should be used on the top level node tree to improve re-usability of node groups.

Use *Group Output* to pass data out of a node group.

## Usage

Section anchor. ^rst-93603d7862dbe03a

### Managing Inputs/Outputs

Section anchor. ^rst-ad944b51c3dcd4b7

You can add, remove, and reorder input and output sockets in the *Group* panel in the Sidebar.
New sockets can also be created directly by dragging a link to or from the hollow socket
on the *Group Input* or *Group Output* node to another socket in the node editor.

### Reusing Node Groups

Section anchor. ^rst-f3c9b35b189af7de

**UI reference**
:Menu:      **Add → Group**
:Shortcut:  **Shift-A**
Existing node groups can be placed again after they're initially defined, be it in the same
node tree or a different one. It's also possible to import node groups from a different blend-file
using **File → Link/Append**.

**Tip**
When appending node groups from another blend-file,
Blender does not distinguish between types such as material or compositing groups.
To avoid confusion, it is recommended to adopt a naming convention, like using prefixes
(`Mat_`, `Comp_`, `Geo_`, etc.), to indicate the group's context.

## Properties

Section anchor. ^rst-785e268cf2c3a241

### Group

Section anchor. ^rst-bca14ec367efd704

**UI reference**
:Panel:     **Sidebar → Group → Group**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_controls_nodes_groups_interface-group-panel.png).
> Figure option: :align: right
The *Group* panel.

This panel contains properties that relate the group node such as its name and look.

**Name**
The name of node as displayed in the [interface-nodes-parts-title](parts.md#^rst-79a2128e4e8b4cc5).

Reference anchor: `bpy.types.NodeTree.description`. ^rst-f71b6e2be2d1fb55

**Description**
The message displayed when hovering over the [interface-nodes-parts-title](parts.md#^rst-79a2128e4e8b4cc5) or in add menus.

Reference anchor: `bpy.types.NodeTree.color_tag`. ^rst-e610ddbd7d2e2267

**Color Tag**
Color tag of the node group which influences the header color.

Reference anchor: `bpy.types.NodeTree.default_group_node_width`. ^rst-ab7a991e15ed6465

**Node Width**
The width for newly created group nodes.

Reference anchor: `bpy.ops.node.default_group_width_set`. ^rst-3af96f64054d6352

**[icon omitted: node] (Set Default Node Width)**
Set the width based on the parent group node in the current context

Reference anchor: `bpy.types.GeometryNodeTree.show_modifier_manage_panel`. ^rst-79b885431cd47d0c

**Show Manage Panel **Geometry Nodes****
Enables displaying the [geometry_nodes-manage_panel](../../../modeling/modifiers/geometry_nodes.md#^rst-83efc8edc13f2556) panel in Geometry Nodes modifiers
when creating a modifier from a node group asset.

#### Usage **Geometry Nodes**

Section anchor. ^rst-c1dca572ad417754

This panel is only visible in the [Geometry Node Editor](../../../editors/geometry_node.md).

Reference anchor: `bpy.types.GeometryNodeTree.is_modifier`. ^rst-00746739af3c169c

**Modifier**
The node group is intended for use with the [Geometry Nodes Modifier](../../../modeling/modifiers/geometry_nodes.md).

Reference anchor: `bpy.types.GeometryNodeTree.is_tool`. ^rst-d6cec608e5cb4e77

**Tool**
The node group is intended to be used as a [tool](../../../modeling/geometry_nodes/tools.md).

The [data-block menu](../templates/data_block.md#^rst-00f0f25bd9d2ab5a) in the header of the Geometry Node Editor
only lists the node groups whose Usage matches the current [bpy.types.SpaceNodeEditor.node_tree_sub_type](../../../editors/geometry_node.md#^rst-80abe505270376c6).

**Tip**
If you accidentally disable both Usages, the node group will not be accessible through the
data-block menu anymore. To make it accessible again, you can add it as a node to a different node
group (**Add → Group**), select that node, and press **Tab** to enter it.
From there, you can enable one of the Usages again.

Reference anchor: `bpy.ops.node.interface_item_new`. ^rst-3727601b9fc70a88

Reference anchor: `bpy.ops.node.interface_item_remove`. ^rst-8890ec5b901d6eb9

Reference anchor: `nodes-groups-properties-sockets`. ^rst-8955f98fbf850073

### Group Sockets

Section anchor. ^rst-bc91ce26b942b96d

**UI reference**
:Panel:     **Sidebar → Group → Group Sockets**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_controls_nodes_groups_interface-group_sockets_panel.png).
> Figure option: :align: right
The *Group Sockets* panel.

This panel is used to add, remove, reorder, and edit the user interface elements of a node group.
It defines how sockets appear on the group node and organizes them for clarity and usability.

Available item types include:

- **Inputs**: Define input sockets for the node group.
- **Outputs**: Define output sockets for the node group.
- **Panels**:
Group and organize related sockets together. Useful for structuring complex node setups.
Panels always appear at the bottom of the node interface. They can be nested by dragging one panel
on top of another in the interface item list.
- **Panel Toggle**:
Adds a boolean checkbox to a panel's header, allowing control over its contents.
This option is only available when a panel is selected in the interface item list.

Panel toggles have their own options under the *Panel Toggle* subpanel.
Note that toggle sockets are **not** listed directly in the interface list—panels with toggles
instead show a boolean socket icon next to their name. To make the toggle socket visible again,
it must be [unlinked](groups.md#^rst-31dee0d00a7fbee6) from the panel.

**Note**
A panel toggle does not automatically disable or gray out its sockets.
To visually and functionally disable sockets, use a
[Switch Node](../../../modeling/geometry_nodes/utilities/switch.md) or similar logic and disconnect the socket
manually.

Reference anchor: `bpy.types.NodeTreeInterfaceSocket.name`. ^rst-25e3b5b6fa60a36b

**Interface Item List**
A [UI list view](../templates/list_view.md#^rst-30b0b2b861105e66) showing all input/output sockets and panels.
Each item can be renamed and configured individually. The name appears in the node's user interface.

**Tip**
Selecting a socket label on the node itself will also select that socket in the *Interface Item List*.

### Specials
Reference anchor: `bpy.ops.node.interface_item_duplicate`. ^rst-a998212221b48ce6

**Duplicate Item**
Duplicates the selected socket or panel.

Reference anchor: `bpy.ops.node.interface_item_make_panel_toggle`. ^rst-1306f349eac0f567

**Make Panel Toggle**
Converts the selected boolean input into a toggle for its parent panel.
Only available when a panel is selected and the active item is a boolean socket.

Reference anchor: `bpy.ops.node.interface_item_unlink_panel_toggle`. ^rst-31dee0d00a7fbee6

**Unlink Panel Toggle**
Removes the toggle relationship between a boolean socket and a panel,
making it a regular stand-alone input again.

### Sockets
The properties available for sockets depend on several factors, including whether it is an input or output socket,
the data type, and the type of node tree.

Reference anchor: `bpy.types.NodeTreeInterfaceSocket.socket_type`. ^rst-783363fde3a1263d

**Type**
The type of [Socket](parts.md#^rst-de0de26a50686833) generated by this interface item.

Reference anchor: `bpy.types.NodeTreeInterfaceSocket.description`. ^rst-e729e46455927a88

**Description**
The tooltip text displayed when hovering over the socket.

Reference anchor: `bpy.types.NodeTreeInterfaceSocket.attribute_domain`. ^rst-245e5a6b79a418bd

Attribute Domain **Geometry Nodes** -- **Output** -- **Integer** **Color** **Vector** **Boolean** **Float**
The type of geometry element the attribute corresponds to.
See [attribute-domains](../../../modeling/geometry_nodes/attributes_reference.md#^rst-61216617675fb2cb) for a complete list of attribute domains.

Reference anchor: `bpy.types.NodeTreeInterfaceSocket.default_attribute_name`. ^rst-d645f85d1b3172ee

**Default Attribute **Geometry Nodes** -- **Integer** **Color** **Vector** **Boolean** **Float****
The attribute name used by default when the node group is used as a geometry nodes modifier.

Reference anchor: `bpy.types.NodeTreeInterfaceSocket*.subtype`. ^rst-c77962e0bd41d468

**Subtype **Integer** **Float** **Vector** **String****
Specifies how the data is interpreted, displayed, and sometimes constrained
in the user interface.
The visual representation, unit suffix, and input behavior often depend on
the [Scene Units](../../../scene_layout/scene/properties.md#^rst-03bd01ab13ee4458).

Changing the subtype does not change the underlying data type.
It only affects how the value is presented and edited.

**Integers**
**:None:**
Standard integer values with no special interpretation.
**:Pixel:**
Represents values in pixels, showing a "px" suffix.
Typically used for dimensions, resolutions, image sizes,
or other screen-space measurements.
**:Percentage:**
Displayed as a percentage.
Typically used with *Min* and *Max* values set to 0 and 100.
**:Factor:**
Represents a normalized factor between a lower and upper bound,
often used in the 0.0-1.0 range.

**Floats**
**:None:**
Standard floating-point values with no special unit.
**:Pixel:**
Represents values in pixels, showing a "px" suffix.
Typically used for dimensions, resolutions, image sizes,
or other screen-space measurements.
**:Percentage:**
Displayed as a percentage.
Typically used with *Min* and *Max* values set to 0 and 100.
**:Factor:**
A normalized value between a lower and upper bound,
commonly in the 0.0-1.0 range.
**:Mass:**
A mass value using the scene's unit system.
**:Angle:**
A rotational measurement displayed in degrees or radians,
depending on scene unit settings.
**:Time (Scene Relative):**
Time in frames, automatically converted to seconds based on
the scene frame rate.
**:Time (Absolute):**
Time measured directly in seconds.
**:Distance:**
A spatial distance measurement using the scene's length units.
**:Wavelength:**
The distance between wave cycles.
Displayed in millimeters (mm), micrometers (µm),
nanometers (nm), or picometers (pm).
**:Color Temperature:**
A temperature value (Kelvin) corresponding to the perceived
color of a light source.
**:Frequency:**
A rate of repetition per second (hertz).

**Vectors**
**:None:**
Standard vector values.
**:Pixel:**
Represents values in pixels, showing a "px" suffix.
Typically used for dimensions, resolutions, image sizes,
or other screen-space measurements.
**:Percentage:**
Each component is displayed as a percentage.
**:Factor:**
Each component is treated as a normalized factor.
**:Translation:**
A displacement vector using scene length units.
**:Direction:**
A geometric direction vector, typically normalized.
**:Velocity:**
A vector representing speed and direction of motion.
**:Acceleration:**
A vector representing the rate of change of velocity.
**:Euler Angles:**
[Euler Rotation](../../../glossary/index.md#^rst-7ffc3d2d8463bb51) angles.
**:XYZ:**
Cartesian coordinates.
A fourth component (W) may also be supported depending on context.

**Strings**
**:None:**
Standard text string.
**:File Path:**
The string is interpreted as a path to a file,
enabling file selection dialogs in the user interface.

Reference anchor: `bpy.types.NodeTreeInterfaceSocketVector.dimensions`. ^rst-b540dddb389e5fc7

**Dimensions **Vector****
Sets the number of components for the vector socket: 2, 3, or 4.
Changing the dimension affects how the socket is drawn and how data is passed through it.

  - **2D**: X and Y components only.
  - **3D**: X, Y, and Z components.
  - **4D**: X, Y, Z, and W components.

Reference anchor: `bpy.types.NodeTreeInterfaceSocket*.default_value`. ^rst-9eb9b1bd2d689f11

**Default**
The value used when nothing is connected to the socket.

Reference anchor: `bpy.types.NodeTreeInterfaceSocket*.min_value`. ^rst-c0100221683c41c9

Reference anchor: `bpy.types.NodeTreeInterfaceSocket*.max_value`. ^rst-bf01d4f8fb2e9b58

**Min, Max**
The minimum and maximum values for the UI control in the node interface.

**Important**
This does not clamp the actual data flowing through the socket.
If a higher value is passed into the socket, it will still be processed unchanged.

Reference anchor: `bpy.types.NodeTreeInterfaceSocket.menu_expanded`. ^rst-fb6c93ce3920afe3

**Expanded **Menu****
Displays the menu in an expanded layout, showing all options at once.

  - In node editors, only the expanded menu is shown, without a label.
  - In modifier and operator panels, both the label and the expanded menu are displayed.

Reference anchor: `bpy.types.NodeTreeInterfaceSocket.default_input`. ^rst-9d9b083c4d53e6c7

Default Input **Geometry Nodes**, **Compositing Nodes** -- **Input** -- **Integer** **Vector** **Matrix** **Object**
The value used when the socket is unconnected.
The available options depends on the socket type.
Requires *Hide Value* to be enabled.

- :Default Value: The node socket's default value.
- :Index: The index from the context.
- :ID or Index: The “id” attribute if available, otherwise the index.
- :Normal: The geometry's normal direction.
- :Position: The position from the context.
- :Left Handle: The left Bézier control point handle from the context.
- :Right Handle: The right Bézier control point handle from the context.
- :Scene Frame: The current frame in the scene.
- :Uniform Image Coordinates: The uniform image coordinates of the compositing space.
- :Self Object: The object that contains the geometry nodes modifier currently being executed.

Reference anchor: `bpy.types.NodeTreeInterfaceSocket.optional_label`. ^rst-7ff4b5df9bf47bb6

**Optional Label **Input****
Indicate that the label of this socket is not necessary to understand its meaning.
This may result in the label being skipped in some cases.

Reference anchor: `bpy.types.NodeTreeInterfaceSocket.hide_value`. ^rst-09636628b0bf3bb8

**Hide Value**
Hides the socket's default value control, even when it is not connected.

Reference anchor: `bpy.types.NodeTreeInterfaceSocket.layer_selection_field`. ^rst-0d59257383b6d9f7

**Layer Selection **Geometry Nodes** -- **Input** -- **Boolean****
Takes a Grease Pencil Layer or Layer Group as a selection field.

Reference anchor: `bpy.types.NodeTreeInterfaceSocket.hide_in_modifier`. ^rst-7a3d353e36a2adaa

**Hide in Modifier **Geometry Nodes** -- **Input****
Hides the input value in the Geometry Nodes modifier interface.
This allows the socket to be used inside the node group, but not exposed to the modifier.

Available only for Geometry Nodes input sockets.

Reference anchor: `bpy.types.NodeTreeInterfaceSocket.structure_type`. ^rst-6f631fdfb219692f

**Shape **Geometry Nodes** -- **Input****
Specifies what kind of higher-order data the socket accepts.
See [interface-controls-nodes-socket_shape](parts.md#^rst-b5345842268e2729) for more information.

**:Auto:**
Automatically detect the most appropriate shape based on how the socket is used.
This is the default option and works for most cases.
**:Dynamic:**
The socket can adapt to multiple shapes, making it flexible when used with different connections.
Useful for generic node groups intended to handle various data types.
**:Single:**
Only allows single values (constants) rather than structured data.
Fields or grids cannot be connected.
**:Field:**
The socket expects a [field](../../../modeling/geometry_nodes/fields.md),
meaning the value can vary depending on the geometry element or context.
**:Grid:**
The socket expects a grid data structure, which stores values sampled across a volume or 2D space.

### Panels
**Description**
The tooltip text displayed when hovering over the panel's header.

Reference anchor: `bpy.types.NodeTreeInterfacePanel.default_closed`. ^rst-ce77c2e41a0ae976

**Closed by Default**
When enabled, the panel is collapsed by default on new nodes.

Reference anchor: `node-group-properties-animation`. ^rst-9eb5e89081e46056

### Animation

Section anchor. ^rst-cdd0ce97e33a66b7

Controls animation data for node group properties, including active [Actions](../../../animation/actions.md)
and their assigned [Slot](../../../animation/actions.md#^rst-8be9d41ca67b8fb0).

See [animation-actions-slots-manual-assign](../../../animation/actions.md#^rst-ee6cfb3601c9bdd7) for more information.

Reference anchor: `bpy.ops.node.group_make`. ^rst-10b55469e429e703

## Make Group

Section anchor. ^rst-5aa7bf444f79b174

**UI reference**
:Menu:      **Node → Make Group**
:Shortcut:  **Ctrl-G**
Creates a new node group that contains all selected nodes.

*Group Input* and *Group Output* nodes will be created to represent connections to unselected nodes outside the group.
Inputs will be routed to the *Group Input* and outputs routed to the *Group Output*.

When grouping a **single node**, the resulting node group will:

- Preserve the interface of the original node, including panels and default values.
- Inherit the name of the original node

When grouping **multiple nodes**, the group is created with inputs and outputs sockets generated from the connections.
In this case, a generic name such as "NodeGroup", "NodeGroup.001", etc. is used.

Reference anchor: `bpy.ops.node.group_insert`. ^rst-1bca25f0ea56bec9

## Insert Into Group

Section anchor. ^rst-40a7141e5ed9a2e3

**UI reference**
:Menu:      **Node → Insert Into Group**
Moves the selected nodes into the [active](../../../glossary/index.md#^rst-ba5d4c21c3e5957a) group node.
To use, select a set of nodes, ending with the destination group node,
then, running the operation will move those nodes into that group.
The moved nodes are collected into a group of their own to preserve their connection context,
having their own group input and output nodes.
The group's existing input and output nodes are updated with new sockets, if any, from the new nodes.
The node group must be edited to contain a single *Group Input* and a single *Group Output* node.

Reference anchor: `bpy.ops.node.tree_path_parent`. ^rst-0ff5d062e46078e8

Reference anchor: `bpy.ops.node.group_edit`. ^rst-11bf4896486ba1e6

## Edit Group

Section anchor. ^rst-8807ccb6b20da2d5

**UI reference**
:Menu:      **Node → Edit Group**
:Header:    **Go to Parent Node Tree**
:Shortcut:  **Tab**, **Ctrl-Tab**
With a node group selected, press **Tab** to move into it and see its content.
Press **Tab** again (or **Ctrl-Tab**) to leave the group and go back to
its parent, which could be the top-level node tree or another node group.
You can refer to the breadcrumbs in the top left corner of the node editor
to see where you are in the hierarchy.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_cycles_optimizations_reducing-noise_glass-group.png).
> Figure option: :width: 620px
Example of an expanded node group.

Reference anchor: `bpy.ops.node.group_ungroup`. ^rst-591b1e167d62dc61

## Ungroup

Section anchor. ^rst-ab275fa64aa17139

**UI reference**
:Menu:      **Node → Ungroup**
:Shortcut:  **Ctrl-Alt-G**
Removes the group and places the individual nodes into your editor workspace.
No internal connections are lost, and now you can link internal nodes to other nodes in your workspace.

Reference anchor: `bpy.ops.node.group_separate`. ^rst-efbe0ed9a5d617e0

## Separate

Section anchor. ^rst-9b795cb0c70b0ad5

**UI reference**
:Shortcut:  **P**
The *Separate* operator removes the selected nodes from a node group
and places them in the parent node tree.
This is useful when nodes need to be edited outside of a group for clarity or reuse.

**Copy**
Duplicates the selected nodes into the parent node tree,
while keeping the originals inside the group.
This is useful when you want to reuse nodes outside of the group
but still preserve the group definition.

**Move**
Moves the selected nodes to the parent node tree,
removing them from the original group.
This is useful when simplifying a group or exposing its contents directly.

Reference anchor: `bpy.ops.node.join_nodes`. ^rst-93f60365f032b9f8

## Join Group Inputs

Section anchor. ^rst-085e155264bcea46

**UI reference**
:Menu:      **Node → Join Group Inputs**
:Shortcut:  **Ctrl-J**
Merges multiple selected *Group Input* nodes into one consolidated *Group Input* node when possible.
Existing links are preserved, and duplicate inputs are unified to reduce clutter and simplify the node tree.

This operation is useful for cleaning up node groups that have become
disorganized or contain redundant input nodes.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/groups.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/interface/controls/nodes/groups.html)
