---
title: "Trim Hair Curves"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/hair/deformation/trim_hair_curves.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/deformation/trim_hair_curves.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/deformation/trim_hair_curves.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Trim Hair Curves
# Trim Hair Curves

Section anchor. ^rst-71a3d2a21a4568bf

The *Trim Hair Curves* node shortens or scales hair curves based on a specified length or length factor.
It can be used to precisely control the overall length of hair, create varied or randomized trims,
or adjust groom density and layering.

[External video (not downloaded or viewed)](https://video.blender.org/w/qfXRAqbL8MKus8YKMkUpE5)
## Inputs

Section anchor. ^rst-17811d4e6e40dd4f

**Geometry**
The input geometry containing the hair curves to trim.

**Scale Uniform**
When enabled, each curve is scaled uniformly to reach the target length.
When disabled, trimming is applied progressively from root to tip.

**Length Factor**
Multiplies the original curve length by this factor.
A value of 1.0 keeps the hair at its original length, while 0.5 halves it.

**Replace Length**
When enabled, the *Length* input fully replaces the original curve length
instead of scaling it by the *Length Factor*.

**Length**
The target length for the operation.
Used when *Replace Length* is enabled.

**Mask**
A per-curve mask that modulates the overall trimming effect.
A value of 0.0 disables trimming for that curve, while 1.0 applies the full effect.

**Random Offset**
Adds random variation to the trimmed length of each curve,
creating more natural-looking hair variation.

**Pin at Parameter**
Specifies a parameter along each curve to act as a pivot or anchor point during trimming.
The trimming operation is performed relative to this point.

**Seed**
Sets the random seed used for the random offset.
Changing this value produces different trimming variations while maintaining the same parameters.

## Outputs

Section anchor. ^rst-4f41163255e554de

**Geometry**
The resulting geometry with trimmed or scaled hair curves.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/deformation/trim_hair_curves.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/hair/deformation/trim_hair_curves.html)
