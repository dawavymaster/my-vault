---
title: "Editing Nodes"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: interface/controls/nodes/editing.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/editing.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/editing.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Editing Nodes

Section anchor. ^rst-e4b2ceb6296c29a9

Reference anchor: `nodes-editing-transform`. ^rst-a3bbe2af49a639cf

## Transform

Section anchor. ^rst-cccc893254397f81

**UI reference**
:Menu:      **Node → Move, Rotate, Resize**
:Shortcut:  **G**, **R**, **S**
You can move the selected node(s) by clicking and dragging any empty part of them.
Alternatively, press **G**, move the mouse, and click **LMB** to confirm.

Dragging a node on top of an existing link will intelligently insert the selected node into the link path.
This generally uses the first socket that matches the link type.
The automatic node attachment feature can be toggled with **Alt**.
When a node is automatically attached, the surrounding nodes
will be offset to the right or left depending on the **T** toggle;
see [editors-nodes-usage-auto-offset](arranging.md#^rst-b32bce950cf3e310) for more information.

While dragging nodes, you can press **F** to toggle their parent
[Frame](types/layout/frame.md):

- If the nodes are inside a frame, they will be detached from it.
- If the nodes are not inside a frame and there is a frame under the cursor, they will be attached to that frame.

In general, it is recommended to arrange your nodes so that data flows from left to right, top to bottom.

The width of a node can be adjusted by dragging its left or right border.
When multiple nodes are selected, resizing one node affects all selected nodes.

Rotating (**R**) and scaling (**S**) only apply when multiple nodes are selected,
and only affect their positions.

## Connecting Sockets

Section anchor. ^rst-78868c67a54adc38

**LMB**-click on a socket and drag. "Connect to Output" will see a line coming out of it; this is called a *link*.
Keep dragging and connect the link to an input socket of another node, then release the **LMB**.

While multiple links can route out of an output socket, typically a single link can be attached to an input socket,
that is unless the input is a multi-socket input with looks like a pill shaped socket.

To swap multiple links of a similar type, press and hold **Alt** while moving a link.
This feature also works when adding a new link into a pre-existing socket.

To reposition the outgoing links of a node, rather than adding a new one,
hold **Ctrl** while dragging from an output socket.
This works for single as well as for multiple outgoing links.

Nodes that have no connections can be inserted on a link
by just moving the node over the link and release when the link is highlighted.

Reference anchor: `bpy.ops.node.link_make`. ^rst-8f58b77d62c9ea1b

**Make Links **J****
Select multiple nodes with open sockets, then use the Make Links to create links between them.
Use Make Links again if there are other nodes which can be connected.

**Make and Replace Links **Shift-J****
*Make and Replace Links* works similarly to *Make Links*, but it will replace existing links if any exist.

## Disconnecting Sockets

Section anchor. ^rst-a69ecf7daeaeb213

### Interactively

Section anchor. ^rst-ab8e0d69fb51bb71

Drag the link away from its input socket and let it go, keeping it unconnected.

Reference anchor: `bpy.ops.node.links_mute`. ^rst-6595ced4924f28e2

### Mute Links

Section anchor. ^rst-1c69bd3e607206d5

**UI reference**
:Menu:      **Node → Mute Links**
:Shortcut:  **Ctrl-Alt-RMB**
Activate the menu item or hold the key combination,
then draw a line across one or more links to mute/unmute them.
A muted link acts as though it's no longer there; this also means the input fields
for specifying fixed values become visible again.

When muting links on the input side of a [reroute node](types/layout/reroute.md),
the links on its output side will be muted too.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_controls_nodes_editing_mute_links.png).
Reference anchor: `bpy.ops.node.links_cut`. ^rst-9949e1db5cbae039

### Cut Links

Section anchor. ^rst-a045af946110c23f

**UI reference**
:Menu:      **Node → Cut Links**
:Shortcut:  **Ctrl-RMB**
Activate the menu item or hold the key combination,
then draw a line across one or more links to delete them.

