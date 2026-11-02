---
title: "Field to List Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/utilities/list/field_to_list.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/list/field_to_list.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/list/field_to_list.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Field to List
Reference anchor: `bpy.types.GeometryNodeFieldToList`. ^rst-a808d647d43331f7

# Field to List Node

Section anchor. ^rst-2e574eba8843b91a

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeFieldToList.webp).
> Figure option: :align: center
> Figure option: :alt: Field to List node.
The *Field to List* node evaluates one or more fields and converts their values into lists.

Each field is evaluated for every element in the current context, and the
resulting values are collected into a list. This is useful when working with
nodes that operate on lists rather than fields.

## Inputs

Section anchor. ^rst-eaf6780b0f39b54f

**Field Inputs**
One or more field inputs to evaluate.
Additional fields can be added in the node properties.

## Properties

Section anchor. ^rst-a02d65067e7aa069

### Items

Section anchor. ^rst-e92098a04677daf5

A list of all input fields to be evaluated.

Each item definition creates a corresponding list output.

**Socket Type**
The data type of the field to evaluate and the generated list values.

## Outputs

Section anchor. ^rst-6f890506f1209385

Each field defined in the node properties creates a corresponding list output.

The output list contains the evaluated value of the field for every element in
the current context.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/list/field_to_list.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/utilities/list/field_to_list.html)
