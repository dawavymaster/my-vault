---
title: "Named Attribute Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/geometry/read/named_attribute.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/read/named_attribute.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/read/named_attribute.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Named Attribute
Reference anchor: `bpy.types.GeometryNodeInputNamedAttribute`. ^rst-85ce690b6d6a74c0

# Named Attribute Node

Section anchor. ^rst-bd37b553781dd931

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeInputNamedAttribute.webp).
> Figure option: :align: right
> Figure option: :alt: Named Attribute node.
The *Named Attribute* node outputs the data of an attribute based on the
context of where it is connected (the [field-context](../../fields.md#^rst-8964fda5f16e3bd1)).

## Inputs

Section anchor. ^rst-063e38d98d6ffe50

**Name**
The name of the attribute to read.

## Properties

Section anchor. ^rst-1dd00a087c43e303

**Data Type**
The [data type](../../attributes_reference.md#^rst-633b14f2afe27db7) used for the retrieved data.
[geometry-nodes-attribute-search](../../inspection.md#^rst-686edb0049fa3b37) can be used to give a basic list of possible
attribute names and data types. When a value is chosen from the search menu, the data
type is set to automatically choose the data type from the geometry nodes result.

## Outputs

Section anchor. ^rst-9327edf4fa2dc434

**Attribute**
The attribute data stored on the geometry.

**Exists**
True if the attribute accessed by the node is present in the connected context.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/read/named_attribute.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/geometry/read/named_attribute.html)
