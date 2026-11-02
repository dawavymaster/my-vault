---
title: "Curve Properties"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/curves_new/properties.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/curves_new/properties.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/curves_new/properties.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Curve Properties

Section anchor. ^rst-e87b4edddc4c1ea5

Hair Curves have different properties than regular Curve objects;
these properties are documented below.

## Attributes

Section anchor. ^rst-7b5ea89f62b5c18f

The *Attributes* panel contains different hair characteristics such as the position and color of hair strands.

Use the [List View](../../interface/controls/templates/list_view.md#^rst-30b0b2b861105e66) to manage attributes.

**See also**
See the [Attribute Reference](../geometry_nodes/attributes_reference.md) for details on attributes.

## Surface

Section anchor. ^rst-957c1e8c52999335

Reference anchor: `bpy.types.Curves.surface`. ^rst-1ab116d99a8b91d5

**Surface**
The curve surface is an optional mesh that is used to anchor the curves, and behave as a scalp for hair grooming.
When adding a new Curves object via the **Add Menu** the active object is automatically set as the surface.
**active spline**
To set a new surface press **Ctrl-P** and select *Object (Attach Curves to Surface)*
in the *Set Parent To* pop-up menu. This option can be seen as part of the Curves settings in the Properties
Editor.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_sculpting_curves-surface.png).
Reference anchor: `bpy.types.Curves.surface_uv_map`. ^rst-5695a075af05ca92

**Surface UV Map**
The name of the attribute on the surface mesh used to define the attachment of each curve.

**Note**
If the UV from the surface changed,
run [Snap to Nearest Surfaces](../../sculpt_paint/curves_sculpting/introduction.md#^rst-8b59fdaebcd3524c) to re-attach the curves.

## Curve Data

Section anchor. ^rst-ed6f3b5765d58c56

**UI reference**
:Editor:    3D Viewport
:Mode:      Edit Mode
:Menu:      **Sidebar → Item → Curve Data**
The *Curve Data* panel in Edit Mode provides settings that affect the currently active spline.
These options control how the spline is evaluated, displayed, and mathematically constructed.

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

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/curves_new/properties.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/curves_new/properties.html)
