---
title: "Shrinkwrap Hair Curves"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/hair/deformation/shrinkwrap_hair_curves.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/deformation/shrinkwrap_hair_curves.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/deformation/shrinkwrap_hair_curves.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Shrinkwrap Hair Curves
# Shrinkwrap Hair Curves

Section anchor. ^rst-0b750d113e3f38ae

The *Shrinkwrap Hair Curves* node projects hair curves onto a target surface,
adjusting their positions so they follow the shape of a mesh.
It can be used to conform hair to a scalp or other underlying geometry,
ensuring curves remain properly positioned relative to a surface.

[External video (not downloaded or viewed)](https://video.blender.org/w/rA2Ytunkm2SorWhXeVQTWq)
## Inputs

Section anchor. ^rst-2ed1e4a9e04347c9

**Geometry**
The input geometry containing the hair curves to be shrinkwrapped.

**Surface Input Type**
Determines how the surface data is provided for shrinkwrapping.
The geometry input takes priority over the object input.

**:Object:**
Use an object reference to sample the target surface.
**:Geometry:**
Use a geometry input to sample the surface directly.

**Surface**
The surface object or geometry used as the target for the shrinkwrap projection.

**Factor**
Controls the overall influence of the shrinkwrap effect.
A value of 0.0 leaves the hair unchanged, while 1.0 fully conforms the hair to the surface.

**Offset Distance**
Defines a distance offset from the target surface.
Positive values move curves away from the surface, while negative values move them inward.

**Above Surface**
Blends the shrinkwrap effect for points that start above the surface,
allowing smoother transitions when only some parts of the curve should adhere to the mesh.

**Smoothing Steps**
The number of smoothing iterations applied to the curves after shrinkwrapping.
Increasing this value helps to reduce artifacts and achieve smoother results.

**Lock Roots**
When enabled, prevents the root points of each curve from moving during the shrinkwrap operation.
This ensures hair roots remain fixed to their original positions (e.g., attached to a scalp).

## Outputs

Section anchor. ^rst-bae3ef215bca495b

**Geometry**
The resulting geometry with curves conformed to the target surface.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/deformation/shrinkwrap_hair_curves.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/hair/deformation/shrinkwrap_hair_curves.html)
