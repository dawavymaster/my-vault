---
title: "Curve Circle Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/curve/primitives/curve_circle.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/primitives/curve_circle.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/primitives/curve_circle.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Curve Circle
Reference anchor: `bpy.types.GeometryNodeCurvePrimitiveCircle`. ^rst-487b3bf219046aac

# Curve Circle Node

Section anchor. ^rst-8fdc3dfe94111d74

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeCurvePrimitiveCircle.webp).
> Figure option: :align: right
> Figure option: :alt: Circle Node.
The *Curve Circle* node generates a poly spline circle.

## Inputs

Section anchor. ^rst-2ed1e4a9e04347c9

**Resolution**
Number of edges on the circle.

**Radius**
The radius of the circle.

**Point 1, Point 2, Point 3**
The three points on the circle.
The order of the points determines the direction (clockwise or counterclockwise) of the circle.

**Note**
Because of the finite resolution, the three points do not necessarily lie on the generated curve.

## Properties

Section anchor. ^rst-fe07e2dbda87b713

**Mode**
**:Points:**
The position and radius of the circle are determined by three points.
The center of the circle is also given as an output.
If the three points lie on one line, no geometry is generated.
**:Radius:**
The circle is determined by the radius.

## Outputs

Section anchor. ^rst-6d41f437e423d226

**Curve**
Poly spline generated from the inputs.

**Center**
The center of the circle defined by the three points.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/primitives/curve_circle.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/curve/primitives/curve_circle.html)
