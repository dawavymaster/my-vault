---
title: "Viewport Display"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: physics/fluid/type/domain/gas/viewport_display.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/fluid/type/domain/gas/viewport_display.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/fluid/type/domain/gas/viewport_display.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../../README.md) and [full license](../../../../../../LICENSE.txt).

# Viewport Display

Section anchor. ^rst-5788e2aea623418d

Reference anchor: `bpy.types.FluidDomainSettings.display_thickness`. ^rst-f99a67d7bc380007

**Thickness**
Factor that scales the thickness of the grid that is currently being displayed.

Reference anchor: `bpy.types.FluidDomainSettings.display_interpolation`. ^rst-c082cd873a97354d

**Interpolation**
Interpolation method to use for the visualization of the fluid grid.

**:Linear:**
Linear interpolation between voxels. Gives good smoothness and speed.
**:Cubic:**
Cubic interpolation between voxels. Gives smoothed high quality interpolation, but is slower.
**:Closest:**
No interpolation between voxels. Gives raw voxels.

Reference anchor: `bpy.types.FluidDomainSettings.slice_per_voxel`. ^rst-30533328777c3f58

**Slice per Voxel**
Determines how many slices per voxel should be generated.

Reference anchor: `bpy.types.FluidDomainSettings.use_slice`. ^rst-99e9e3257a95f32c

## Slice

Section anchor. ^rst-32c5d7615541357f

Renders only a single 2D section of the domain object.

Reference anchor: `bpy.types.FluidDomainSettings.slice_axis`. ^rst-d5fd5a7426e962d0

**Axis**
- :Auto: Adjust slice direction according to the view direction.
- :X/Y/Z: Slice along the X/Y/Z axis.

Reference anchor: `bpy.types.FluidDomainSettings.slice_depth`. ^rst-128bd7a493b1e18e

**Position**
Position of the slice relative to the length of the respective domain side.

Reference anchor: `bpy.types.FluidDomainSettings.show_gridlines`. ^rst-a17f0df44a4156de

**Gridlines **Closest Interpolation Only****
Display gridlines to differentiate the underlying cells in the current slice of the fluid domain.

Reference anchor: `bpy.types.FluidDomainSettings.use_color_ramp`. ^rst-1f351c74086d87f1

## Grid Display

Section anchor. ^rst-aecbaf4c0c1cc4a2

Use a specific color map for the visualization of the simulation field.
This comes in handy during debugging or when making more advanced
adjustments to the simulation. For instance, if the actual color of
a fire simulation is barely visible in the viewport then changing
the color profile can help to see the real size of the flame.

Reference anchor: `bpy.types.FluidDomainSettings.color_ramp_field`. ^rst-922306bd7d6d6ecd

**Field**
The simulation field used in the display options (e.g. density, fuel, heat).

**Table: Comparison of a fire simulation with and without color mapping. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_fluid_type_domain_gas_viewport-display_colormapping-1.png).
Slice view of "fire" grid without color mapping.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_fluid_type_domain_gas_viewport-display_colormapping-2.png).
Slice view of "fire" grid with color mapping.

Reference anchor: `bpy.types.FluidDomainSettings.color_ramp_field_scale`. ^rst-980217a9800d7094

**Scale**
Scale the selected simulation field by this value.

Reference anchor: `bpy.types.FluidDomainSettings.show_velocity`. ^rst-d54e6be905d6c5ca

## Vector Display

Section anchor. ^rst-bc3281e3e26a75a0

Visualization options for the vector fields.

Reference anchor: `bpy.types.FluidDomainSettings.vector_display_type`. ^rst-c5b422ef1a95bf6c

**Display As**
- :Streamlines: Choose to display the vectors as "Streamlines".
- :Needle: Choose to display the vectors as "Needles".
**:MAC Grid:**
Choose to display the vector field as "Marker-And-Cell Grid".

Reference anchor: `bpy.types.FluidDomainSettings.vector_show_mac_x`. ^rst-8093a5cfd5345944

Reference anchor: `bpy.types.FluidDomainSettings.vector_show_mac_y`. ^rst-a7580380ad099fc5

Reference anchor: `bpy.types.FluidDomainSettings.vector_show_mac_z`. ^rst-0de7f132fd974aad

Reference anchor: `bpy.types.FluidDomainSettings.vector_scale_with_magnitude`. ^rst-47c4524c2777bb9d

**Magnitude **Streamlines or Needle Only****
Scale the display vectors by the magnitude of the vectors they represent.

Reference anchor: `bpy.types.FluidDomainSettings.vector_field`. ^rst-03a80974a4bee05f

**Field**
The vector field represented by the display vectors (e.g. fluid velocity, external forces).

Reference anchor: `bpy.types.FluidDomainSettings.vector_scale`. ^rst-dd568accea7c7f7e

**Scale**
Scale the vectors by this size in the viewport.

## Advanced **Gridlines Only**

Section anchor. ^rst-d698f784e50b675d

Advanced coloring options for gridlines.

Reference anchor: `bpy.types.FluidDomainSettings.gridlines_color_field`. ^rst-4d9af90b42b168d6

**Color Gridlines**
- :Flags: Color gridlines with flags.
**:Highlight Range:**
**Grid Display Only**
Highlight the cells with values of the displayed grid within the range.
Values between the *Lower Bound* and *Upper Bound* (inclusive) are considered to be within the range.

Reference anchor: `bpy.types.FluidDomainSettings.gridlines_lower_bound`. ^rst-0d5ff85431cb5a7a

**Lower Bound**
Lower bound of the highlighting range.

Reference anchor: `bpy.types.FluidDomainSettings.gridlines_upper_bound`. ^rst-edaa6bf9c343ebc7

**Upper Bound**
Upper bound of the highlighting range.

Reference anchor: `bpy.types.FluidDomainSettings.gridlines_range_color`. ^rst-685c93b9a2563d38

**Color**
Color used to highlight the cells.

Reference anchor: `bpy.types.FluidDomainSettings.gridlines_cell_filter`. ^rst-49956981b20bddf8

**Cell Type**
Choose to highlight only a particular type of cells.

---

[Reference library index](../../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/fluid/type/domain/gas/viewport_display.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/physics/fluid/type/domain/gas/viewport_display.html)
