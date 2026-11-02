---
title: "Hinge Constraint"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: physics/rigid_body/constraints/types/hinge.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/rigid_body/constraints/types/hinge.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/rigid_body/constraints/types/hinge.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Rigid Body Constraints; Hinge Constraint
# Hinge Constraint

Section anchor. ^rst-63af3d007b30d5ae

**UI reference**
:Panel:     **Physics → Rigid Body Constraint**
:Type:      Hinge
The hinge permits one degree of freedom between two objects. Translation is completely constrained.
Rotation is permitted about the Z axis of the object hosting the Physics constraint
(usually an [Empty](../../../../glossary/index.md#^rst-8bb4efc1c45b7319), distinct from the two objects that are being linked).
Adjusting the position and rotation of the object hosting the constraint allows you to
control the anchor and axis of the hinge.

The Hinge is the only single-axis rotational constraint that uses the Z axis instead of the X axis.
If something is wrong with your hinge, check your other constraints to see if this might be the problem.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/physics_rigid-body_constraints_types_hinge_panel-example.png).
*Hinge* constraint options.

## Options

Section anchor. ^rst-84649ecf189b919d

**Limits**
**Z Angle**
Enables/disables limit rotation around Z axis.

**Lower**
Lower limit of Z axis rotation.
**Upper**
Upper limit of Z axis rotation.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/rigid_body/constraints/types/hinge.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/physics/rigid_body/constraints/types/hinge.html)
