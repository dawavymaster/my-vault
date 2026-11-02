---
title: "Frizz Hair Curves"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/hair/deformation/frizz_hair_curves.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/deformation/frizz_hair_curves.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/deformation/frizz_hair_curves.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Frizz Hair Curves
# Frizz Hair Curves

Section anchor. ^rst-dfa5a85d41a42f68

The *Frizz Hair Curves* node introduces small random displacements along hair curves to create
a frizzy or irregular look.
It is commonly used to add natural variation to grooms by breaking up overly smooth or uniform
strand shapes.

[External video (not downloaded or viewed)](https://video.blender.org/w/jdiMkR9aQnCm1QXc71Fz5h)
## Inputs

Section anchor. ^rst-2ed1e4a9e04347c9

**Geometry**
The input geometry containing the hair curves to modify.

**Cumulative Offset**
When enabled, each point's offset depends on the displacement of previous points along the curve.
This results in more natural and continuous bending.

**Factor**
Controls the overall blending strength of the effect.
A value of 0.0 applies no frizz, while 1.0 applies the full random displacement.

**Distance**
Scales the magnitude of the random displacement applied to the curve points.

**Shape**
Determines how the displacement strength changes along the length of each curve.
A value of 0.0 applies a constant effect, while 0.5 results in a linear falloff from root to tip.

**Seed**
Defines the random seed used to generate unique displacement patterns.
Changing this value alters the random variation between curves.

**Preserve Length**
When enabled, maintains the original length of each curve during deformation.
When disabled, curves may stretch or shrink slightly as a result of the frizz.

## Outputs

Section anchor. ^rst-6d41f437e423d226

**Geometry**
The resulting geometry with frizzed hair curves.

**Offset Vector**
The vector field describing the per-point displacement applied to each curve.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/deformation/frizz_hair_curves.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/hair/deformation/frizz_hair_curves.html)
