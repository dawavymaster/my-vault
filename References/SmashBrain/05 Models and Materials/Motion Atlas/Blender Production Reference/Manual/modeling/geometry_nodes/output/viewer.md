---
title: "Viewer Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/output/viewer.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/output/viewer.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/output/viewer.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Viewer
Reference anchor: `bpy.types.GeometryNodeViewer`. ^rst-d7aaa9ee2554df7d

# Viewer Node

Section anchor. ^rst-6146e1d09c720738

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeViewer.webp).
> Figure option: :align: right
> Figure option: :alt: The Viewer node.
The *Viewer* node allows viewing data from inside a geometry node group in both the
[Spreadsheet Editor](../../../editors/spreadsheet.md) and the 3D Viewport.

Any geometry or attribute connected to the viewer can be visualized in the viewport,
and its evaluated attribute values can be inspected in the spreadsheet.
Other data can also be viewed and inspected such as scalar values and grids by showing them in the spreadsheet.

**Note**
The *Viewer* node cannot be used in the [Tool context](../tools.md#^rst-ae0e9531332d51a2)—only in the *Modifier* context.

## Usage

Section anchor. ^rst-85459027633364be

### Activation and Deactivation

Section anchor. ^rst-3a1a9e4826826e18

Use **Shift-Ctrl-LMB** on any node or socket to connect it to the active viewer.

Reference anchor: `bpy.types.SpaceView3D.show_viewer`. ^rst-abae1f4832403e0e

In the viewport *View* menu, the *Viewer Node* option can toggle the visibility of
all viewer visualizations, allowing you to compare the evaluated result with the final object output.

### Keyboard Shortcuts

Section anchor. ^rst-462a536887ee40a3

The Viewer node system provides shortcuts to quickly assign and activate viewers:

- **Assign Shortcut** (**Ctrl-1**, **Ctrl-2**, etc.):
Select a viewer node and press a shortcut to assign it to that number.
The assigned number appears in the upper-right corner of the node.
- **Activate Viewer** (**1**, **2**, etc.):
Press the assigned number key to activate the corresponding viewer node.

**Note**
Only number keys (**1** - **9**) are supported.

### Viewing Single Socket Values

Section anchor. ^rst-2fb286a484198ab5

In addition to using the Viewer node, single-value sockets can display their evaluated values
directly within the node editor.
When enabled, the current evaluated value is shown beside the socket input, making it easy
to inspect and debug data flow without connecting a Viewer node.

This feature is available for scalar and small data types, such as *Float*, *Integer*, *Boolean*, or *Vector* sockets.

When viewing data-block values, the Viewer node displays the data-block's name along with its
icon, making it easy to identify the referenced data-block.

For [Collections](../../../scene_layout/collections/index.md), the assigned
[color tag](../../../scene_layout/collections/introduction.md#^rst-7b4d46a3e6cb05bf) is also displayed.

The displayed values update interactively as the node tree evaluates or parameters change.

**Note**
Complex data types such as geometry or grids cannot be previewed this way and must be visualized
using the Viewer node or the Spreadsheet Editor.

### Attribute Field Visualization

Section anchor. ^rst-4f636bd873cbf69d

When the Viewer node has both a *Geometry* and a field input connected,
the values can be visualized directly in the 3D Viewport via the
[Viewer Overlay](../../../editors/3dview/display/overlays.md#^rst-5b573211e4923ebc).

The attribute's [domain](../attributes_reference.md#^rst-61216617675fb2cb) is determined automatically when possible.
Otherwise, the Viewer defaults to the *Face Corner* domain for meshes and the *Point* domain for curves.
The domain can also be set manually from the node's properties.

In the Spreadsheet Editor, only the columns for attributes corresponding to the currently selected domain are shown.

**Important**
The *Geometry* socket must be first.

### Pinning

Section anchor. ^rst-a71ea20de70f1496

The Viewer node can be *pinned* in the Spreadsheet Editor to keep its data visible even when it becomes inactive.
When pinned, the Spreadsheet continues showing the data from the pinned Viewer node,
regardless of changes to the active object or node selection.

## Inputs

Section anchor. ^rst-df9b6719c3876cb2

Inputs can be added by dragging a socket into the blank socket
or from the [bpy.types.NodeGeometryViewerItem](viewer.md#^rst-16ec6da32ab6a1dd) properties.

## Properties

Section anchor. ^rst-20e76cdc753625f1

**Domain**
The [attribute domain](../attributes_reference.md#^rst-61216617675fb2cb) used to evaluate the *Value* input.
The *Auto* option chooses the domain automatically based on the connected nodes.

Reference anchor: `bpy.types.NodeGeometryViewerItem`. ^rst-16ec6da32ab6a1dd

### Viewer Items

Section anchor. ^rst-35dcd4d951371ae1

**Socket Type**
The data type used to evaluate the input.
**Auto Remove**
Remove the item automatically when it is unlinked.

## Outputs

Section anchor. ^rst-642dfa62cca16420

This node has no outputs.

## Examples

Section anchor. ^rst-ca7e2f5482526b0f

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_viewer_example-1.jpg).
> Figure option: :align: center
Visualizing the Noise Texture Factor on the default cube.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_viewer_example-2.jpg).
> Figure option: :align: center
Visualizing the Index Attribute as text on the default cube.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/output/viewer.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/output/viewer.html)
