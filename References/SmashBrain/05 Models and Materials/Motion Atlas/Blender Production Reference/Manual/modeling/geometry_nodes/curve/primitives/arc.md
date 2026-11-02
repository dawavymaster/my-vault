---
title: "Arc Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/curve/primitives/arc.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/primitives/arc.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/primitives/arc.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Arc
Reference anchor: `bpy.types.GeometryNodeCurveArc`. ^rst-faf55ecbfe324949

# Arc Node

Section anchor. ^rst-a865e948010f9818

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeCurveArc.webp).
> Figure option: :align: right
> Figure option: :alt: Arc Node.
The *Arc* node generates a poly spline arc. The node has two modes, Radius and Points.

## Inputs

Section anchor. ^rst-2ed1e4a9e04347c9

**Resolution**
Number of edges on the arc.

**Radius**
The radius of the arc. *Radius* mode only.

**Start Angle**
Starting angle of the arc.  *Radius* mode only.

**Sweep Angle**
Length of the arc.   *Radius* mode only.

**Connect Center**
Connect the arc at the center.

**Invert Arc**
Invert and draw opposite arc.

**Start, Middle, End**
The three points on the arc. *Points* mode only.
The order of the points determines the direction (clockwise or counterclockwise) of the arc.
The arc will always draw from Start to End via the Middle point. This can be changed by using
the Invert Arc option.

**Offset Angle**
Offset angle of the arc. *Points* mode only.

**Note**
Because of the finite resolution, the middle point does not necessarily lie on the generated arc.

## Properties

Section anchor. ^rst-58b9894b10877842

**Mode**
**:Points:**
The position and radius of the arc are determined by three points.
The center of the arc, radius and normal are also given as outputs.
**:Radius:**
The arc is determined by the radius, start angle and sweep angle.

## Outputs

Section anchor. ^rst-c47945b425b90fb2

**Curve**
Poly spline generated from the inputs.

**Center**
The center of the arc described by the three points. *Points* mode only.
**Normal**
The normal direction of the plane described by the three points,
pointing towards the positive Z axis. *Points* mode only.
**Radius**
The radius of the arc described by the three points. *Points* mode only.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/primitives/arc.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/curve/primitives/arc.html)
