---
title: "Viewport Transform Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/input/scene/viewport_transform.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/input/scene/viewport_transform.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/input/scene/viewport_transform.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Viewport Transform
Reference anchor: `bpy.types.GeometryNodeViewportTransform`. ^rst-2fc5251af8d3822f

# Viewport Transform Node

Section anchor. ^rst-cbe6d60a28acf001

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeViewportTransform.webp).
> Figure option: :align: right
> Figure option: :alt: Viewport Transform node.
The *Viewport Transform* node retrieves the view direction and location of the [3D Viewport](../../../../editors/3dview/index.md).

**Note**
This node can only be used in the [Tool context](../../tools.md#^rst-ae0e9531332d51a2).

## Inputs

Section anchor. ^rst-eaf6780b0f39b54f

This node has no inputs.

## Outputs

Section anchor. ^rst-9e0305aa5a12436f

**Projection**
The 3D Viewport's perspective or orthographic projection matrix.
**View**
The view direction and location of the 3D viewport.
**Is Orthographic**
Whether the viewport is using orthographic projection.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/input/scene/viewport_transform.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/input/scene/viewport_transform.html)
