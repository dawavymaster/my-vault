---
title: "Curve Data"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/properties/curve_data.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/properties/curve_data.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/properties/curve_data.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Curve Data

Section anchor. ^rst-fb068330e6564b9a

**UI reference**
:Editor:    3D Viewport
:Mode:      Edit Mode
:Menu:      **Sidebar → Item → Curve Data**
The *Curve Data* panel in Edit Mode provides settings that affect the
currently active Grease Pencil curve.
These options control how the stroke is evaluated, displayed, and rendered.

**Cyclic**
Closes the active spline by connecting the last control point back to the first.

When enabled, the curve forms a continuous loop.
When disabled, the spline remains open.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_curves_properties_active-spline_nurbs-default.png).
Default NURBS curve.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_curves_properties_active-spline_nurbs-cyclic.png).
A NURBS curve with Cyclic enabled.

**Knot Mode **NURBS****
Controls how knots are generated along the NURBS spline,
which affects parametrization and shape behavior.

**:Normal:**
Uses evenly spaced knots.
Produces a smooth curve influenced uniformly by control points.
**:Endpoint:**
Clamps the curve so it passes through the first and last control points.
**:Bezier:**
Makes the NURBS curve behave similarly to a Bézier curve.
The NURBS control points act like *Free* Bézier handles.
**:Endpoint Bezier:**
Combines endpoint clamping with Bézier-like behavior.
**:Custom:**
Allows manual control of knot values.

**Order **NURBS****
Defines the mathematical order of the NURBS curve.
The order determines how many control points influence
each evaluated segment of the curve.

Higher values mean that each control point influences
a larger portion of the curve, resulting in smoother transitions.
Lower values reduce influence and create sharper transitions.

The valid range for *Order* is typically 2-6,
depending on the number of control points present.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_curves_properties_active-spline_nurbs-default.png).
NURBS curve with order 4.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_curves_properties_active-spline_nurbs-order.png).
NURBS curve with order 2.

**Resolution **NURBS** **Bézier** **Catmull Rom****
Adjusts the resolution of each segment by changing
the number of subdivisions used when evaluating the spline.

Higher resolution values produce smoother curves but increase computational cost.
Lower values reduce detail but improve performance.

**Fill Opacity**
Controls the opacity of the fill area of the stroke.
A value of 0 makes the fill fully transparent,
while higher values increase its visibility.

**Start Cap**
Defines the shape of the beginning of the stroke.

- :Round: Adds a rounded cap at the start of the stroke.
- :Flat: Ends the stroke with a flat edge.

**End Cap**
Defines the shape of the end of the stroke.

- :Round: Adds a rounded cap at the end of the stroke.
- :Flat: Ends the stroke with a flat edge.

**Softness**
Controls how smoothly the fill transitions toward the stroke boundary.
Higher values create a softer falloff near the edges.

**U Scale**
Scales the stroke's texture coordinates along its length.
Useful for controlling how materials or texture patterns repeat
along the stroke.

**Aspect Ratio**
Controls the scaling relationship between the stroke's width and height
when using certain material or texture effects.
Adjusting this value can stretch or compress fill and stroke patterns.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/properties/curve_data.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/properties/curve_data.html)
