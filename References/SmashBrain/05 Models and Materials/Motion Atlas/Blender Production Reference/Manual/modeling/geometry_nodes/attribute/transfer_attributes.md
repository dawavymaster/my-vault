---
title: "Transfer Attributes Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/attribute/transfer_attributes.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/attribute/transfer_attributes.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/attribute/transfer_attributes.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Transfer Attributes
Reference anchor: `bpy.types.GeometryNodeTransferAttributes`. ^rst-40b735b0cde59c16

# Transfer Attributes Node

Section anchor. ^rst-cc22ab51633a9360

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeTransferAttributes.webp).
> Figure option: :align: right
> Figure option: :alt: Transfer Attributes node.
The *Transfer Attributes* node copies attributes from a source geometry to a
target geometry.

Attributes are matched by name and transferred between elements using ID
fields. If an element on the target has an ID that matches an element on the
source, the corresponding attribute value is copied to the target.

This is useful for transferring a dynamic set of attributes between geometries,
especially when the geometries have matching topology, custom element IDs, or
attributes with different data types.

The target geometry topology is not changed. Only top-level attributes are
transferred; nested instances are ignored.

## Inputs

Section anchor. ^rst-fdc0005dfe786d91

**Target**
Geometry to receive the transferred attributes.

**Target Point ID**
ID field used to match points on the target geometry.

**Target Edge ID**
ID field used to match edges on the target geometry.

**Target Face ID**
ID field used to match faces on the target geometry.

**Target Corner ID**
ID field used to match face corners on the target geometry.

**Target Curve ID**
ID field used to match curves on the target geometry.

**Target Instance ID**
ID field used to match instances on the target geometry.

**Source**
Geometry to copy attributes from.

**Source Point ID**
ID field used to match points on the source geometry.

**Source Edge ID**
ID field used to match edges on the source geometry.

**Source Face ID**
ID field used to match faces on the source geometry.

**Source Corner ID**
ID field used to match face corners on the source geometry.

**Source Curve ID**
ID field used to match curves on the source geometry.

**Source Instance ID**
ID field used to match instances on the source geometry.

**Pattern Mode**
How attribute name patterns are interpreted.

**:Exact:**
Transfers attributes whose names exactly match the listed names.
**:Wildcard:**
Transfers attributes whose names match the listed patterns.

Patterns may contain a single wildcard character (`*`).

**Attribute Names**
List of attribute names or patterns to transfer.

When using *Wildcard* mode, a single wildcard character (`*`) can be
used in each pattern.

**Exclude Names**
Inverts the attribute name list.

When enabled, all attributes except those matching the listed names or
patterns are transferred.

## Outputs

Section anchor. ^rst-cb39cae5402cfadc

**Target**
Target geometry with the transferred attributes.

**Transferred Names**
List of names of attributes that were transferred.

Internal attributes are not included.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/attribute/transfer_attributes.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/attribute/transfer_attributes.html)
