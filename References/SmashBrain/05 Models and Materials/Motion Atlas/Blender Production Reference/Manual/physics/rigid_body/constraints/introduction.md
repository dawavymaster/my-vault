---
title: "Introduction"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: physics/rigid_body/constraints/introduction.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/rigid_body/constraints/introduction.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/rigid_body/constraints/introduction.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Constraint; Rigid Body Constraints
**Source index terms:** Rigid Body Constraints
# Introduction

Section anchor. ^rst-47ce73d5d77298bc

[Constraints](../../../glossary/index.md#^rst-dab2ea02f5c8ca64) (also known as joints) for rigid bodies connect two rigid bodies.
The physics constraints are meant to be attached to an [Empty](../../../glossary/index.md#^rst-8bb4efc1c45b7319) object.
The constraint then has fields which can be pointed at the two physics-enabled objects
which will be bound by the constraint.
The empty object provides a location and axis for the constraint distinct from the two constrained objects.
The location of the entity hosting the physics constraint marks a location and
set of axes on each of the two constrained objects.
These two anchor points are calculated at the beginning of the animation and their position and
orientation remain fixed in the *local* coordinate system of the object for the duration of the animation.
The objects can move far from the constraint object, but the constraint anchor moves with the object.
If this feature seems limiting, consider using multiple objects with a non-physics *Child of* constraint and
animate the relative location of the child.

## Connect

Section anchor. ^rst-bbabbb954be73c66

The quickest way to constrain two objects is to select both and
click the *Connect* button in **Object → Rigid Body**.
This creates a new empty object (named "Constraint") with a physics constraint
already attached and pointing at the two selected objects.

## Physics Menu

Section anchor. ^rst-a5bfbfcce1dd4703

Also you can create *Rigid Body Constraint* on one of the two constrained objects with
*Rigid Body Constraint* button of the *Physics* tab in the Properties.
This constraint is dependent on the object location and rotation on which it was created.
This way, there are no empty object created for the constraint.
The role of the empty object is put on this object.
The constrained object can be then be set as a *Passive* type for better driving of the constraint.

Additional parameters appear in the *Rigid Body Constraint* panel of the *Physics* tab in the Properties
for the selected empty object or the one of the two constrained objects with the created constraint.

## Common Options

Section anchor. ^rst-bcc9be6e07b35c93

**UI reference**
:Panel:     **Physics → Rigid Body Constraint**
### Settings

Section anchor. ^rst-e7df0b7e487c52d4

Reference anchor: `bpy.types.RigidBodyConstraint.enabled`. ^rst-42db5e7b99a0429d

**Enabled**
Specifies whether the constraint is active during the simulation.

Reference anchor: `bpy.types.RigidBodyConstraint.disable_collisions`. ^rst-e310aba8c0de55cb

**Disable Collisions**
Allows constrained objects to pass through one another.

Reference anchor: `bpy.types.RigidBodyConstraint.use_breaking`. ^rst-0d5b556a26fa5a0f

**Breakable**
Allows constraint to break during simulation. Disabled for the *Motor* constraint.
This can be used to simulate destruction.

Reference anchor: `bpy.types.RigidBodyConstraint.breaking_threshold`. ^rst-0cdc852f405a0ccb

**Threshold**
Impulse strength that needs to be reached before the constraint breaks.

Reference anchor: `bpy.types.RigidBodyConstraint.use_limit`. ^rst-3aa61d903d6cdda0

Reference anchor: `bpy.types.RigidBodyConstraint.limit`. ^rst-d8f34c195eb0aa8f

### Limits

Section anchor. ^rst-a39646239bd843e5

By using limits you can constrain objects even more by specifying a translation/rotation range on/around
respectively one axis (see below for each one individually). To lock one axis, set both limits to 0.

Reference anchor: `bpy.types.RigidBodyConstraint.object1`. ^rst-244d7d09c44d4314

Reference anchor: `bpy.types.RigidBodyConstraint.object2`. ^rst-a4ec94a4a1fde8ad

### Objects

Section anchor. ^rst-6a9e0e6ba3b2ccd4

**First**
First object to be constrained.
**Second**
Second object to be constrained.

Reference anchor: `bpy.types.RigidBodyConstraint.use_override_solver_iterations`. ^rst-091adcb242ba9a28

Reference anchor: `bpy.types.RigidBodyConstraint.solver_iterations`. ^rst-827fe61b42fc87d5

### Override Iterations

Section anchor. ^rst-9a057c6f94d8f5a5

Allows making constraints stronger (more iterations) or weaker (less iterations)
than specified in the rigid body world.

**Iterations**
Number of constraint solver iterations made per simulation step for this constraint.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/rigid_body/constraints/introduction.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/physics/rigid_body/constraints/introduction.html)
