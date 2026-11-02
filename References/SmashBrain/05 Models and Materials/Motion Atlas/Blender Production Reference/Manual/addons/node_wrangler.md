---
title: "Node Wrangler"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: addons/node_wrangler.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/addons/node_wrangler.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/addons/node_wrangler.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../README.md) and [full license](../../LICENSE.txt).

# Node Wrangler

Section anchor. ^rst-52b793988ae7f784

Node Wrangler provides various tools that help you to work with nodes quickly and efficiently.

## Enabling Add-on

Section anchor. ^rst-38306fe158ebbe2a

1. Open Blender and go to [Add-ons](../editors/preferences/addons.md) section of the [Preferences](../editors/preferences/index.md).
1. Search "Node Wrangler" and check the *Enable Add-on* checkbox.

## Usage

Section anchor. ^rst-c4a2080973376029

Use the panel in Sidebar of the node editor or press **Shift-W** to bring up the quick access menu.
You can also look up the shortcut list in the add-on preferences panel.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/addons_node_node-wrangler_menu.png).
You can access most functions from the sidebar panel or quick access menu.

**Note**
While many of this add-on's functions work in all supported node editors
(Compositor, Shader, Geometry Nodes, and Texture Nodes) some functions only work in specific node editors,
and some functions work differently per editor.
Functions that only work in specific editors are marked with labels
(**Compositor**, **Shader**, **Geometry Nodes**, **Texture Nodes**).
Functions without labels should work for all node editors.

## Lazy Connect

Section anchor. ^rst-d2630eaef7c276b5

**UI reference**
:Shortcut:  **Alt-RMB**-drag, **Shift-Alt-RMB**-drag
Connect two nodes without even clicking the sockets. Just drag the cursor from one node to another while
holding **Alt-RMB**.
It will select the nodes nearest the start and end points of the drag for connection, so you don't even have
to click on the nodes.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/addons_node_node-wrangler_lazy-connect.png).
Selection can be lazy.

It tries to connect the best-matched sockets possible, based on their names, types, and whether they are
open or not.

For a more precise connection, you can alternatively use **Shift-Alt-RMB**. It brings up menus of
available inputs and outputs before connection, so you can select the exact sockets to connect.
It's especially useful when working with a large node tree since you can make connections without
frequently zooming in and out.

## Lazy Mix

Section anchor. ^rst-2b89460e970cd2f8

