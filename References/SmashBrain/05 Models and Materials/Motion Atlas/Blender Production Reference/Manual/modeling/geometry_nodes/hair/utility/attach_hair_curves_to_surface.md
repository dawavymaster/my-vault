---
title: "Attach Hair Curves to Surface"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/hair/utility/attach_hair_curves_to_surface.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/utility/attach_hair_curves_to_surface.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/utility/attach_hair_curves_to_surface.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Attach Hair Curves to Surface
# Attach Hair Curves to Surface

Section anchor. ^rst-cd2d2682f7c7bc90

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeAttachHairCurvesToSurface.webp).
> Figure option: :align: right
> Figure option: :alt: Attach Hair Curves to Surface node.
The *Attach Hair Curves to Surface* node binds hair curves to a surface mesh,
establishing their attachment positions and optionally aligning them to the
surface orientation.
This node is a fundamental part of hair generation and grooming workflows,
ensuring that curves remain anchored correctly to the underlying surface,
even after deformation or topology changes.

**Note**
This node or modifier requires valid *Surface* geometry or object inputs,
as well as a *Surface UV Map*, to function properly.

[External video (not downloaded or viewed)](https://video.blender.org/w/keeNa3Rpe7grQvX5d35w8H)
## Inputs

Section anchor. ^rst-3c913407e636edd1

**Geometry**
The input geometry containing the hair curves to be attached to the surface.

**Surface Source**
Defines how the surface geometry is provided for attachment.

- :Attached: Use the attached surface of the incoming hair geometry.
**:Object:**
Use an object reference as the target surface.
**:Input:**
Use a geometry input directly connected to the surface mesh.

**Surface Geometry / Surface Object**
The surface object or geometry used as the attachment target.
Its transforms must match the modifier object for proper alignment.

**Surface UV Map**
The UV map used to determine the attachment points on the surface mesh.
These coordinates are stored per curve to maintain attachment consistency.

**Resting Surface**
When enabled, sets the surface mesh into its rest position before attachment.
This ensures consistency when later deforming curves along the same surface.

**Tip**
When using this node with [Deform Curves on Surface](../../curve/operations/deform_curves_on_surface.md),
enable *Surface Rest Position* if that operation comes after this one,
so the attachment coordinates are recorded in the pre-deformed state.

**Use Existing Attachment**
Samples the *Surface UV Map* at the attachment point and stores the UV coordinates
for each curve.
This allows later nodes to access or reuse the attachment data.

### Snap to Surface

Section anchor. ^rst-8d0d445c2a3da42c

Projects the root of each curve onto the closest point of the surface mesh,
ensuring that all roots lie directly on the surface.

**Blend along Curve**
Blends the deformation or alignment effect gradually along each curve,
from root to tip, instead of applying it uniformly.

**Align to Surface Normal**
Rotates each curve so that its root direction aligns with the surface normal.
This typically requires guide data or consistent curve orientation to produce
stable results.

## Outputs

Section anchor. ^rst-c1330f1ed57655f2

**Geometry**
The resulting geometry with updated curve attachments.

**Surface UV Coordinate**
The UV coordinate on the surface mesh corresponding to each curve's attachment point.

**Surface Normal**
The normal vector of the surface mesh evaluated at each curve's attachment point.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/utility/attach_hair_curves_to_surface.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/hair/utility/attach_hair_curves_to_surface.html)
