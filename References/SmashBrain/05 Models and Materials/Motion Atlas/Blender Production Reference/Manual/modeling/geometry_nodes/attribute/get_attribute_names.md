---
title: "Get Attribute Names Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/attribute/get_attribute_names.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/attribute/get_attribute_names.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/attribute/get_attribute_names.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Get Attribute Names
Reference anchor: `bpy.types.GeometryNodeGetAttributeNames`. ^rst-7e3f925fe0b2322c

# Get Attribute Names Node

Section anchor. ^rst-c077921031dd57ca

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeGetAttributeNames.webp).
> Figure option: :align: right
> Figure option: :alt: Get Attribute Names node.
The *Get Attribute Names* node outputs the names of attributes stored on a
geometry as a list of strings.

The list can be filtered by attribute data type and domain.

## Inputs

Section anchor. ^rst-91a080332db7fa43

**Geometry**
Geometry to inspect for attributes.

### Filter Data Type

Section anchor. ^rst-2937bbd952ac28d1

**Data Type**
Data type of attributes to include in the output list.

### Filter Domain

Section anchor. ^rst-cae9b656375d8085

**Domain**
Attribute domain to include in the output list.

## Properties

Section anchor. ^rst-a33b34c065249ebd

**Component**
Geometry component to inspect for attributes.

## Outputs

Section anchor. ^rst-bf8c7535ad208cb9

**Names**
List of attribute names matching the selected filters.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/attribute/get_attribute_names.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/attribute/get_attribute_names.html)
