---
title: "Interpolate Hair Curves"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/hair/generation/interpolate_hair_curves.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/generation/interpolate_hair_curves.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/generation/interpolate_hair_curves.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Interpolate Hair Curves
# Interpolate Hair Curves

Section anchor. ^rst-529c777b12d22f0d

The *Interpolate Hair Curves* node generates new hair curves by interpolating existing *guide* curves
on a surface mesh.
The existing guide curves are also included in the resulting geometry with the interpolated hair curves.
It allows for efficient grooming workflows where a small number of guide curves define the overall
shape, and the node fills in additional interpolated curves to create a dense, detailed hair system.
This modifier transfers surface attributes to the curves.

For simpler duplication-based setups, the
[Duplicate Hair Curves](duplicate_hair_curves.md)
node provides a lighter-weight alternative that may perform faster.

[External video (not downloaded or viewed)](https://video.blender.org/w/4dt7vp3qmry5MPZC3usxVb)
## Inputs

Section anchor. ^rst-4625dd8b214bedbb

**Geometry**
The input geometry containing the guide hair curves to interpolate.

**Resting Surface**
When enabled, sets the surface mesh to its rest position before attaching curves.
This ensures consistent root positions when deformation is applied afterward.

**Tip**
When combining this node with [Deform Curves on Surface](../../curve/operations/deform_curves_on_surface.md),
enable *Resting Surface* if the deformation node follows this one,
so that pre-deformed coordinates are used for consistent interpolation.

**Follow Surface Normal**
When enabled, aligns the interpolated curves with the surface normal at their root attachment point.

**Part by Mesh Islands**
When enabled, treats separate mesh islands on the surface as independent regions for interpolation,
preventing cross-blending of guides between disconnected areas.

**Interpolation Guides**
The number of nearest guide curves used to interpolate the shape of each new curve.
Higher values result in smoother transitions but may slightly reduce performance.

**Distance to Guides**
The maximum distance from a guide curve within which interpolation occurs.
Curves outside this range will not influence the result.

### Distribution

Section anchor. ^rst-8788037fc18f4348

**Distribution Method**
Determines how root points for interpolated curves are distributed across the surface.

**:Random:**
Distributes roots randomly across the surface.
**:Poisson Disk:**
Uses Poisson disk sampling to maintain a minimum distance between root points,
producing an even and natural distribution.

**Density**
The number of interpolated hair curves generated per unit of surface area.
Higher values increase the total hair density.

**Density Mask**
A scalar factor used to locally scale the curve density across the surface.

**Mask Texture**
Uses an image texture to control which areas of the surface generate hair.
The image is sampled using the *Surface UV Map* input.

**Tip**
Texture sampling occurs after root points are generated, so accuracy is not limited by mesh resolution.
The *Density Mask* input is typically faster; using both together can balance quality and performance.

**Viewport Amount**
A factor used to reduce curve density in the viewport for performance optimization.
This does not affect the final render density.

**Seed**
Sets the random seed for the interpolation and distribution processes.
Changing this value generates a different random distribution while maintaining the same parameters.

## Outputs

Section anchor. ^rst-baaae3e1017a0e86

**Geometry**
The resulting geometry containing the interpolated hair curves.

**Guide Index**
An integer attribute storing the index of the closest guide curve. The index of a guide curve when
evaluated after the Interpolate Hair Curves node is always identical to the Guide Index output.

**Surface Normal**
The surface normal direction at each curve's root attachment point.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/generation/interpolate_hair_curves.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/hair/generation/interpolate_hair_curves.html)
