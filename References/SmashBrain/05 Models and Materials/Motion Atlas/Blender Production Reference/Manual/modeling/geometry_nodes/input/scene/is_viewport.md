---
title: "Is Viewport Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/input/scene/is_viewport.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/input/scene/is_viewport.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/input/scene/is_viewport.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Is Viewport
Reference anchor: `bpy.types.GeometryNodeIsViewport`. ^rst-36c91131ecb70e77

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/input/scene/is_viewport.rst#L3).

# Is Viewport Node

Section anchor. ^rst-4d82c2d67c626f3e

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeIsViewport.webp).
> Figure option: :align: right
> Figure option: :alt: Is Viewport Node.
The *Is Viewport* node outputs whether the node tree is being evaluated for an
interactive viewport rather than for a final render.

This can be used to switch between different parts of a node tree depending on
the evaluation context. For example, computationally expensive operations can
be replaced with simpler alternatives while working interactively, while the
full-quality result is used for the final render.

In Geometry Nodes, the output is true when the node tree is evaluated for the
3D Viewport. In the Compositor, it is true when evaluated by the
[Viewport Compositor](../../../../editors/3dview/display/shading.md#^rst-c5b988e7017143fb).
For a final render, the output is false.

## Inputs

Section anchor. ^rst-fdc0005dfe786d91

This node has no inputs.

## Outputs

Section anchor. ^rst-366d8d5ae34debe0

**Is Viewport**
Boolean value indicating whether the node tree is being evaluated for an
interactive viewport.

## Example

Section anchor. ^rst-6a24a4ce53615b1f

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_is_viewport_example.jpg).
Using *Is Viewport* to switch between lower and higher quality geometry.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/input/scene/is_viewport.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/input/scene/is_viewport.html)
