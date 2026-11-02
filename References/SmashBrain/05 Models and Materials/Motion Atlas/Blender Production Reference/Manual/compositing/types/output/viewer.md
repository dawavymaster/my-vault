---
title: "Viewer Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/output/viewer.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/output/viewer.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/output/viewer.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Viewer
Reference anchor: `bpy.types.CompositorNodeViewer`. ^rst-3caeb12376c03ae8

# Viewer Node

Section anchor. ^rst-6146e1d09c720738

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeViewer.webp).
> Figure option: :align: right
> Figure option: :alt: Viewer Node.
The *Viewer* node is used to preview image data or value maps anywhere within a compositor node graph.
It is a diagnostic tool that allows users to inspect intermediate results without affecting the final output.

You can quickly assign a node to a Viewer by pressing **Shift-Ctrl-LMB** on the desired node.
To switch between multiple Viewer nodes, simply select one with **LMB**.
Only the active Viewer node (with the [icon omitted: restrict_view_off] icon in the header)
will be displayed in the backdrop or Image Editor.

**Note**
The *Viewer* node is optional. When no Viewer node exists, Blender uses the
*Group Output* node for interactive previews. Adding a Viewer node allows
previewing intermediate results without affecting the compositor's final output.

## Inputs

Section anchor. ^rst-fdc0005dfe786d91

**Image**
Outputs the result of this input directly to the viewer result.
If this socket is left unconnected, the output will be a black image.

## Outputs

Section anchor. ^rst-dd786ff9a6986d41

This node has no output sockets.

## Usage

Section anchor. ^rst-0029f5f7065520cb

### Compositor Backdrop

Section anchor. ^rst-2a505418dcb56c2a

When a Viewer node is active and [bpy.types.SpaceNodeEditor.show_backdrop](../../sidebar.md#^rst-75220d8ec8f1a9fb) is enabled,
its image is displayed behind the node tree as a backdrop. This allows compositing operations
to be evaluated directly while editing the node graph.

When the active Viewer node is selected, an interactive gizmo is displayed in the backdrop
if [bpy.types.SpaceNodeEditor.show_gizmo_active_node](../../../editors/compositor.md#^rst-cb28662db10175cf) is enabled. The gizmo can be used to:

- Move the backdrop image.
- Scale the backdrop image.

These adjustments only affect how the image is displayed in the Node Editor and do not
modify the image itself or the compositor output.

Reference anchor: `bpy.ops.node.viewer_shortcut_set`. ^rst-42f1cd0f28eccfa7

Reference anchor: `bpy.ops.node.viewer_shortcut_get`. ^rst-6c2de826932ad720

### Keyboard Shortcuts

Section anchor. ^rst-c5da99cde8ddd1eb

Viewer nodes provide a quick way to toggle between different viewer nodes while compositing using keyboard shortcuts,
improving workflow efficiency when comparing outputs.

- **Assign Shortcut** (**Ctrl-1**, **Ctrl-2**, etc.):
Select a node and press a shortcut to assign it. If no Viewer node is attached, one is created and activated.
The number will be shown in the upper right part of the node to identify which shortcut is assigned.
- **Activate Node** (**1**, **2**, etc.):
Press the assigned number key to activate the node's Viewer output.

**Note: Only number keys (`1-9`) are supported.**
### Using the Image Editor

Section anchor. ^rst-5a8d540dec226520

The Viewer node allows results to be displayed in the Image Editor.
The image is facilitated in the header by selecting *Viewer Node* in the linked *Image* data-block menu.
The Image Editor will display the image from the currently selected Viewer node.

To save the image being viewed,
use **Image → Save As...**, **Alt-S** to save the image to a file.

The Image Editor also has three additional options in its header to view Images with or
without Alpha, or to view the Alpha or Z itself.
Click and holding the mouse in the Image displayed allows you to sample the values.

**See also**
For overlays specific to the Viewer node (such as text info and render guides),
see [Guides Overlays](../../../editors/image/overlays.md#^rst-e84a937f23ac0cf2).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/output/viewer.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/output/viewer.html)
