---
title: "Interpolate Curves Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/curve/operations/interpolate_curves.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/operations/interpolate_curves.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/operations/interpolate_curves.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Interpolate Curves
Reference anchor: `bpy.types.GeometryNodeInterpolateCurves`. ^rst-69a54b2f3c29ae82

# Interpolate Curves Node

Section anchor. ^rst-9848fb0ee0404ef1

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeInterpolateCurves.webp).
> Figure option: :align: right
> Figure option: :alt: Interpolate Curves node.
Generate new curves on points by interpolating between existing curves.
This is useful to have a smaller set of original curves to make editing easier and faster
while still generating high-density curves for the viewport or a final render.

## Inputs

Section anchor. ^rst-b5966dcc54711a53

**Guide Curves**
Base curves that new curves are interpolated between.
**Guide Up**
Optional up vector that is typically a surface normal. Supplying an up vector will improve
the quality of the interpolation, making it aware of the surface shape which it otherwise
wouldn't have a way to know about.

**Tip**
In a typical "child hair" generation setup, this up direction is retrieved with a combination
of the [Sample UV Surface Node](../../mesh/sample/sample_uv_surface.md) using the same geometry
that the points were distributed on, and the [Normal Node](../../geometry/read/normal.md).

**Guide Group ID**
Splits guides into separate groups. New curves interpolate existing curves from a single group.
This input can be useful for generating hair parts by stopping curves in different sections
(with different group IDs) from affecting each other.
**Points**
The positions of the first root control points of the newly generated interpolated curves.
**Points Up**
Optional up vector that is typically a surface normal.
**Point Group ID**
The curve group to interpolate in.
**Max Neighbors**
Maximum amount of close guide curves that are taken into account for interpolation.

## Outputs

Section anchor. ^rst-b1d4c860aaae23f9

**Curves**
The guide curves with interpolated curves.
**Closest Index**
Index of the closest guide curve for each generated curve.

**Note**
Internally this node mixes the data from multiple guide curves, with the maximum number
of sources depending on the *Max Neighbors* input. This output is only the index of the curve
with the largest weight.

**Closest Weight**
Weight of the closest guide curve for each generated curve.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/operations/interpolate_curves.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/curve/operations/interpolate_curves.html)