**UI reference**
:Shortcut:  **Shift-Ctrl-RMB**-drag
Connect the outputs of two nodes into an appropriate "mix" type of node. This is the "lazy" way of selecting
nodes and executing the *Mix* function from [Merge with Automatic Type Detection](node_wrangler.md#^rst-d4ba21ed4c7a92e7).

## Merge

Section anchor. ^rst-7eb154ad851b7440

**UI reference**
:Menu:   **Node Wrangler → Merge Selected Nodes**
Connect outputs of the selected nodes into a "mix" type of node
(Mix, Math, Z-Combine, Alpha Over, Mix Shader, Add Shader, Join Geometry).

**Note**
Merge currently does not support outputs of Integer, String, or Boolean types from Geometry Nodes.

There are automatic and manual ways of merging. The automatic ways let the add-on determine which "mix" node
to use based on the types of outputs to merge. The manual ways let you decide and force connections even if the
types of outputs and the "mix" node are not compatible.

**Note**
Generally, the modifier part of the shortcut signifies the type of "mix" node you want to use (**Ctrl**
for automatic detection, **Ctrl-Alt** for the Mix node, and **Shift-Ctrl** for the Math node),
the non-modifier part signifies the mode of "mix" node you want to set (**NumpadPlus** for add,
**NumpadMinus** for subtract, **NumpadSlash** for divide, and **NumpadAsterisk** for multiply).

### Merge with Automatic Type Detection

Section anchor. ^rst-d4ba21ed4c7a92e7

The automatic merge functions determine the type of "mix" node to use based on the types of outputs to merge. If
it has a Color output, it will use the Mix node. It will use the Math node if both outputs are of Value type.
Add Shader, Mix Shader, and Join Geometry nodes will also be used for specific cases.

**Modes**
**Add **Ctrl-=**, **Ctrl-NumpadPlus****
Merge into Mix or Math nodes, then set blend mode or math operation as Add. If the outputs are Shaders,
it will use Add Shader node instead.
**Multiply **Ctrl-8**, **Ctrl-NumpadAsterisk****
Merge into Mix or Math nodes, then set blend mode or math operation as Multiply.
**Subtract **Ctrl-Minus**, **Ctrl-NumpadMinus****
Merge into Mix or Math nodes, then set blend mode or math operation as Subtract.
**Divide **Ctrl-Slash**, **Ctrl-NumpadSlash****
Merge into Mix or Math nodes, then set blend mode or math operation as Divide.
**Mix **Ctrl-0**, **Ctrl-Numpad0****
Merge into Mix node, then set blend mode as Mix. If the outputs are Shaders, it will use Mix Shader node
instead. If the outputs are Geometry, it will use Join Geometry node.

### Merge Using Mix Node

Section anchor. ^rst-6feb0f825b5cb468

**UI reference**
:Menu:   **Node Wrangler → Merge Selected Nodes → Use Mix Nodes**
Use the Mix nodes for merging, regardless of the selected nodes. You can choose the mode of the node via the menu.
You can quickly set some operations by using corresponding shortcuts.

- Add: **Ctrl-Alt-=**, **Ctrl-Alt-=**
- Subtract: **Ctrl-Alt-Minus**, **Ctrl-Alt-NumpadMinus**
- Multiply: **Ctrl-Alt-8**, **Ctrl-Alt-NumpadAsterisk**
- Divide: **Ctrl-Alt-Slash**, **Ctrl-Alt-NumpadSlash**

### Merge Using Math Node

Section anchor. ^rst-3eeb97121c8a1743

**UI reference**
:Menu:   **Node Wrangler → Merge Selected Nodes → Use Math Nodes**
Use the Math nodes for merging, regardless of the selected nodes. You can choose the mode of the node via the menu.
You can quickly set some operations by using corresponding shortcuts.

- Add: **Shift-Ctrl-=**, **Shift-Ctrl-=**
- Subtract: **Shift-Ctrl-Minus**, **Shift-Ctrl-NumpadMinus**
- Multiply: **Shift-Ctrl-8**, **Shift-Ctrl-NumpadAsterisk**
- Divide: **Shift-Ctrl-Slash**, **Shift-Ctrl-NumpadSlash**
- Greater than: **Ctrl-Comma**
- Less than: **Ctrl-Period**

### Merge Using Z-Combine Node

Section anchor. ^rst-12a59e7c1d661d03

**UI reference**
:Compatibility:   **Compositor**
:Menu:            **Node Wrangler → Merge Selected Nodes → Use Z-Combine Nodes**
:Shortcut:        **Ctrl-NumpadPeriod**
Use the Z-Combine nodes for merging. If possible, Image and Z-Depth outputs will be linked. If the current
node editor is not Compositor, this will execute the *Mix* function from the automatic merge.

### Merge Using Alpha Over Node

Section anchor. ^rst-52a0661e35b5451a

**Compositor**

**UI reference**
:Menu:      **Node Wrangler → Merge Selected Nodes → Use Alpha Over Nodes**
:Shortcut:  **Ctrl-Alt-0**
Use the Alpha Over nodes for merging. If the current node editor is not Compositor, this will execute the *Mix*
function from the automatic merge.

## Batch Change Blend Mode / Math Operation

Section anchor. ^rst-ba35496c18b855f9

**UI reference**
:Menu:   **Node Wrangler → Batch Change**
Change the blend mode or math operation of the selected Mix and Math nodes at once.
You can use **Alt-Up** or **Alt-Down** to cycle through previous or next blend modes or math operations.
You can also quickly set some operations by using corresponding shortcuts.

- Add: **Alt-=**, **Alt-=**
- Subtract: **Alt-Minus**, **Alt-NumpadMinus**
- Multiply: **Alt-8**, **Alt-NumpadAsterisk**
- Divide: **Alt-Slash**, **Alt-NumpadSlash**
- Greater than: **Alt-Comma**
- Less than: **Alt-Period**

## Change Mix Factor

Section anchor. ^rst-a2ffccf4c1968e2f

**UI reference**
:Shortcut:
**Alt-Left**, **Shift-Alt-Left**, **Alt-Right**, **Shift-Alt-Right**,
**Shift-Ctrl-Alt-Left**, **Shift-Ctrl-Alt-0**, **Shift-Ctrl-Alt-Right**, **Shift-Ctrl-Alt-1**

Change the Factor value of the selected Mix and Mix Shader nodes with shortcuts.

- Increase Factor by 0.1: **Alt-Right**
- Decrease Factor by 0.1: **Alt-Left**
- Increase Factor by 0.01: **Shift-Alt-Right**
- Decrease Factor by 0.01: **Shift-Alt-Left**
- Set Factor to 0.0: **Shift-Ctrl-Alt-Left**, **Shift-Ctrl-Alt-0**
- Set Factor to 1.0: **Shift-Ctrl-Alt-Right**, **Shift-Ctrl-Alt-1**

## Delete Unused Nodes

Section anchor. ^rst-fa9bb852c644cb50

**UI reference**
:Menu:      **Node Wrangler → Delete Unused Nodes**
:Shortcut:  **Alt-X**
Clean up your node tree. Delete all nodes that don't contribute to the final result.

## Swap Links

Section anchor. ^rst-8934a9cc3e4be9fe

**UI reference**
:Menu:      **Node Wrangler → Swap Links**
:Shortcut:  **Alt-S**
When two nodes are selected, this swaps each other's output link.
Note that some output connections can be lost if the two nodes have a different number of connected
outputs.

With one node selected, if the node has one linked input, it cycles the link through the available input
sockets. If the node has two linked inputs, it swaps those two links. If there are more than two inputs linked,
it swaps the two inputs with matching types (the Mix node's two Color inputs, for example).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/addons_node_node-wrangler_swap_links.png).
Swap works differently depending on the selected nodes and their links.

## Reset Backdrop

Section anchor. ^rst-442964cc03bf3d59

**UI reference**
:Compatibility:   **Compositor**
:Menu:            **Node Wrangler → Reset Backdrop**
:Shortcut:        **Z**
Reset the position and scale of the backdrop.

## Add Attribute Node

Section anchor. ^rst-01477ad7db0bdd7f

**UI reference**
:Compatibility:   **Shader**
:Menu:            **Header → Add → Input → Attributes**
Add an Attribute node with the selected attribute.

## Preview Node Output

Section anchor. ^rst-179d571b136d9580

**UI reference**
:Compatibility:   **Shader** **Geometry Nodes**
:Shortcut:        **Shift-Ctrl-LMB** for **Shader**,
**Shift-Alt-LMB** for **Geometry Nodes**

Connect an output of the selected node to the final output of the node tree (the Material Output or World Output
for Shader, the final Group Output for Geometry Nodes) to preview its output in the viewport.
You can cycle through the available outputs by clicking it again while holding the modifier keys.

**See also**
While in Shader, any output can be connected to the final output, in Geometry Nodes, only Geometry outputs
can be connected to the final output.
To preview other types of outputs in Geometry Nodes,
use its own [Viewer Node](../modeling/geometry_nodes/output/viewer.md).

**See also**
Also check out *Connect to Output*. It is a similar function but has different behaviors.
It also works in all node editors.

## Join Nodes

Section anchor. ^rst-bf735c1c86558d44

**UI reference**
:Menu:      **Node Wrangler → Join Nodes**
:Shortcut:  **Shift-P**
See [bpy.ops.node.join](../interface/controls/nodes/types/layout/frame.md#^rst-5c272adc733440eb).

## Reload Images

Section anchor. ^rst-fc5ea5b47b64cf7d

**UI reference**
:Compatibility:   **Compositor** **Shader** **Texture Nodes**
:Menu:            **Node Wrangler → Reload Images**
:Shortcut:        **Alt-R**
Reload all of the images used in the node tree.
This lets you reload the images without using the Image Editor.

## Copy Settings

Section anchor. ^rst-5ebbe34bade5be05

**UI reference**
:Menu:      **Node Wrangler → Copy to Selected → Settings from Active**
:Shortcut:  **Shift-C**
Copy the settings of the active node to all selected nodes of the same type.

Reference anchor: `bpy.ops.node.nw_reset_nodes`. ^rst-f701119d49841554

## Reset Nodes

Section anchor. ^rst-f6b23fc1382536d0

**UI reference**
:Menu:      **Node → Reset Nodes**
:Shortcut:  **Backspace**
Revert the settings of the selected nodes to default while maintaining connections.

## Copy Label

Section anchor. ^rst-e6702ad14ec404dd

**UI reference**
:Menu:      **Node Wrangler → Copy to Selected → Copy Label**
:Shortcut:  **Shift-V**, **Shift-C**
Copy custom labels to all of the selected nodes. You can copy them from the active node (**Shift-V**),
from the nodes that are linked to the selected ones, or from the names of the sockets that the selected nodes
are linked to.
**Shift-C** will bring up a submenu with all available options.

## Clear Label

Section anchor. ^rst-998e8652df45ed88

**UI reference**
:Menu:      **Node Wrangler → Clear Label**
:Shortcut:  **Alt-L**
Clear the custom labels of selected nodes and revert them back to their default node names.

## Modify Labels

Section anchor. ^rst-20cb6aad4fd92762

**UI reference**
:Menu:      **Node Wrangler → Modify Labels**
:Shortcut:  **Shift-Alt-L**
Batch rename the custom labels of selected nodes. You can add text to the beginning and the end and replace parts
of the text.

## Add Texture Setup

Section anchor. ^rst-f71b3f338ec6e42f

**UI reference**
:Compatibility:   **Shader**
:Menu:            **Node Wrangler → Add Texture Setup**
:Shortcut:        **Ctrl-T**
Add a setup of a texture node, Texture Coordinate, and Mapping nodes to any shader node.
If you select a texture node, it will only add the Texture Coordinate and Mapping nodes.
For a background shader it will add an Environment Texture node.

## Add Principled Texture Setup

Section anchor. ^rst-f27952d58f127b45

**Shader**

**UI reference**
:Compatibility:   **Shader**
:Menu:            **Node Wrangler → Add Principled Setup**
:Shortcut:        **Shift-Ctrl-T**
Add a principled texture setup from the selected texture files. Select a Principled BSDF node,
select *Add Principled Setup* from the quick access menu (or press **Shift-Ctrl-T**), and select texture files.
It automates the process of adding Image Texture nodes, loading images, selecting the appropriate Color Space,
and connecting their outputs to the Principled BSDF node.

It detects the type of textures by looking at their file names. You can edit the tags used for this matching
process in the add-on preferences.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/addons_node_node-wrangler_swap_pbr-setup.jpg).
Setting up these textures can take dozens of clicks, even with Node Wrangler's other tools.
With Principled Texture Setup, you can reduce that to a few clicks.

## Add Reroutes to Outputs

Section anchor. ^rst-62c655fe99df2ddd

**UI reference**
:Menu:      **Node Wrangler → Add Reroutes**
:Shortcut:  **Slash**
Add reroute nodes to each output of the selected nodes.

## Link Active to Selected

Section anchor. ^rst-5f8e791479e2b517

**UI reference**
:Menu:      **Node Wrangler → Link Active to Selected**
:Shortcut:  **Backslash**
Link the active node to the selected nodes based on various criteria.

**To All Selected**
Link the active node to all selected nodes. (**K**) You can force it to replace existing links.
(**Shift-K**)

**Use Node Name/Label**
Link only to the selected nodes that have the same label as the active node. (**'**) You can force it to
replace existing links. (**Shift-'**)

**Use Outputs Names**
Link only when the name of the outputs matches the name or label of the selected nodes. (**;**) You can
force it to replace existing links. (**Shift-;**) This is handy for replacing sources at the same time.
(For example, connecting outputs from Render Layer to image (multi-layer EXR) in Compositor.)

## Align Nodes

Section anchor. ^rst-aab9f63b406b678a

**UI reference**
:Menu:      **Node Wrangler → Align Nodes**
:Shortcut:  **Shift-=**
Align the selected nodes horizontally or vertically. The effect is similar to scaling nodes on an axis
(**S X 0** or **S Y 0**), but it places the nodes at an even distance.

Reference anchor: `bpy.ops.node.nw_center_nodes`. ^rst-b156194364c97eff

## Center Nodes

Section anchor. ^rst-5eab5f938d6e529c

**UI reference**
:Menu:   **Sidebar → Node Wrangler → Center Nodes**
Move selected nodes to the center of the node editor.

## Select within Frame (Parent/Children)

Section anchor. ^rst-76c362d5c78d3f9c

- **]** -- Select all direct child nodes of the selected frame.
- **[** -- Select the direct parent frame node of the selected nodes.

## Detach Outputs

Section anchor. ^rst-022939f4ff4a2943

**UI reference**
:Menu:      **Node Wrangler → Detach Outputs**
:Shortcut:  **Shift-Alt-D**
Detach the selected node's outputs while leaving linked inputs intact.

Reference anchor: `bpy.ops.node.add_image`. ^rst-802a6e0189966052

## Add Multiple Images

Section anchor. ^rst-2de80d77d2ffcb88

**UI reference**
:Compatibility:   **Compositor** **Shader**
:Menu:            **Add → Input** for **Compositor**,
or **Add → Texture** for **Shader**

Select multiple images and add a node for each image.
(Useful for importing multiple render passes or renders for image stacking.)

Reference anchor: `bpy.ops.node.nw_add_sequence`. ^rst-c6615f0b006b5ce4

## Add Image Sequence

Section anchor. ^rst-5112f34d4c591a52

**UI reference**
:Compatibility:   **Compositor** **Shader**
:Menu:            **Add → Input Add Image Sequence** for **Compositor**,
or **Add → Texture Add Image Sequence** for **Shader**

Add an Image Sequence by only selecting one image from a sequence of image files.
It will automatically detect the length of the sequence and set the node appropriately.

**Relative Path**
Sets the file path to be relative to the currently opened blend-file.
See [files-blend-relative_paths](../files/blend/open_save.md#^rst-8b56efee114c5ecc).
**Start Frame**
Global starting frame of the movie/sequence, assuming first picture has a #1.

---

[Reference library index](../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/addons/node_wrangler.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/addons/node_wrangler.html)
