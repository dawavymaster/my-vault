---
title: "Action Constraint"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/constraints/relationship/action.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/relationship/action.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/relationship/action.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Object Constraints; Action Constraint
Reference anchor: `bpy.types.ActionConstraint`. ^rst-0e74866f8e0339f4

# Action Constraint

Section anchor. ^rst-c6d14aa88ca2c534

The *Action* constraint evaluates the location, rotation, and scale inside
a certain [Action](../../actions.md) at a certain frame,
then applies those to an object or bone.

The frame can either be given directly, or it can be derived from a location
coordinate, rotation angle, or scale factor of another object or bone.
An example of the latter would be to use frame 0 of the Action if an
[Empty](../../../modeling/empties.md) is at X = 0 and frame 100 if the Empty is at X = 10.
If the Empty is then placed at X = 5, the constraint will interpolate this and
evaluate frame 50.

**See also**
The [Copy Transforms Constraint](../transform/copy_transforms.md) may be a sufficient
replacement if the Action is very simple.

[Drivers](../../drivers/index.md) allow defining more complex mathematical
relationships, again without setting up an Action.

An alternative (if obscure) way of using this constraint is to reference an Action
that animates properties of *other* constraints. The *Action* constraint will
then apply these properties to the constraints that come after it, as long
as their names match the ones in the Action.

## Options

Section anchor. ^rst-811271f58222e9f6

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_constraints_relationship_action_panel.png).
Action constraint.

**[Target](../interface/common.md#^rst-656bd2cb12df401d)**
The object or bone to use for calculating the Action frame. Not needed if *Evaluation Time* is used.

**Evaluation Time**
Allows specifying the Action frame through a number rather than through a transform property of a *Target*.
A value of 0 corresponds to *Frame Start* while 1 corresponds to *Frame End* (see below).

Like other properties, the *Evaluation Time* can be fixed,
[keyframed](../../keyframes/introduction.md), or controlled by a
[Driver](../../drivers/introduction.md). The latter can further make use of
[Custom Properties](../../../files/custom_properties.md).

**Mix**
Specifies how the evaluated Action transformation is combined with the owner's original transformation
(from its preceding constraints).

**:Replace:**
The Action's transformation replaces the owner's.
**:Before Original (Full):**
The Action's transformation is applied before the owner's. The result is the same as
the owner's transformation if it were a child of the Action and there was no constraint.

If the "parent" is non-uniformly scaled and the "child" was originally rotated,
the constraint will cause shearing, just like the default
[Inherit Scale Full](../../armatures/bones/properties/relations.md#^rst-c58c74e73119653a) setting for bones.
**:Before Original (Aligned):**
Prevents shearing by scaling the "child" along its own axes instead of the axes of
the "parent," just like the [Inherit Scale Aligned](../../armatures/bones/properties/relations.md#^rst-c58c74e73119653a)
setting for bones.
**:Before Original (Split Channels):**
Calculates each transform "channel" -- location, rotation, and scale -- separately
from the others. The difference with *Before Original (Aligned)* is that the child's
location is only affected by the parent's location, not by its rotation and scale.
**:After Original (Full/Aligned/Split Channels):**
Like *Before Original*, except the result is the transformation of the Action
if it were a child of the owner.

**See also**
The page of the [Copy Transforms Constraint](../transform/copy_transforms.md) demonstrates
the Mix modes with screenshots.

**Warning**
For technical reasons, modes other than *After Original (Full)* and *After Original (Aligned)* may
not work as expected on objects (not bones) without a parent.

**[bpy.types.constraint.influence](../interface/common.md#^rst-e330c41721f9e171)**
How strongly the constraint affects the owner.

### Target

Section anchor. ^rst-d7210ff25fab9ff2

**Channel**
The transform property (location/rotation/scale) and axis to use for calculating the Action frame.

**[Target](../interface/common.md#^rst-304cd489af2ea94f)**
The space in which to evaluate the above *Channel*.

**Range Min/Max**
The values of the *Channel* that correspond to *Frame Start/End*.
Despite the names, *Range Max* is allowed to be less than *Range Min*.

**Warning**
Target rotations are "wrapped around" so they're always in the range -180° to 180°.

Negative scales don't work (they are treated as positive scales instead).

### Action

Section anchor. ^rst-95ca8082f49468fd

**Action**
The Action to use.

**Hint**
Actions can be stored as [Assets](../../../glossary/index.md#^rst-a09f0572375cddac) for reuse.
See [Pose Library](../../armatures/posing/editing/pose_library.md) for details.

**Slot**
The Slot inside the Action to use.

**Object Action **Bone constraint only****
By default, the constraint finds Action keyframes for a bone with the same name.
Checking *Object Action* will use the Action's object keyframes instead.

The opposite -- applying a bone animation to a constrained object -- is not supported.
Neither is applying all bone animations in an Action to all bones in an Armature.

**Frame Start/End**
The frames within the Action that correspond to *Range Min/Max*. *Frame End* is allowed
to be less than *Frame Start* -- this will play the animation in reverse.

## Example

Section anchor. ^rst-2e4ed94c92d56432

[External video (not downloaded or viewed)](https://video.blender.org/w/c138e7b5-34cb-49cb-af07-d5d5f27f1cfb)

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/relationship/action.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/constraints/relationship/action.html)
