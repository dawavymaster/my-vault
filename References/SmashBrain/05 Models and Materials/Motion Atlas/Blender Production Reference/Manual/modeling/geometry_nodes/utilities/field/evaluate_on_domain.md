---
title: "Evaluate on Domain Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/utilities/field/evaluate_on_domain.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/field/evaluate_on_domain.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/field/evaluate_on_domain.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Evaluate on Domain
Reference anchor: `bpy.types.GeometryNodeFieldOnDomain`. ^rst-477a64bd93b8522c

# Evaluate on Domain Node

Section anchor. ^rst-3378ee3983dbad21

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeFieldOnDomain.webp).
> Figure option: :align: right
> Figure option: :alt: Evaluate on Domain Node.
The *Evaluate on Domain* allows evaluating a field for a different [attribute domain](../../attributes_reference.md#^rst-61216617675fb2cb)
than the domain from the [field context](../../fields.md#^rst-8964fda5f16e3bd1). For example, the face index could be used instead
of the face corner index, when setting the values of a [UV Map](../../../../glossary/index.md#^rst-41c43d8f0e1a0e27)

**Note**
This node is not necessary to retrieve data from other attribute domains; that is done automatically.
Its utility comes from the fact that it's possible to control *when* the domain interpolation happens.
Normally, input nodes interpolate their data to the current context's domain as soon as they create
their output.

**Tip**
It may be preferable to use this node over the [Capture Attribute Node](../../attribute/capture_attribute.md),
since it allows using a specific attribute domain without requiring a geometry socket input,
which allows creating more reusable node groups.

**See also**
The method of retrieving data from another domain is somewhat similar to the
[Evaluate at Index Node](evaluate_at_index.md).

## Inputs

Section anchor. ^rst-3abad8c0b7141b5b

**Value**
The field to evaluate on the chosen attribute domain.

## Properties

Section anchor. ^rst-2dfeacc64da3dc7f

**Domain**
The [attribute domain](../../attributes_reference.md#^rst-61216617675fb2cb) used for evaluation of the *Value* input.

## Output

Section anchor. ^rst-b8c34c326f87f2b3

**Value**
The values from the input, evaluated on the chosen domain, then interpolated to the domain from
the [field context](../../fields.md#^rst-8964fda5f16e3bd1).

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/field/evaluate_on_domain.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/utilities/field/evaluate_on_domain.html)
