---
title: "Compositor"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/compositor.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/compositor.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/compositor.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../README.md) and [full license](../../LICENSE.txt).

**Source index terms:** Editors; Compositor
# Compositor

Section anchor. ^rst-01af31fcb7cf4776

The Compositor lets you manage [nodes](../interface/controls/nodes/index.md)
for compositing.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_distort_map-uv_example-2.png).
Nodes in the Compositor.

The use of the Compositor is explained in [Compositing](../compositing/index.md).

## Interface

Section anchor. ^rst-310a7d3b41fd8832

### Header

Section anchor. ^rst-3f86bbb9160b8090

Reference anchor: `bpy.ops.node.new_compositing_node_group`. ^rst-104d23d6013177b1

**Node Tree**
Chooses which node group (compositor node tree) to display and edit.
Each [Scene](../scene_layout/scene/index.md) can have its own compositor node tree.
You can also create and switch to custom node groups for reuse.

**[icon omitted: pinned] Pinned**
When enabled, the editor always displays the selected node tree, regardless of the active scene.
This is useful when working with multiple scenes but wanting to keep the compositor focused on one node tree.

Reference anchor: `bpy.types.SpaceNodeEditor.show_gizmo`. ^rst-f37f2350da06807c

#### Gizmos

Section anchor. ^rst-c498056d2aeae86b

Controls the display of gizmos in the Compositor.

Clicking [icon omitted: gizmo] (Show Gizmos) toggles all gizmos in the Compositor
The drop-down button displays a popover with more detailed settings,
which are described below.

### Viewport Gizmos
Reference anchor: `bpy.types.SpaceNodeEditor.show_gizmo_active_node`. ^rst-cb28662db10175cf

**Active Node**
Display interactive gizmos for the active node, allowing supported
properties to be adjusted directly in the Node Editor.

See [Node Gizmos](../compositing/usage.md#^rst-96ce3f8e2a0783bc) for more information.

### Asset Shelf

Section anchor. ^rst-9cbba785abebe1d4

The *Asset Shelf* provides quick access to compositor node assets, allowing users to drag and drop
predefined node setups directly into the compositor workspace.
Any node group marked as an asset will appear here automatically.

Located at the bottom of the editor, the shelf offers a compact and easily accessible interface for
inserting and organizing compositor assets. Compared to the
[Asset Browser](asset_browser.md), it integrates more seamlessly into the
compositing workflow and can be shown or hidden as needed.

The Asset Shelf helps users:

- Quickly build node setups using reusable assets.
- Explore common compositing techniques and effects.
- Work entirely within Blender for post-processing.

The Asset Shelf can be toggled on or off from the compositor editor's header.

---

[Reference library index](../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/compositor.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/compositor.html)
