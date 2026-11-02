---
title: "Store Named Attribute Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/attribute/store_named_attribute.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/attribute/store_named_attribute.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/attribute/store_named_attribute.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Store Named Attribute
Reference anchor: `bpy.types.GeometryNodeStoreNamedAttribute`. ^rst-9ba1e3cb12272c35

# Store Named Attribute Node

Section anchor. ^rst-0fca07960eaaf447

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeStoreNamedAttribute.webp).
> Figure option: :align: right
> Figure option: :alt: Store Named Attribute node.
The *Store Named Attribute* node stores the result of a field on a geometry
as an attribute with the specified name. If the attribute already exists, the data
type and domain will be updated to the values chosen in the node.
However, keep in mind that the domain and data type of [geometry-nodes_builtin-attributes](../attributes_reference.md#^rst-3a6ae89b37bafd76)
cannot be changed.

Compared with the [Capture Attribute Node](capture_attribute.md), this node basically
does the same thing, but the attribute gets a name instead of an anonymous reference.
For reusing the data in the same node tree, the *Capture Attribute* node might be preferable
since it does not create the chance for name conflicts in the input geometry.

**Note**
If the input geometry contains multiple geometry component types, the attribute will be
created on each component that has the chosen domain.

## Inputs

Section anchor. ^rst-35f89338c25ee025

**Geometry**
Standard geometry input.

**Selection**
A boolean field input for each element indicating whether to store the attribute value for the given index.
If the attribute does not exist, unselected parts are filled with zero values;
otherwise, only the selected parts are filled.

**Value**
The input field to evaluate.

**Name**
The name to give the stored data.

## Properties

Section anchor. ^rst-bb8bddb70783a01d

**Data Type**
The [data type](../attributes_reference.md#^rst-633b14f2afe27db7) used for the evaluated data.

**Domain**
Which [attribute domain](../attributes_reference.md#^rst-61216617675fb2cb) to store the evaluated data on.

## Outputs

Section anchor. ^rst-7bb5cd4d1df8b1e3

**Geometry**
Standard geometry output.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/attribute/store_named_attribute.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/attribute/store_named_attribute.html)
