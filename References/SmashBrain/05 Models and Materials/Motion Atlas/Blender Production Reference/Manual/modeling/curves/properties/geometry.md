---
title: "Geometry"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/curves/properties/geometry.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/curves/properties/geometry.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/curves/properties/geometry.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Geometry

Section anchor. ^rst-87c8cd98de0548d0

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_curves_properties_geometry_panel.png).
> Figure option: :align: center
Geometry panel.

The Geometry panel lets you turn a curve from a 1D line into a 2D ribbon or a 3D tube.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_curves_properties_geometry_intro.png).
Three copies of the same base curve: one without geometry (bright orange line);
one with Offset and Extrude applied (blue ribbon); and one with Offset, Extrude,
and Bevel applied (gray tube).

Reference anchor: `bpy.types.Curve.offset`. ^rst-f9bdcbd24372e50c

**Offset**
Moves the control points along their normals.

Reference anchor: `bpy.types.Curve.extrude`. ^rst-c1cba0fd30e26f4b

**Extrude**
Turns the curve from a line into a ribbon by extruding it to the "sides":
at each point, the curve normal is calculated as the "up" direction,
and the curve is extruded to the "left" and "right."

**Hint**
You can tweak the direction and distance of *Offset* and *Extrude* at each control point
by changing its [modeling-curve-tilt](../editing/control_points.md#^rst-f594509315f9bd02) (rotation around the tangent axis) and
[modeling-curve-radius](../editing/curve.md#^rst-b9156ac2b0b46a31) (scale factor).

Reference anchor: `bpy.types.Curve.taper_object`. ^rst-0234f312abfa8246

**Taper Object**
A separate Curve object, consisting of a single, non-[cyclic](../editing/curve.md#^rst-c30999d8b3b4122c),
2D spline, that controls the scale factor of the geometry along the length of each of the curve's splines.

**Note**
The "taper" in the name is misleading: this word means "to reduce in size towards the end,"
while the *Taper Object* can apply any size anywhere. A better name might have been "Scale Curve."

Specifically, the *Taper Object* defines a graph where the X axis represents the position on the
curve and the Y axis represents the scale:

  - The first control point of the *Taper Object* spline corresponds to the first control point of
each geometry spline. Same thing for the last points.
  - The first *Taper* point should have the highest X coordinate, and the last point the lowest
(try [bpy.ops.curve.switch_direction](../editing/segments.md#^rst-32e38dfdfaef6e05) if the scaling doesn't seem to be working).
The specific range of X coordinates doesn't matter: it could be [-10, 10], [-1, 1], or anything else.
  - A Y coordinate of 1.0 leaves the geometry unchanged. A coordinate of 0.5 makes it half as large,
while 2.0 makes it twice as large.

The Z coordinates of the *Taper Object* control points are ignored, but if you want,
you can set the object's [Shape](shape.md#^rst-45310a1d59b42273) to "2D" to force them to 0.

Reference anchor: `bpy.types.Curve.taper_radius_mode`. ^rst-4e2465a4efa769c4

**Taper Radius**
How to combine the scale graph of the *Taper Object* with the radii of the control points.

**Note**
As above, this setting is not limited to tapering and does not define any single radius.
A better name might have been "Scale Curve Mode."

- :Override: The *Taper Object* (scale curve) overrides the radii (scales) of the curve's control points.
- :Multiply: The scale given by the *Taper Object* is multiplied by that of the control points.
- :Add: The scale given by the *Taper Object* is added to that of the control points.

**Table — structured rows**
**Row 1**
**Column 1:**
Examples of a curve with a Radius of 0 on the left and 1 on the right.

**Row 2**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_curves_properties_geometry_taper-mode-override.png).
Override mode.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_curves_properties_geometry_taper-mode-multiply.png).
Multiply mode.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_curves_properties_geometry_taper-mode-add.png).
Add mode.

Reference anchor: `bpy.types.Curve.use_map_taper`. ^rst-01a530764ab71e2e

**Map Taper**
If geometry is only generated for part of the curve (which can be achieved by changing
[Factor Start/End](geometry.md#^rst-469b3b5bdd75c614)), enabling *Map Taper* will
make the endpoints of the *Taper Object* correspond to those of the geometry instead of
those of the curve.

Reference anchor: `bpy.types.Curve.bevel`. ^rst-c76894fe851be752

## Bevel

Section anchor. ^rst-cd484955ebdd6ad6

Apply a Bevel to turn the 1D line (or 2D ribbon when using [bpy.types.Curve.extrude](geometry.md#^rst-c1cba0fd30e26f4b))
into a 3D tube.

### Round

Section anchor. ^rst-b8b988593a66e95f

The cross section of the tube becomes a circle (or pill when using Extrude).
You can also get a half circle by changing the [bpy.types.Curve.fill_mode](shape.md#^rst-fb82492cd7ab5ff8).

Reference anchor: `bpy.types.Curve.bevel_depth`. ^rst-0bc12b89be8527cd

**Depth**
The size of the cross section.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_curves_properties_geometry_bevel-depth.png).
> Figure option: :width: 320px
Small Depth.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_curves_properties_geometry_bevel.png).
> Figure option: :width: 320px
Large Depth.

Reference anchor: `bpy.types.Curve.bevel_resolution`. ^rst-bce05f161a793c28

**Resolution**
Drives the number of vertices in the cross section.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_curves_properties_geometry_bevel-resolution.png).
> Figure option: :width: 320px
A low Resolution results in a blocky mesh.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_curves_properties_geometry_bevel.png).
> Figure option: :width: 320px
A high Resolution results in a smooth mesh.

Reference anchor: `bpy.types.Curve.use_fill_caps`. ^rst-1e904236416c4175

**Fill Caps**
Seals the ends of the tube.

### Object

Section anchor. ^rst-d7675db1c09d454f

This option lets you fully customize the shape of the cross section by selecting a separate Curve object.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_curves_properties_geometry_bevel_object.png).
> Figure option: :align: center
Reference anchor: `bpy.types.Curve.bevel_object`. ^rst-685cdb9b7a5cae4e

**Object**
The curve that defines the cross section. It can be either closed ([cyclic](../editing/curve.md#^rst-c30999d8b3b4122c))
or open.

**Important**
This curve should be flat in its local XY plane; using another plane will not give the
desired result.

**Note**
If the selected curve has modifiers, these will not be taken into account.
The bevel will use the original curve shape. This happens because curves turn into
meshes internally when they have modifiers on them,
at which point they can't be used as cross section curves anymore.

To work around this, you can disable beveling on the path curve, and instead
add geometry nodes to it: retrieve the cross section curve using an
[Object Info Node](../../geometry_nodes/input/scene/object_info.md), convert it from
a mesh back into a curve using a
[Mesh to Curve Node](../../geometry_nodes/mesh/operations/mesh_to_curve.md),
and finally pass both the path curve and the cross section curve to a
[Curve to Mesh Node](../../geometry_nodes/curve/operations/curve_to_mesh.md).

### Profile

Section anchor. ^rst-98b15f2b787f7e48

This option lets you customize the shape of the cross section without having to create a separate
Curve object. However, unlike the *Object* option where the curve defines the full cross section,
the *Profile* in the [ui-curve-widget](../../../interface/controls/templates/curve.md#^rst-ead66f21540f0584) only defines a quarter which is then repeated and mirrored.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_curves_properties_geometry_bevel_profile.png).
> Figure option: :align: center
The black dots on the profile represent the points where it's sampled (that is, where mesh vertices
will be created). You can increase the *Resolution* to get more sample points, and thus a smoother result.

**Preset**
You can choose one of the predefined profiles instead of making your own.
The *Support Loops* and *Steps* presets are generated dynamically based on the *Resolution*
and need to be reapplied if you change it.

**Reverse Path**
Mirrors the profile around the diagonal.

**Toggle Profile Clipping**
Limits the X and Y coordinates of control points to the range [0, 1].

**Sample Straight Edges**
Whether to sample the profile in the middle of perfectly straight segments
(lines between two control points with the *Vector* [handle type](../../../interface/controls/templates/curve.md#^rst-5dcd57f6d6f5d843)).
This is disabled by default, as it's normally enough to sample the profile at the control
points themselves.

**Sample Even Lengths**
By default, each profile segment receives the same number of sample points.
By enabling this option, the sample points are instead distributed evenly
along the whole length of the profile.

## Start & End Mapping

Section anchor. ^rst-a6dd8b9b3fb35374

Reference anchor: `bpy.types.Curve.bevel_factor_start`. ^rst-469b3b5bdd75c614

Reference anchor: `bpy.types.Curve.bevel_factor_end`. ^rst-270b86698db2b961

**Factor Start, End**
The percentages along the length of the curve where the geometry should start
and end. By default, these are set to 0 and 1, making the geometry cover the full length;
but if you change them to 0.5 and 0.75, the geometry will only cover the third quarter
of the curve.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_curves_properties_geometry_bevel.png).
> Figure option: :width: 320px
A curve with Factor Start set to 0 and End to 1.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_curves_properties_geometry_bevel-start-end-factor.png).
> Figure option: :width: 320px
Factor End changed to 0.6.

Reference anchor: `bpy.types.Curve.bevel_factor_mapping_start`. ^rst-db5c301811129a3c

Reference anchor: `bpy.types.Curve.bevel_factor_mapping_end`. ^rst-9121a72ec68a1957

**Mapping Start, End**
How to map the *Factor Start, End* percentages to positions on the curve.

**:Resolution:**
Only count control points, disregarding the lengths of the spline segments (pieces of
spline between two control points). If a spline has three control points and *Factor Start*
is set to 0.5, the geometry will always start at the second control point,
even if its distances to the first and third control points are completely different.
**:Segments:**
Calculate an approximate percentage along the length of the spline by assuming that
all the subdivisions within each segment are evenly distributed.
**:Spline:**
Calculate an accurate percentage along the length of the spline.

## Examples

Section anchor. ^rst-f39b51713fc3f756

### Open 2D Curve

Section anchor. ^rst-0b836885b67b6145

An open (non-cyclic) curve with beveling applied becomes a tube.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_curves_properties_geometry_extrude-open-curve.png).
> Figure option: :width: 320px
### Closed 2D Curve

Section anchor. ^rst-99def5263a8d9310

A closed (cyclic) curve with beveling applied becomes a torus by default.
If the curve is 2D and you set the [bpy.types.Curve.fill_mode](shape.md#^rst-fb82492cd7ab5ff8) to *Both*,
the top and bottom holes will be filled with flat discs, and you'll get a cylinder
with rounded edges instead.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_curves_properties_geometry_extrude-closed-curve.png).
> Figure option: :width: 320px
This doesn't work with 3D curves.

### Taper

Section anchor. ^rst-5f74966397a1a4e3

By selecting a 2D curve as the *Taper Object* of another (2D or 3D) curve,
you can let the radius of the latter curve's geometry vary over the curve's
length without having to create additional control points.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_curves_properties_geometry_extrude-taper-example.png).
### Tilt

Section anchor. ^rst-9cb2aff64e07ba53

You can use the [modeling-curve-tilt](../editing/control_points.md#^rst-f594509315f9bd02) tool to rotate a control point around
its tangent axis, creating a twist in the curve. The example below also uses
a custom profile (cross section).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_curves_properties_geometry_extrude-bevel-curve-tilt.png).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/curves/properties/geometry.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/curves/properties/geometry.html)
