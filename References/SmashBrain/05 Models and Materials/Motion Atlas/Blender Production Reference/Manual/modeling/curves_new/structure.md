---
title: "Curve Structure"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/curves_new/structure.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/curves_new/structure.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/curves_new/structure.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Curve Structure

Section anchor. ^rst-6bd1a97e6512b0ec

## Splines

Section anchor. ^rst-c33077516e426274

Splines are the fundamental components of curve objects, defining their shapes.
A curve object can consist of multiple splines,
similar to how a mesh object can contain multiple disconnected meshes.
Each spline's shape is determined by its [Control Points](../curves/structure.md#^rst-13d69baf4f369ac9).
Splines come in several types: Poly, Bézier, and NURBS, each with its own algorithm for representing curves,
as described in the [Spline Types](structure.md#^rst-f924c697e56d7bf4) section.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/curves_new/structure.rst#L16).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/curves_new/structure.rst#L17).

### Control Points

Section anchor. ^rst-589ec74b29ae9e30

Splines are made up of control points, which connect to form the spline.
Control points can be [selected](../curves/selecting.md) and transformed to adjust the spline's shape.
This is analogous to vertices in a mesh object.

**See also**
[Curve Editing](../curves/editing/index.md)
Reference anchor: `curves-spline-types`. ^rst-df058d07e04bb4a9

## Spline Types

Section anchor. ^rst-f924c697e56d7bf4

Reference anchor: `curves-poly`. ^rst-8be6b1b77f788274

### Poly

Section anchor. ^rst-335695e4ef126b3e

Poly splines are the simplest type, with no interpolation between control points.
They are used when [converting meshes to curves](../../scene_layout/object/editing/convert.md#^rst-07ba710ad4f4fd8f)
for accurate representation of the original mesh.
While Poly splines are precise, [Bézier](structure.md#^rst-3aacc19cc8d5f47a) or [NURBS](structure.md#^rst-8bc3916517cf42f6) splines are generally preferred for smooth curves.

Reference anchor: `curves-bezier`. ^rst-6e23ac3ac17ad3ca

### Bézier

Section anchor. ^rst-3aacc19cc8d5f47a

Bézier splines use control points and handles to define their shape.
A curve segment exists between two control points, with the handles controlling the curvature.

In the illustration below, the control points are at the center of the pink lines, while the handles extend outward.
The arrows represent the curve normals, indicating direction and tilt.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_curves_structure_control-points-handles.png).
> Figure option: :align: center
Bézier Curve in Edit Mode.

Reference anchor: `curves-bezier-handle-type`. ^rst-810a27f98f315384

#### Handle Types

Section anchor. ^rst-67a55dbad12a5c2a

Bézier curves support four handle types, which can be changed with **V**:

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_curves_structure_bezier-handle-types.png).
> Figure option: :align: right
Bézier Curve Handle Types.

Reference anchor: `curves-handle-type-auto`. ^rst-d57e84d65dfb3cc6

**:Automatic:**
Automatically adjusts handle length and direction for the smoothest curve.
Displayed as red handles. Converts to *Aligned* when moved.
**:Vector:**
Handles point directly toward adjacent control points, enabling straight lines or sharp corners.
Displayed as blue handles. Converts to *Free* when moved.
**:Aligned:**
Handles remain on a straight line, ensuring smooth, continuous curves.
Displayed as green handles.
**:Free:**
Handles move independently, allowing for asymmetric curves.
Displayed as yellow handles.

**Note**
When a control point is selected, its handles are highlighted in red, altering their usual color.
For example, Vector handles (normally green) appear yellow when selected,
which can be confused with Automatic handles.

To disable this effect,
adjust the color settings in **3D Viewport → Active Spline** under Theme Preferences.

Reference anchor: `curves-nurbs`. ^rst-1f7838c82c959723

### NURBS

Section anchor. ^rst-8bc3916517cf42f6

NURBS (Non-Uniform Rational B-Splines) are mathematically precise splines, offering exact shapes.
Unlike Bézier curves, which approximate shapes (e.g., a Bézier circle approximates a perfect circle),
NURBS can represent exact geometry.

For more information, refer to the [Wikipedia page ](https://en.wikipedia.org/wiki/NURBS).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/curves_new/structure.rst#L113).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/curves_new/structure.rst#L115).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/curves_new/structure.rst#L116).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/curves_new/structure.rst#L117).

**Note**
If all control points have the same weight, their influences cancel out.
Differences in weight cause the curve to move toward or away from specific control points.

Reference anchor: `curves-catmullrom`. ^rst-f03d3a8c06173e46

### Catmull Rom

Section anchor. ^rst-8ea8eaf9547ee4bb

Catmull Rom splines are a spline type which generates a smooth curve which passes through all control points.
The advantage over Bézier curves is that the direction in each control point
is derived from the previous and next point. This makes them less flexible,
but since they don't need to store extra data for the handles Catmull Rom splines are more lightweight.
This makes them a good choice for hair curves or generated vegetation.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/curves_new/structure.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/curves_new/structure.html)