**Note**
The key combination is normally reserved for [Lasso Select](../../selecting.md).
In node editors, lasso selection is instead performed with **Ctrl-Alt-LMB**.

Reference anchor: `bpy.ops.node.move_detach_links`. ^rst-6f1d1cc90cafce8b

**Detach Links **Alt-LMB** drag**
Use Detach Links to cut all the links attached to the selected nodes
and move the nodes to a new location.

## Cut/Copy/Paste

Section anchor. ^rst-4db3293051101047

**UI reference**
:Menu:      **Node → Cut**, **Node → Copy**, **Node → Paste**
:Shortcut:  **Ctrl-C**, **Ctrl-V**
These operators allow transferring nodes within a node tree,
between different node trees, or even between Blender instances.

Reference anchor: `bpy.ops.node.delete_copy_reconnect`. ^rst-a7ce02cef53505a0

**Cut **Ctrl-X****
Removes the selected nodes and places them on the clipboard.
When possible, links are automatically reconnected to preserve the node flow.

Reference anchor: `bpy.ops.node.clipboard_copy`. ^rst-40f789d262a0d944

**Copy **Ctrl-C****
Copies the selected nodes to the clipboard, including the connections between them.

Reference anchor: `bpy.ops.node.clipboard_paste`. ^rst-eaddc0b0f0dab5be

**Paste **Ctrl-V****
Inserts the nodes from the clipboard into the node tree.

**Note**
Pasted nodes are placed at the same coordinates as when they were copied.
The same considerations as duplicating nodes apply.

**Tip**
Nodes can be copied and pasted between Blender instances.
This also works across different node editors, provided the node
types are supported by the destination editor.

Reference anchor: `bpy.ops.node.duplicate_move`. ^rst-14085c16b2be907c

## Duplicate

Section anchor. ^rst-5bff325192a8157c

**UI reference**
:Menu:      **Node → Duplicate**
:Shortcut:  **Shift-D**
Select one or more nodes, activate the menu item or press the key combination,
then move the mouse to a new location and click **LMB** (or press **Return**)
to place the duplicated node(s).

**Note**
When you duplicate a node, the new node will be positioned *exactly* on top of the node that was duplicated.
If you leave it there (and it is quite easy to do so),
you can **not** easily tell that there are *two* nodes there!
When in doubt, select a node and move it slightly to see if something is hidden underneath.

Reference anchor: `bpy.ops.node.duplicate_move_linked`. ^rst-c71d7e045f08bb94

## Duplicate Linked

Section anchor. ^rst-b642cd3c827725f0

**UI reference**
:Menu:      **Node → Duplicate Linked**
:Shortcut:  **Alt-D**
Duplicate selected nodes, but not their node trees (in the case of group nodes), and move them.

Reference anchor: `bpy.ops.node.swap_node`. ^rst-25d49ef0258c88aa

## Swap

Section anchor. ^rst-3d5e8743d17ed8e5

**UI reference**
:Menu:      **Node → Swap**
:Shortcut:  **Shift-S**
The *Swap* operator replaces the selected node with another node type chosen from the menu.

All existing links are automatically reconnected where possible,
matching input and output sockets by name and type.
If a connection cannot be matched, it is left unconnected.

## Show/Hide

Section anchor. ^rst-945d7ac33cb77fa1

Reference anchor: `bpy.ops.node.mute_toggle`. ^rst-fbb9660bbd0b58cd

### Mute

Section anchor. ^rst-bd749098286b0b8c

**UI reference**
:Menu:      **Node → Show/Hide → Mute**
:Shortcut:  **M**
Muting a node removes its contribution to the node tree,
and makes all links pass through it without change.
Links will appear red as an indicator of passing through the muted node.

