---
title: "Merge Layers Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/grease_pencil/operations/merge_layers.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/grease_pencil/operations/merge_layers.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/grease_pencil/operations/merge_layers.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Merge Layers
Reference anchor: `bpy.types.GeometryNodeMergeLayers`. ^rst-47e04b965e644f97

# Merge Layers Node

Section anchor. ^rst-9091896b961e27e3

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeMergeLayers.webp).
> Figure option: :align: right
> Figure option: :alt: Merge Layers node.
Combines multiple [Grease Pencil Layers](../../../../grease_pencil/properties/layers.md) into a single layer.

**See also**
[Merge Layers Operator](../../../../grease_pencil/properties/layers.md#^rst-c439e5e445eb0d3b)
## Inputs

Section anchor. ^rst-eaf6780b0f39b54f

**Grease Pencil**
The Grease Pencil object with multiple layers to combine.
**Selection**
Operate of a subset of layers by setting the field layer index value to *true*.
By default, all layers are selected.
**Mode**
Determines how to choose which layers are merged.

- :By Name: Combine all layers which have the same name.
- :By Group ID: Provide a custom group ID for each layer and all layers with the same ID will be merged into one.
**Group ID**
The index numbers of the layer to be merged.
This input is only visible when using *By Group ID* Mode.

## Outputs

Section anchor. ^rst-cbd295bca3cd25dc

**Grease Pencil**
The Grease Pencil object with combined layers.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/grease_pencil/operations/merge_layers.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/grease_pencil/operations/merge_layers.html)
