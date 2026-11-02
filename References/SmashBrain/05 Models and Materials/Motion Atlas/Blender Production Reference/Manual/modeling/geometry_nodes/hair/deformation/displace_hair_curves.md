---
title: "Displace Hair Curves"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/hair/deformation/displace_hair_curves.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/deformation/displace_hair_curves.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/deformation/displace_hair_curves.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Displace Hair Curves
# Displace Hair Curves

Section anchor. ^rst-fb6cd9e5822ad264

The *Displace Hair Curves* node offsets the shape or position of hair curves using a displacement vector.
This allows for procedural control over hair movement, direction, or surface alignment.
The displacement can be applied in object, world, or surface normal space, depending on the configuration.

[External video (not downloaded or viewed)](https://video.blender.org/w/8DP1hsJucDanf2s54P1qe3)
## Inputs

Section anchor. ^rst-17811d4e6e40dd4f

**Geometry**
The input geometry containing the hair curves to displace.

**Factor**
Scales the overall displacement strength.
A value of 0.0 applies no displacement, while 1.0 applies the full displacement vector.

**Shape**
Defines how the displacement factor changes along the length of each curve.
A value of 0.0 applies a constant displacement, while 0.5 results in a linear falloff from root to tip.

**Object Space**
The object whose transform defines the coordinate space of the displacement.
If unset, displacement is applied in the modifier's local space.

**Displace Vector**
The vector used to determine the direction and magnitude of the displacement.
This can be driven by fields or other procedural inputs.

### Surface Normal

Section anchor. ^rst-4083a3fa20f1b92f

When enabled, displaces the curves along the normal of a surface, allowing for effects like
"pushing" or "lifting" hair away from a mesh.

Can be enabled from the header.

**Surface Input Type**
Determines how the surface data is provided for sampling the normals.
The geometry input takes priority over the object input.

**:Object:**
Use an object reference to sample surface normals.
**:Geometry:**
Use a geometry input to sample normals directly.

**Surface**
The surface object used to sample the normals for displacement.

**Surface UV Map**
The UV map used when sampling the surface normals for displacement.

**Distance**
Amount of displacement applied along the sampled surface normal.
Can be positive or negative depending on the desired direction.

## Outputs

Section anchor. ^rst-7acfd95429516729

**Geometry**
The resulting geometry with displaced hair curves.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/deformation/displace_hair_curves.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/hair/deformation/displace_hair_curves.html)
