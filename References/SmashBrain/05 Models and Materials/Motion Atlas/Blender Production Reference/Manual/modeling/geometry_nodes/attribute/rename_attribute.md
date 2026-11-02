---
title: "Rename Attribute Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/attribute/rename_attribute.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/attribute/rename_attribute.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/attribute/rename_attribute.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Rename Attribute
Reference anchor: `bpy.types.GeometryNodeRenameAttribute`. ^rst-a2c3cd6b0ee031ed

# Rename Attribute Node

Section anchor. ^rst-0c1c7aeb6b9162f4

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeRenameAttribute.webp).
> Figure option: :align: right
> Figure option: :alt: Rename Attribute node.
The *Rename Attribute* node renames an existing attribute or modifies the prefix
of multiple attributes on a geometry.

This is useful for reorganizing attribute names, resolving conflicts, or preparing
attributes for use in other nodes that expect specific naming conventions.

## Inputs

Section anchor. ^rst-eaf6780b0f39b54f

**Geometry**
Standard geometry input.

**Mode**
Determines how attributes are renamed.

- :Single: Renames a single attribute using the provided names.
- :Prefix: Renames multiple attributes by replacing or adding a prefix.

**Old**
The name or prefix of the attribute(s) to be renamed.

  - In *Single* mode, this is the exact attribute name.
  - In *Prefix* mode, this is the prefix to search for.

**New**
The new name or prefix for the attribute(s).

  - In *Single* mode, this is the new attribute name.
  - In *Prefix* mode, this replaces the matched prefix.

**Overwrite**
Allows renaming even if the destination name already exists.

  - When disabled, the operation will skip attributes that would conflict with existing names.
  - When enabled, existing attributes with the target name are overwritten.

## Outputs

Section anchor. ^rst-348f796e7ce17104

**Geometry**
Standard geometry output with renamed attributes applied.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/attribute/rename_attribute.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/attribute/rename_attribute.html)
