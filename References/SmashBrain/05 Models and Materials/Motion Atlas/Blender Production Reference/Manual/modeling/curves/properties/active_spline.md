---
title: "Active Spline"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/curves/properties/active_spline.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/curves/properties/active_spline.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/curves/properties/active_spline.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.Spline`. ^rst-0911d6f752348155

# Active Spline

Section anchor. ^rst-c743313762e08570

**UI reference**
:Editor:    3D Viewport
:Mode:      Edit Mode
:Menu:      **Sidebar → Item → Active Spline**
The *Active Spline* panel is used in Edit Mode to control properties of the currently selected spline.

Reference anchor: `spline-common-options`. ^rst-c88e026e1f29e7a4

Reference anchor: `bpy.types.Spline.use_cyclic_u`. ^rst-fc6c8c200a7888d9

Reference anchor: `bpy.types.Spline.resolution_u`. ^rst-1f293b3deac5b42c

Reference anchor: `bpy.types.Spline.use_smooth`. ^rst-9648a0973bf7da8e

### Common Options
**Cyclic U**
Closes the active spline.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_curves_properties_active-spline_nurbs-default.png).
Default NURBS curve.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_curves_properties_active-spline_nurbs-cyclic.png).
A NURBS curve with Cyclic applied.

**Resolution U**
Alters the [resolution](shape.md#^rst-6a29fcfd84b5c000)
of each segment by changing the number of subdivisions.
**Smooth**
Use [Smooth Shading](../../meshes/editing/mesh/shading.md#^rst-74b892870cd61c22) for any 3D geometry.

## Poly

Section anchor. ^rst-c8d4aa4cc5307fea

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_curves_properties_active-spline_panel-poly.png).
Active Spline panel: Poly Spline.

**Cyclic U**
See [Common Options](active_spline.md#^rst-c88e026e1f29e7a4).
**Smooth**
See [Common Options](active_spline.md#^rst-c88e026e1f29e7a4).

Reference anchor: `bpy.types.Spline.tilt_interpolation`. ^rst-0a1e98418c0920e5

Reference anchor: `bpy.types.Spline.radius_interpolation`. ^rst-6160427e53267373

## Bézier

Section anchor. ^rst-f103ef157f48d93a

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_curves_properties_active-spline_panel-bezier.png).
> Figure option: :align: center
Active Spline panel: Bézier Spline.

**Cyclic U**
See [Common Options](active_spline.md#^rst-c88e026e1f29e7a4).
**Resolution U**
See [Common Options](active_spline.md#^rst-c88e026e1f29e7a4).
**Interpolation Tilt**
Alters how the tilt of a segment is calculated.
**Radius**
Alters how the radius of a beveled curve is calculated.
The effects are easier to see after [increasing the radius](../editing/curve.md#^rst-b9156ac2b0b46a31).
**Smooth**
See [Common Options](active_spline.md#^rst-c88e026e1f29e7a4).

Reference anchor: `bpy.types.Spline.use_bezier_u`. ^rst-0acd01a86d738a10

Reference anchor: `bpy.types.Spline.use_endpoint_u`. ^rst-f6ebcfa07121cd9e

Reference anchor: `bpy.types.Spline.order_u`. ^rst-8b3d9dad7c19329f

## NURBS

Section anchor. ^rst-5c524fb053f32025

One of the characteristics of a NURBS object is the *knot vector*.
This is a sequence of numbers used to determine the influence of the control points on the curve.
While you cannot edit the knot vectors directly,
you can influence them through the *Endpoint* and *Bézier* options in the Active Spline panel.
Note that, the *Endpoint* and *Bézier* settings only apply to open NURBS curves.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_curves_properties_active-spline_panel-nurbs.png).
> Figure option: :align: center
Active Spline: NURBS Spline.

Reference anchor: `modeling-curve-knot`. ^rst-5825e077962391ed

**Cyclic U**
See [Common Options](active_spline.md#^rst-c88e026e1f29e7a4).
**Bézier U**
Makes the NURBS curve act like a Bézier curve.
The NURBS control points act like *Free* handles of Bézier curve.
**Endpoint U**
Makes the curve contact the end control points.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_curves_properties_active-spline_nurbs-default.png).
Default NURBS curve.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_curves_properties_active-spline_nurbs-endpoint.png).
A NURBS curve with Endpoint enabled.

Reference anchor: `modeling-curve-order`. ^rst-fceb7e1f1099d6eb

**Order U**
The order of the NURBS curve determines the area of influence of the control points over the curve.
Higher order values mean that a single control point has a greater
influence over a greater relative proportion of the curve.
The valid range of *Order* values is 2-6 depending on the number of control points present in the curve.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_curves_properties_active-spline_nurbs-default.png).
NURBS curves with orders of 4.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_curves_properties_active-spline_nurbs-order.png).
NURBS curves with orders of 2.

**Resolution U**
See [Common Options](active_spline.md#^rst-c88e026e1f29e7a4).
**Smooth**
See [Common Options](active_spline.md#^rst-c88e026e1f29e7a4).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/curves/properties/active_spline.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/curves/properties/active_spline.html)
