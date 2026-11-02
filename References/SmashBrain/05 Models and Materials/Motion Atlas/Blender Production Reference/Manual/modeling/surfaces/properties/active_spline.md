---
title: "Active Spline"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/surfaces/properties/active_spline.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/surfaces/properties/active_spline.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/surfaces/properties/active_spline.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Active Spline

Section anchor. ^rst-e026b71789ddd003

**UI reference**
:Editor:    3D Viewport
:Mode:      Edit Mode
:Panel:     **Sidebar → Item → Active Spline**
The *Active Spline* panel contains the properties of the active surface.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_surfaces_properties_active-spline_panel.png).
> Figure option: :align: center
Active Spline panel.

**Cyclic U/V**
When enabled, the last row/column of the surface will be connected back to the first,
creating a closed loop.

**Bézier U/V**
When enabled, the surface will be generated as a series of Bézier splines instead of a
NURBS curve in the row/column direction.

**Endpoint U/V**
Controls whether the surface touches the borders of its control point grid.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_surfaces_properties_active-spline_endpoint.png).
> Figure option: :align: center
Surface with *Endpoint U* enabled.

**Order U/V**
A higher *Order* gives each control point a broader influence along its
row/column. This makes the surface smoother, but also makes it follow
the shape of the control grid less closely.
See [NURBS Curves Order](../../curves/properties/active_spline.md#^rst-fceb7e1f1099d6eb).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_surfaces_properties_active-spline_order.png).
> Figure option: :align: center
Surfaces with *Order U* set to 2 (top) and 4 (bottom).

If *Bézier* is enabled, *Order* determines the number of control points per spline.

The *Order* for a certain direction cannot be higher than the number of control
points along that direction.

**Resolution U/V**
Determines the preview density of the generated surface mesh. The higher this number,
the more vertices there will be and the smoother the surface will look.

This setting only affects the active surface. To change the resolution of all surfaces
in the object, you can use the [bpy.types.Curve.resolution_v](shape.md#^rst-a79163d16f5f6c29) setting in the
*Shape* panel instead.

If the *Render U/V* values in the *Shape* panel are nonzero, they will override these
*Resolution U/V* values during rendering.

**Smooth**
Whether to apply [smooth shading](../../meshes/editing/mesh/shading.md#^rst-74b892870cd61c22)
to the generated surface mesh.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/surfaces/properties/active_spline.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/surfaces/properties/active_spline.html)
