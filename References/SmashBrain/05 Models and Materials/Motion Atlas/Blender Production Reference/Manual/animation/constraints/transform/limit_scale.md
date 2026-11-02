---
title: "Limit Scale Constraint"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/constraints/transform/limit_scale.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/transform/limit_scale.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/transform/limit_scale.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Object Constraints; Limit Scale Constraint
Reference anchor: `bpy.types.LimitScaleConstraint`. ^rst-574b16b66e1838d1

# Limit Scale Constraint

Section anchor. ^rst-ffbb6b9fca3d88dc

The *Limit Scale* constraint applies a lower and/or upper bound to an
object or bone's scale along each axis.

**Important**
While it's possible to set limits of 0 or less, these will not work correctly
and should be avoided.

## Options

Section anchor. ^rst-d1f53f98dfb7a676

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_constraints_transform_limit-scale_panel.png).
Limit Scale constraint.

**Minimum/Maximum X, Y, Z**
The number fields determine the boundaries for each axis.
The checkboxes determine whether each boundary applies.

**Note**
If a *Minimum* is higher than the corresponding *Maximum*,
the constraint uses the *Maximum* for both.

**Affect Transform**
When the owner is manually scaled, restrict not just its
[visual](../introduction.md#^rst-9fa75e07651b9a89) scale but also its
*Scale* in the [Properties Editor](../../../editors/properties_editor.md)'s *Transform* panel.

**[Owner](../interface/common.md#^rst-304cd489af2ea94f)**
The space for determining and limiting the scale of the owner.

**[bpy.types.constraint.influence](../interface/common.md#^rst-e330c41721f9e171)**
How strongly the constraint affects the owner.

## Example

Section anchor. ^rst-50dd798809b1fa7e

[External video (not downloaded or viewed)](https://video.blender.org/w/b73800d7-dda8-4888-b48b-f649e9b7ae3b)

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/transform/limit_scale.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/constraints/transform/limit_scale.html)