**Tip**
Individual node links can be muted with [bpy.ops.node.links_mute](editing.md#^rst-6595ced4924f28e2).

Reference anchor: `bpy.ops.node.preview_toggle`. ^rst-40e18f93c1bf3434

### Node Preview

Section anchor. ^rst-0378fd43085146cd

**UI reference**
:Menu:      **Node → Show/Hide → Node Preview**
:Shortcut:  **Shift-H**
Shows/Hides a preview region on the node that displays the frame
after that node's operation has been applied. This can also be toggled
by clicking the material ball icon in the node header.

**Note: This operator are only available in the [Compositor](../../../compositing/index.md).**
Reference anchor: `bpy.ops.node.options_toggle`. ^rst-92cbc28ae4eb0f4a

### Node Options

Section anchor. ^rst-f2a62e5213e4934a

**UI reference**
:Menu:      **Node → Show/Hide → Node Options**
Shows/Hides all node properties.

Reference anchor: `bpy.ops.node.hide_socket_toggle`. ^rst-75a03b576f724220

### Unconnected Sockets

Section anchor. ^rst-3c4b15ba39e671f4

**UI reference**
:Menu:      **Node → Show/Hide → Unconnected Sockets**
:Shortcut:  **Ctrl-H**
Collapses/Expands any input or output sockets that have no other nodes connected to them.

Reference anchor: `bpy.ops.node.hide_toggle`. ^rst-99fb78f5e5826cef

### Collapse

Section anchor. ^rst-cb251bede2f11433

**UI reference**
:Menu:      **Node → Show/Hide → Unconnected Sockets**
:Shortcut:  **H**
Collapses the node so only the node header is visible.
This can also be toggled by clicking the triangle on the left of the node header.

Reference anchor: `bpy.ops.node.collapse_hide_unused_toggle`. ^rst-a3aa7709802bac8e

### Collapse and Hide Unused Sockets

Section anchor. ^rst-abd9db48411d7474

**UI reference**
:Menu:      **Node → Show/Hide → Unconnected Sockets**
:Shortcut:  **H**
Applies both the [bpy.ops.node.hide_socket_toggle](editing.md#^rst-75a03b576f724220) and [bpy.ops.node.hide_toggle](editing.md#^rst-99fb78f5e5826cef) operations.

Reference anchor: `bpy.ops.node.read_viewlayers`. ^rst-f0d346a65d7e8f42

## Read View Layers

Section anchor. ^rst-0589883f0731d42b

**UI reference**
:Menu:      **Node → Read View Layers**
:Shortcut:  **Ctrl-R**
Reads all the current scene's render layers from cache, as needed.
This can be used to save RAM while rendering because the render layers do not have to be saved in RAM.
And also for recovering some information from a failed render.
For this to work, [Cache Result](../../../render/output/properties/output.md#^rst-5a41250e8b8cdddf) must be enabled.

**Note: This operator are only available in the [Compositor](../../../compositing/index.md).**
Reference anchor: `bpy.ops.node.delete`. ^rst-43d284499aa3d0fc

## Delete

Section anchor. ^rst-4e6ffe796dbf947a

**UI reference**
:Menu:      **Node → Delete**
:Shortcut:  **X**, **Delete**
Deletes the selected node(s).

Reference anchor: `bpy.ops.node.delete_reconnect`. ^rst-c95ad4003d93abd2

## Delete with Reconnect

Section anchor. ^rst-2230499d2a3bd36a

**UI reference**
:Menu:      **Node → Delete**
:Shortcut:  **Shift-X** **Ctrl-Delete**
Deletes the selected node(s), then creates new links connecting their former input nodes
to their former output nodes.

Reference anchor: `bpy.ops.node.connect_to_output`. ^rst-0ccd764cb9429406

## Connect to Output

Section anchor. ^rst-c11001085be6f6fe

**UI reference**
:Shortcut:  **Shift-Alt-LMB**
Connect the output of the selected node to the final output of the node tree
(Material Output or World Output in Shader,
the final Group Output in Geometry Nodes and Compositor, Output in Texture Nodes),
or, if the node is inside a group, to the Group Output.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/nodes/editing.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/interface/controls/nodes/editing.html)
