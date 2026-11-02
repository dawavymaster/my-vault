---
title: "Data Properties"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/properties/data.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/properties/data.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/properties/data.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Data Properties

Section anchor. ^rst-4a17555e7dcc98b4

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_properties_data_panel.png).
> Figure option: :align: right
Grease Pencil Object Data.

**Grease Pencil**
The Grease Pencil [data-block menu](../../interface/controls/templates/data_block.md#^rst-00f0f25bd9d2ab5a) can be used to link the data between objects.

## [Layers](layers.md)

Section anchor. ^rst-d2c9cd28c728d7c1

Strokes can be grouped in 2D layers, a special Grease Pencil layers
that help to organize the drawing order and visibility of the strokes.
Layers can be organized into layer groups.

## [Onion Skinning](onion_skinning.md)

Section anchor. ^rst-8331e6146e09710e

Onion skinning is used in animation to see several frames at once and make decisions or
edits based on how the previous/next frames are drawn.

## [Settings](strokes.md)

Section anchor. ^rst-e4f3d38adde50027

General settings for Grease Pencil strokes.

Reference anchor: `bpy.types.AttributeGroupGreasePencil`. ^rst-84379a22f1e9ce66

## Attributes

Section anchor. ^rst-473eeefc74f927e1

Layers can store [Custom Attributes](../../modeling/geometry_nodes/attributes_reference.md).
The attributes are stored on the [Layer](../../modeling/geometry_nodes/attributes_reference.md#^rst-61216617675fb2cb) domain.

For example, the [Layer Adjustments](layers.md#^rst-ed5eb1439ace4f4e) are stored as layer attributes.

**Attributes**
[List view](../../interface/controls/templates/list_view.md#^rst-30b0b2b861105e66) of all the attributes stored on the layers.

**Name**
Name of the layer attribute.

**Data Type**
The [Data Type](../../modeling/geometry_nodes/attributes_reference.md#^rst-633b14f2afe27db7) of the attribute.

## [Vertex Groups](../../modeling/meshes/properties/vertex_groups/index.md)

Section anchor. ^rst-6752d55271e617fe

Vertex groups can be used to assign a group or weighted group to some operator.
An object can have several weight groups and can be assigned in
[Weight Paint Mode](../modes/weight_paint/index.md).

## [Custom Properties](../../files/custom_properties.md#^rst-180c031bb6ccd1fb)

Section anchor. ^rst-4efa77f7ab40c6e2

Create and manage your own properties to store data in the Grease Pencil's data-block.

**Contents**
> Contents option: :maxdepth: 2
> Contents option: :hidden:
- [Layers](layers.md)
- [Onion Skinning](onion_skinning.md)
- [Settings](strokes.md)

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/properties/data.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/properties/data.html)
