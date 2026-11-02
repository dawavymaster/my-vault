---
title: "Shape"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/curves/properties/shape.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/curves/properties/shape.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/curves/properties/shape.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Shape

Section anchor. ^rst-abf1505ec3ceef9b

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_curves_properties_shape_curves-shape-panel.png).
> Figure option: :align: center
Shape panel.

Reference anchor: `bpy.types.Curve.dimensions`. ^rst-45310a1d59b42273

**Dimensions**
By default, new curves are set to be 3D, which means that control points can be placed anywhere in 3D space.
Curves can also be set to 2D which constrain the control points to the curve's local XY axis.

Reference anchor: `bpy.types.Curve.resolution_u`. ^rst-6a29fcfd84b5c000

Reference anchor: `bpy.types.Curve.render_resolution_u`. ^rst-0cfe8e2d5b46cd74

**Resolution Preview/Render U**
The *resolution* property defines the number of points that are computed between every pair of control points.
Curves can be made more or less smooth by increasing and decreasing the resolution respectively.
The *Preview U* setting determines the resolution in the 3D Viewport while the *Render U* setting
determines the curve's render resolution. If *Render U* is set to zero (0),
then the *Preview U* setting is used for both the 3D Viewport and render resolution.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_curves_properties_shape_resolution-3.png).
Curves with a resolution of 3.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_curves_properties_shape_resolution-12.png).
Curves with a resolution of 12.

Reference anchor: `bpy.types.Curve.twist_mode`. ^rst-d81e23337b57daa9

**Twist Method**
A 3D curve has control points that are not located on the curve's local XY plane.
This gives the curve a twist which can affect the curve normals.
You can alter how the twist of the curve is calculated by choosing from
*Minimum, Tangent* and *Z-Up* options from the select menu.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_curves_properties_shape_resolution-12.png).
Curves with a twist of Minimum.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_curves_properties_shape_twisting.png).
Curves with a twist of Tangent.

Reference anchor: `bpy.types.Curve.twist_smooth`. ^rst-50c8c0717bd95e3e

**Smooth**
Interactively removes twists from the curve. This is useful if a curve has noticeable "kinks"
from over twisting; which can be possible when converting meshes to curves.

Reference anchor: `bpy.types.Curve.fill_mode`. ^rst-fb82492cd7ab5ff8

**Fill Mode**
Fill determines the way a curve is displayed when it is beveled (see below for details on Beveling).
When set to *Half* the curve is displayed as half a cylinder.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_curves_properties_shape_fill-half.png).
Curves with a fill of Half.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_curves_properties_shape_fill-full.png).
Curves with a fill of Full.

Reference anchor: `bpy.types.Curve.fill_solver`. ^rst-e07e016e1b400f09

**Fill Solver**
Triangulation solver used when filling 2D curves.

**:Sweep Line:**
Fast triangulation method intended for well-behaved outlines.
Does not support self-intersecting curves.
**:Delaunay:**
Uses Constrained Delaunay Triangulation (CDT).
More robust and supports self-intersecting curves, at the cost of being slower.

Reference anchor: `bpy.types.Curve.fill_rule`. ^rst-860b4c6302b3f377

**Fill Rule**
Fill rule used by the *Delaunay* *Fill Solver* to determine which regions are considered inside.

**:Even-Odd:**
Alternates inside/outside based on the number of boundary crossings.
Overlapping regions may cancel out depending on the crossing count.
**:Non-Zero:**
Determines inside/outside based on winding direction.
Overlapping curves with the same winding direction are filled as a union,
while opposite winding directions can create holes.

Reference anchor: `curve-shape-path-curve-deform`. ^rst-4cb6cd470fb4b12d

**Curve Deform**
Reference anchor: `bpy.types.Curve.use_radius`. ^rst-ea87ef91bdeac528

**Radius**
Causes the deformed object to be scaled by the set curve radius.
Utilized when using a curve as a path or when using the [Curve Modifier](../../modifiers/deform/curve.md).

Reference anchor: `bpy.types.Curve.use_stretch`. ^rst-e57b38dec14eb90c

**Stretch**
The *Stretch* curve option allows you to let the mesh object stretch, or squeeze, over the entire curve.
To get the expected result, use this together with the *Bounds Clamp* option.
Utilized when using the [Curve Modifier](../../modifiers/deform/curve.md).

Reference anchor: `bpy.types.Curve.use_deform_bounds`. ^rst-be53358d1b041bff

**Bounds Clamp**
When this option is enabled, the object and mesh offset along the deformation axis is ignored.
This can be useful with the *Stretch* option or when using a negative axis.
Utilized when using the [Curve Modifier](../../modifiers/deform/curve.md).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/curves/properties/shape.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/curves/properties/shape.html)
