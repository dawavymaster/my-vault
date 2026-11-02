---
title: "Set Hair Curve Profile"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/hair/write/set_hair_curve_profile.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/write/set_hair_curve_profile.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/write/set_hair_curve_profile.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Set Hair Curve Profile
# Set Hair Curve Profile

Section anchor. ^rst-c317e43ffe6647aa

The *Set Hair Curve Profile* node defines the radius of hair curves along their length
according to a customizable profile shape.
It allows artists to control the thickness variation from root to tip, producing
natural tapering or stylized width adjustments.

[External video (not downloaded or viewed)](https://video.blender.org/w/gpQi2ZRQ3usV1FbQ9p3FHw)
## Inputs

Section anchor. ^rst-2ed1e4a9e04347c9

**Geometry**
The input geometry containing the hair curves whose radius will be modified.

**Replace Radius**
When enabled, the node replaces the existing radius attribute with a new one.
When disabled, the new radius is multiplied with the existing value instead.

**Radius**
The base radius value applied to all curves when *Replace Radius* is enabled.
This sets the overall scale of the hair thickness.

**Shape**
Defines how the radius changes along the curve.
For example, this can create a tapered profile, with thicker roots and thinner tips.

**Factor Min**
The multiplier applied to the radius at the start (root) of each curve.
Typically used to control how thick the curve starts.

**Factor Max**
The multiplier applied to the radius at the end (tip) of each curve.
Typically used to control how thin the curve becomes toward the tip.

## Outputs

Section anchor. ^rst-2bbeec486521dcca

**Geometry**
The resulting geometry with updated radius attributes along each hair curve.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/write/set_hair_curve_profile.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/hair/write/set_hair_curve_profile.html)
