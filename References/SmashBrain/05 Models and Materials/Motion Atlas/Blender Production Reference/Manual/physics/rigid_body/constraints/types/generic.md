---
title: "Generic Constraint"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: physics/rigid_body/constraints/types/generic.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/rigid_body/constraints/types/generic.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/rigid_body/constraints/types/generic.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Rigid Body Constraints; Generic Constraint
# Generic Constraint

Section anchor. ^rst-5893df77044f20fe

**UI reference**
:Panel:     **Physics → Rigid Body Constraint**
:Type:      Generic
The generic constraint has a lot of available parameters.

The X, Y, and Z axis constraints can be used to limit the amount of translation between the objects.
Clamping the min/max to zero has the same effect as the Point constraint.

Clamping the relative rotation to zero keeps the objects in alignment.
Combining an absolute rotation and translation clamp would behave much like the Fixed constraint.

Using a nonzero spread on any parameter allows it to oscillate
in that range throughout the course of the simulation.

## Options

Section anchor. ^rst-37dbefecc55f34b2

**Limits**
**Angular**
**X Angle, Y Angle, Z Angle**
Enables/disables limit rotation around X, Y or Z axis respectively.

**Lower**
Lower limit of rotation for X, Y or Z axis respectively.
**Upper**
Upper limit of rotation for X, Y or Z axis respectively.
**Linear**
**X Axis, Y Axis, Z Axis**
Enables/disables limit translation on X, Y or Z axis respectively.

**Lower**
Lower limit of translation for X, Y or Z axis respectively.
**Upper**
Upper limit of translation for X, Y or Z axis respectively.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/rigid_body/constraints/types/generic.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/physics/rigid_body/constraints/types/generic.html)
