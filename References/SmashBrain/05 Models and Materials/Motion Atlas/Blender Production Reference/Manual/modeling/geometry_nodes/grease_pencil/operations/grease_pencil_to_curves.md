---
title: "Grease Pencil to Curves Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/grease_pencil/operations/grease_pencil_to_curves.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/grease_pencil/operations/grease_pencil_to_curves.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/grease_pencil/operations/grease_pencil_to_curves.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Grease Pencil to Curves
Reference anchor: `bpy.types.GeometryNodeGreasePencilToCurves`. ^rst-19b5186e2a1da3a6

# Grease Pencil to Curves Node

Section anchor. ^rst-c74260972ed513e1

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeGreasePencilToCurves.png).
> Figure option: :align: right
> Figure option: :alt: Grease Pencil to Curves node.
The *Grease Pencil to Curves* node converts each Grease Pencil layer into an instance
that contains curves.

## Inputs

Section anchor. ^rst-063e38d98d6ffe50

**Grease Pencil**
Standard Grease Pencil geometry.

**Selection**
Selects the layers to convert.

**Instances as Layers**
Create a separate curve instance for every layer.

**Tip**
This is equivalent to a [Realize Instances](../../instances/realize_instances.md)
operation after creating the curve geometry instances. This can simplify some logic later on, but
typically keeping this operation off will be much better for performance.

## Outputs

Section anchor. ^rst-366d8d5ae34debe0

**Curves**
Standard curves geometry.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/grease_pencil/operations/grease_pencil_to_curves.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/grease_pencil/operations/grease_pencil_to_curves.html)
