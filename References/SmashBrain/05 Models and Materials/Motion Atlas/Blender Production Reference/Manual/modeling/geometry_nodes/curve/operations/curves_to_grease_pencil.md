---
title: "Curves to Grease Pencil Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/curve/operations/curves_to_grease_pencil.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/operations/curves_to_grease_pencil.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/operations/curves_to_grease_pencil.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Curves to Grease Pencil
Reference anchor: `bpy.types.GeometryNodeCurvesToGreasePencil`. ^rst-25edc1ce2e73bb83

# Curves to Grease Pencil Node

Section anchor. ^rst-fcfbf75f7a3e3ed9

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeCurvesToGreasePencil.png).
> Figure option: :align: right
> Figure option: :alt: Curves to Grease Pencil node.
The *Curves to Grease Pencil* node Converts top-level curve instances into Grease Pencil layers

## Inputs

Section anchor. ^rst-17811d4e6e40dd4f

**Curves**
Either plain curves or curve instances.

**Selection**
Either a curve or instance selection.

**Instances as Layers**
Create a separate layer for each instance. If instances are used, realized curve geometry will be
ignored. Layer names will use the instance geometry name. If real curve geometry is used, a single
layer is created with the input geometry's name.

## Outputs

Section anchor. ^rst-ed94acd5cb431203

**Grease Pencil**
Standard Grease Pencil geometry.

## Examples

Section anchor. ^rst-085bacbed37214e4

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_curves_to_grease_pencil_set_radius_example.jpeg).
This example shows how to use the *Curves to Grease Pencil* node to create a Grease Pencil layer from a curve.

The *Set Curve Radius* node is used to set the radius of the Grease Pencil strokes.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/operations/curves_to_grease_pencil.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/curve/operations/curves_to_grease_pencil.html)
