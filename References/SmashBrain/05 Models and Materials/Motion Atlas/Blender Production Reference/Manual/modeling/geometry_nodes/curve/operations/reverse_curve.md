---
title: "Reverse Curve Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/curve/operations/reverse_curve.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/operations/reverse_curve.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/operations/reverse_curve.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Reverse Curve
Reference anchor: `bpy.types.GeometryNodeReverseCurve`. ^rst-aaac3bdf7ab0eda8

# Reverse Curve Node

Section anchor. ^rst-7f48ef35b5c02459

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeReverseCurve.webp).
> Figure option: :align: center
> Figure option: :alt: Reverse Curve node.
The *Reverse Curve* node swaps the start and end of splines.
The shape of the splines is not changed.

**Tip**
When used on the *Profile* input of the [Curve to Mesh Node](curve_to_mesh.md),
this node fill flip the normals of the resulting mesh.

## Inputs

Section anchor. ^rst-4625dd8b214bedbb

**Curve**
Standard geometry input.

**Selection**
Whether or not to change the direction of each spline. True values mean the direction will be changed,
false values mean the spline will be unaffected.

## Outputs

Section anchor. ^rst-9327edf4fa2dc434

**Curve**
Standard geometry output.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/operations/reverse_curve.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/curve/operations/reverse_curve.html)
