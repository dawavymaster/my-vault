---
title: "Child Of Constraint"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/constraints/relationship/child_of.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/relationship/child_of.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/relationship/child_of.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Object Constraints; Child Of Constraint
Reference anchor: `bpy.types.ChildOfConstraint`. ^rst-0ebac3cb81c3186d

# Child Of Constraint

Section anchor. ^rst-f5949ca5789d6efd

The *Child Of* constraint transforms an object or bone as though it were a
[child](../../../scene_layout/object/editing/parent.md) of another object or bone.

The main advantage over a regular parent-child relationship is that the
constraint has an animatable *Influence*, which makes it possible to switch
to different parents over time.

This same *Influence* can also be used to mix multiple *Child Of* constraints
and create a weighted average between multiple parents. However, if those parents
are bones, the [Armature Constraint](armature.md) may be a better choice.

**Note**
While this constraint can "parent" a bone to another, it's not very suited for
creating [chains of bones](../../armatures/structure.md#^rst-90475183b77d0616). Notably, it can't
emulate connected bones (where the tip of the parent always coincides with
the base of the child).

## Options

Section anchor. ^rst-6e27a3991b716cf0

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_constraints_relationship_child-of_panel.png).
Child Of constraint.

**[Target](../interface/common.md#^rst-656bd2cb12df401d)**
The parent object or bone.

**Location**
The location axes of the child to affect.

**Rotation**
The rotation axes of the child to affect.

**Scale**
The scale axes of the child to affect.

**Set Inverse**
If the child's transform is correct with the constraint disabled but incorrect with the
constraint enabled, click this button to fix it.

**Clear Inverse**
Tells the constraint that the child's current transform with the constraint disabled is its
correct *relative* transform. Once the constraint is enabled again, this transform will be
applied as an offset to the parent to determine the child's final transform.

**[bpy.types.constraint.influence](../interface/common.md#^rst-e330c41721f9e171)**
How strongly the constraint affects the owner.

## Example

Section anchor. ^rst-51be31fd6cb70a90

[External video (not downloaded or viewed)](https://video.blender.org/w/9b83a0d6-5a76-4e7d-8c9b-b00e0eac34ae)

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/relationship/child_of.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/constraints/relationship/child_of.html)
