---
title: "Inverse Kinematics Constraint"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/constraints/tracking/ik_solver.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/tracking/ik_solver.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/tracking/ik_solver.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Object Constraints; Inverse Kinematics Constraint
Reference anchor: `bpy.types.KinematicConstraint`. ^rst-0f53bb9d63db11e7

# Inverse Kinematics Constraint

Section anchor. ^rst-365b4b085d2c4e38

The *Inverse Kinematics* constraint makes not just one bone, but a whole chain
of bones rotate to follow a target. A common example is automatically rotating
the bones in a character's arm to achieve a desired hand position.
See [Inverse Kinematics](../../armatures/posing/bone_constraints/inverse_kinematics/introduction.md) for details.

The constraint can be added quickly using the shortcut **Shift-I**.
See [bpy.ops.pose.ik_add](../../armatures/posing/editing/inverse_kinematics.md#^rst-66a07a8ee9c5e69a).

**Note**
The IK constraints are special in that they modify multiple bones.
For this reason, they ignore their position in the stack and
always run after all other constraints on the affected bones. To apply constraints after IK,
it is necessary to first copy the final transformation to a new bone chain,
e.g. using [Copy Transforms](../transform/copy_transforms.md).

## Options

Section anchor. ^rst-84649ecf189b919d

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_constraints_tracking_ik-solver_panel.png).
Inverse Kinematics constraint.

**[Target](../interface/common.md#^rst-656bd2cb12df401d)**
The object or bone which the IK chain should point towards.

**Tip**
Unlike other constraints which require a valid *Target*,
the *Inverse Kinematics* constraint can work without one.
In this case, the "chain tip" bone can be moved and rotated freely,
and only its ancestors will be constrained.

**Pole Target**
The object or bone that determines the roll of the IK chain. For example,
when applying IK to a character's arm and using the *Target* to determine the
position of the hand, the *Pole Target* determines the rotation of the arm,
or put differently, the position of the elbow.

**Iterations**
Maximum number of solving iterations.

**Chain Length**
The number of bones affected by the constraint, starting with the owner bone
and walking up its chain of ancestors. A value of 1 will only rotate the bone
itself, a value of 2 will rotate the bone and its parent, and so on.

A value of 0 will include all of the bone's ancestors (up to the root).

**Use Tail**
Use the bone's tail as the end of the chain. Unchecking this will
use the bone's head instead.

**Stretch**
Whether bones are allowed to scale up or down in order to reach the *Target*.
This only applies to bones with an [bpy.types.PoseBone.ik_stretch](../../armatures/posing/bone_constraints/inverse_kinematics/introduction.md#^rst-340984ab6ea5b2d3) value
that's greater than 0.

**Weight Position**
The checkbox determines whether the end of the chain should (try to) match
the position of the *Target*.

The slider determines how strongly this chain affects its bones, compared
to other IK chains that affect those same bones. This kind of structure is
called a "tree", likening the chain tip bones to branches and their shared
parents to a trunk. If a branch bone has a *Weight* of 1, it will "pull"
on the trunk twice as hard as a branch with a *Weight* of 0.5.

**Rotation**
The checkbox determines whether the end of the chain should match
the rotation of the *Target*.

The slider determines how strongly this chain affects its bones, compared
to other IK chains that affect those same bones.

**[bpy.types.constraint.influence](../interface/common.md#^rst-e330c41721f9e171)**
How strongly the constraint affects the bone.

### iTaSC Solver

Section anchor. ^rst-751ba52cf47816be

If the armature is configured to use the
[iTaSC IK Solver](../../armatures/posing/bone_constraints/inverse_kinematics/introduction.md#^rst-9f491c80cc80849f),
the constraint has the following additional parameters:

**IK Type**
**:Copy Pose:**
Just as with the *Standard* IK solver, the chain tip matches the location and/or
rotation of the *Target*.

**Axis Reference**
The meaning of the axes in the *Lock* settings below.

**:Bone:**
The chain tip should be positioned (or rotated) so that the *Target* has an X/Y/Z
coordinate (or angle) of 0 in the space of the bone.
**:Target:**
The chain tip should be positioned (or rotated) so that it has an X/Y/Z
coordinate (or angle) of 0 in the space of the *Target*.

**Lock Position/Rotation X/Y/Z**
Whether the chain tip is constrained to match the *Target* along each axis.

**Note**
Despite their name, these settings do not lock the bones to a fixed pose.
For that, see the [bpy.types.PoseBone.lock_ik_x](../../armatures/posing/bone_constraints/inverse_kinematics/introduction.md#^rst-7fc760317be60732) settings in the bones'
*Inverse Kinematics* properties.

**: Distance:**
The end of the chain stays inside, on the surface of, or outside a sphere centered
on the *Target*.

**Limit Mode**
- :Inside: The chain tip stays close to the target.
- :Outside: The chain tip stays away from the target.
- :On Surface: The chain tip stays at an exact distance from the target.

**Distance**
The distance to maintain.

## Example

Section anchor. ^rst-b1ef851791ed210f

[External video (not downloaded or viewed)](https://video.blender.org/w/20f9cc94-1c52-4485-bca3-272df8a899a2)

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/tracking/ik_solver.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/constraints/tracking/ik_solver.html)
