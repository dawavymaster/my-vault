---
title: "Generic Spring Constraint"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: physics/rigid_body/constraints/types/generic_spring.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/rigid_body/constraints/types/generic_spring.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/rigid_body/constraints/types/generic_spring.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Rigid Body Constraints; Generic Spring Constraint
# Generic Spring Constraint

Section anchor. ^rst-01936e88d3f318bb

**UI reference**
:Panel:     **Physics → Rigid Body Constraint**
:Type:      Generic Spring
The generic spring constraint adds some spring parameters for the X/Y/Z axes
to all the options available on the Generic constraint.
Using the spring alone allows the objects to bounce around as if attached
with a spring anchored at the constraint object.
This is usually a little too much freedom,
so most applications will benefit from enabling translation or rotation constraints.

If the damping on the springs is set to 1, then the spring forces are prevented from realigning the anchor points,
leading to strange behavior. If your springs are acting weird, check the damping.

## Options

Section anchor. ^rst-413baf9edf874905

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_rigid-body_constraints_types_generic-spring_panel.png).
> Figure option: :align: right
*Generic Spring* constraint options.

**Limits**
**X/Y/Z Axis**
Enables/disables limit translation on X, Y or Z axis respectively.

**Lower**
Lower limit of translation for X, Y or Z axis respectively.
**Upper**
Upper limit of translation for X, Y or Z axis respectively.
**X/Y/Z Angle**
Enables/disables limit rotation around the X, Y or Z axis respectively.

**Lower**
Lower limit of rotation for X, Y or Z axis respectively.
**Upper**
Upper limit of rotation for X, Y or Z axis respectively.

**Springs**
**X/Y/Z Axis**
Enables/disables springs translation on X, Y or Z axis respectively.

**Stiffness**
Spring Stiffness of the translation on X, Y or Z axis respectively. Specifies how "bendy" the spring is.
**Damping**
Spring Damping of the translation on X, Y or Z axis respectively. Amount of damping the spring has.
**X/Y/Z Angle**
Enables/disables springs rotation around the X, Y or Z axis respectively.

**Stiffness**
Spring Stiffness of the rotation around the X, Y or Z axis respectively.
Specifies how "bendy" the spring is.
**Damping**
Spring Damping of the rotation around the X, Y or Z axis respectively. Amount of damping the spring has.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/rigid_body/constraints/types/generic_spring.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/physics/rigid_body/constraints/types/generic_spring.html)
