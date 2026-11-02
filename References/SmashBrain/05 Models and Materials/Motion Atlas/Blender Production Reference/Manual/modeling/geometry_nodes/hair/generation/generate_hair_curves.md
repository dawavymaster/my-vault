---
title: "Generate Hair Curves"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/hair/generation/generate_hair_curves.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/generation/generate_hair_curves.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/generation/generate_hair_curves.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Generate Hair Curves
# Generate Hair Curves

Section anchor. ^rst-c2e8973190c43ef4

The *Generate Hair Curves* node procedurally creates new hair curves on the surface of a mesh.
It generates curves from scratch at sampled point locations rather than using existing hair data.
This modifier transfers surface attributes to the curves.

For cases where curves should interpolate or follow existing guides, use the
[Interpolate Hair Curves](interpolate_hair_curves.md) node instead.

**Note**
This node or modifier requires valid *Surface* geometry or object inputs,
along with a *Surface UV Map*, to function properly.

[External video (not downloaded or viewed)](https://video.blender.org/w/nkB43evNMakLmvuoExgKuF)
## Inputs

Section anchor. ^rst-45e3479462aab11c

**Hair Surface**
Surface geometry or hair geometry with existing surface attachment for reference.

**Surface Input Type**
Determines how the surface data is provided for interpolation.

**:Attached:**
Use the attached surface of the incoming hair geometry.
**:Input:**
Use a geometry input directly connected to the surface mesh.
**:Object:**
Use an object reference to provide the surface.

**Surface**
The surface object used for generation.
Its transforms must match those of the modifier object to ensure correct placement.

**Surface UV Map**
The UV map used to determine the root positions of the hair curves on the surface mesh.

**Resting Surface**
When enabled, sets the surface mesh to its rest position before generating the hair curves.
This ensures consistent attachment locations when deforming the surface later.

**Tip**
When combining this node with [Deform Curves on Surface](../../curve/operations/deform_curves_on_surface.md),
enable *Surface Rest Position* if the deformation node follows this one in the modifier stack,
so the generation uses pre-deformed surface positions.

**Hair Length**
The length of the generated hair curves.

**Hair Material**
The material assigned to the generated hair curves.

**Control Points**
The number of control points used for each generated curve.
More points allow smoother deformations and finer control.

### Distribution

Section anchor. ^rst-e9d573fb3ca5ec13

**Distribution Method**
Determines how the root points are distributed across the surface.

**:Random:**
Places points randomly on the surface.
**:Poisson Disk:**
Uses a Poisson disk distribution to ensure a minimum spacing between points.
See [Distribute Points on Faces](../../point/distribute_points_on_faces.md) for more
details.

**Density**
Controls the number of generated hair curves per surface area.
Higher values produce denser hair coverage.

**Density Mask**
A scalar factor that modulates the density across the surface.
This allows certain regions to have more or fewer generated curves.

**Mask Texture**
An image texture used to discard curves based on pixel values sampled with the *Surface UV Map* input.
White areas retain curves, while black areas remove them.

**Tip**
The accuracy of the *Mask Texture* is independent of the mesh vertex density,
since it is evaluated after the root points are distributed.
However, using the *Density Mask* input instead can improve performance,
and combining both provides flexibility and efficiency.

**Viewport Amount**
A factor applied to reduce curve density in the viewport for better performance,
without affecting the final render.

**Seed**
Sets the random seed for the distribution process.
Changing this value alters the pattern of generated curves while maintaining the same parameters.

## Outputs

Section anchor. ^rst-b964d0bbc7641a0d

**Geometry**
The output geometry containing the generated hair curves.

**Curves**
A separate output of the generated curve data for further processing or inspection.

**Surface Normal**
The surface normal direction at each curve's attachment point.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/generation/generate_hair_curves.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/hair/generation/generate_hair_curves.html)
