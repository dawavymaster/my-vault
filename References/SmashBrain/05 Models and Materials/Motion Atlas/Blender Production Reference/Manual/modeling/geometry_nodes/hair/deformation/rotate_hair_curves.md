---
title: "Rotate Hair Curves"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/hair/deformation/rotate_hair_curves.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/deformation/rotate_hair_curves.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/deformation/rotate_hair_curves.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Rotate Hair Curves
# Rotate Hair Curves

Section anchor. ^rst-dff3959830ff48ec

The *Rotate Hair Curves* node twists or rotates each hair curve around a chosen axis,
allowing for effects such as gentle twisting, spiral motion, or directional flow in grooms.
It can be used to add subtle styling variation or create complex twisting deformations.

[External video (not downloaded or viewed)](https://video.blender.org/w/dLEJ6ZgP1t9ksxfB3zHrsj)
## Inputs

Section anchor. ^rst-17811d4e6e40dd4f

**Geometry**
The input geometry containing the hair curves to be rotated.

**Factor**
Controls the overall strength of the rotation.
A value of 0.0 disables the effect, while 1.0 applies the full rotation angle.

**Axis**
Defines the axis around which each curve is rotated.
By default, the tangent direction at the root of each curve is used.

**Angle**
Specifies the amount of rotation applied around the chosen axis, in radians.
Positive values rotate in one direction, negative values in the opposite.

**Random Offset**
Adds a random offset to the rotation angle for each curve, introducing natural variation
and avoiding a uniform appearance.

**Lock Ends**
When enabled, constrains the deformation to preserve the relative position between
the root and tip of each curve.
This helps maintain the overall direction and placement of the hair strands.

**Seed**
Sets the random seed used for generating the random offsets.
Changing this value produces different randomized rotation patterns while keeping the same parameters.

## Outputs

Section anchor. ^rst-bf8c7535ad208cb9

**Geometry**
The resulting geometry with rotated hair curves.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/hair/deformation/rotate_hair_curves.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/hair/deformation/rotate_hair_curves.html)
