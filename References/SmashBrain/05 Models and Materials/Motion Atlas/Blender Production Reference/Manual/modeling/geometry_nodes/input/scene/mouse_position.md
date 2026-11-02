---
title: "Mouse Position Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/input/scene/mouse_position.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/input/scene/mouse_position.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/input/scene/mouse_position.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Mouse Position
Reference anchor: `bpy.types.GeometryNodeToolMousePosition`. ^rst-40fc5f13663944f0

# Mouse Position Node

Section anchor. ^rst-ea5012455243fe9b

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeToolMousePosition.webp).
> Figure option: :align: right
> Figure option: :alt: Mouse Position node.
The *Mouse Position* node returns information about the mouse cursor
such as its position and the [region's](../../../../interface/window_system/regions.md) dimensions.

**Tip**
When using this node, enable [Wait for Click](../../../../editors/geometry_node.md#^rst-6a32a7166e6a45f5).
to wait for a mouse click input (**LMB**) before running the operator from a menu.

**Note**
This node can only be used in the [Tool context](../../tools.md#^rst-ae0e9531332d51a2).

## Inputs

Section anchor. ^rst-e74ada6439f09ea8

This node has no inputs.

## Outputs

Section anchor. ^rst-e06a9937a4631baf

**Mouse X**
The region-space mouse X location, in pixels, increasing from 0 at the left.
**Mouse Y**
The region-space mouse Y location, in pixels, increasing from 0 at the bottom.
**Region Width**
The total X size of the [region](../../../../interface/window_system/regions.md) in pixels.
**Region Height**
The total Y size of the [region](../../../../interface/window_system/regions.md) in pixels.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/input/scene/mouse_position.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/input/scene/mouse_position.html)
