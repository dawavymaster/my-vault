---
title: "Evaluate at Index Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/utilities/field/evaluate_at_index.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/field/evaluate_at_index.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/field/evaluate_at_index.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Evaluate at Index
Reference anchor: `bpy.types.GeometryNodeFieldAtIndex`. ^rst-c120c1666f60843c

# Evaluate at Index Node

Section anchor. ^rst-600b5666b8f05e07

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeFieldAtIndex.webp).
> Figure option: :align: right
> Figure option: :alt: Evaluate at Index Node.
The *Evaluate at Index* node allows accessing data of other elements in the context geometry.
It is similar to the [Sample Index Node](../../geometry/sample/sample_index.md).
The main difference is that this node does not require a geometry input, because the geometry
from the [field context](../../fields.md#^rst-8964fda5f16e3bd1) is used.

This node is also similar to the [Evaluate on Domain Node](evaluate_on_domain.md) node,
except that the value to retrieve from the specified domain is specified by an index rather than
an automatic domain interpolation.

## Inputs

Section anchor. ^rst-45e3479462aab11c

**Index**
The [index](../../geometry/read/input_index.md) of the element in the selected domain
to retrieve data from, i.e. "the fourth face", or "the first control point".

**Value**
The field to retrieve data from.

## Properties

Section anchor. ^rst-fe07e2dbda87b713

**Domain**
The [attribute domain](../../attributes_reference.md#^rst-61216617675fb2cb) used for evaluation of the *Value* input.
This is useful because it can be a different domain than the domain from the
[field context](../../fields.md#^rst-8964fda5f16e3bd1), i.e. to choose a vertex for each face.

## Output

Section anchor. ^rst-ab23b99bcd6f31bc

**Value**
The value of the input field at the given index.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/field/evaluate_at_index.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/utilities/field/evaluate_at_index.html)
