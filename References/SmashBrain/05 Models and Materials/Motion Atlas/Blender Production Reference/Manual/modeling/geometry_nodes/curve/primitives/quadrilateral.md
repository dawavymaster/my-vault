---
title: "Quadrilateral Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/curve/primitives/quadrilateral.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/primitives/quadrilateral.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/primitives/quadrilateral.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Quadrilateral
Reference anchor: `bpy.types.GeometryNodeCurvePrimitiveQuadrilateral`. ^rst-54a8cc7537eaf6cd

# Quadrilateral Node

Section anchor. ^rst-660f35158cca579c

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeCurvePrimitiveQuadrilateral.webp).
> Figure option: :alt: Quadrilateral Node.
The *Quadrilateral* node generates a polygon with four points, with different modes.

## Inputs

Section anchor. ^rst-17811d4e6e40dd4f

**Width / Bottom Width / Top Width**
The X axis size of the shape.

**Height**
The Y axis size of the shape.

**Bottom Height / Top Height**
The distance between the bottom or top point and the X axis, in *Kite* mode.

**Offset**
In *Parallelogram* mode, the relative X difference between the top and bottom edge.
In *Trapezoid* mode, the amount to move the top edge in the positive X axis.

**Point 1 - 4**
Input vectors for the *Points* mode.

## Properties

Section anchor. ^rst-5507724d085b0e7d

**Mode**
**:Rectangle:**
Generate a rectangle-shaped curve with a width and a height.
**:Parallelogram:**
Generate a rectangle with an offset for the different X values of the top and bottom edges.
**:Trapezoid:**
Generate a trapezoid-shaped curve with a height, a width for the top and bottom, and an offset.
**:Kite:**
Generate a kite shape with a width, and the top and bottom points distance from the X axis.
**:Points:**
Generate a four point cyclic poly spline by inputting the position vectors directly.

## Outputs

Section anchor. ^rst-348f796e7ce17104

**Curve**
Poly spline generated from the inputs.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/primitives/quadrilateral.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/curve/primitives/quadrilateral.html)
