---
title: "Introduction"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/constraints/introduction.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/introduction.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/introduction.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

**Source index terms:** Constraint; Object Constraints
**Source index terms:** Object Constraints
# Introduction

Section anchor. ^rst-47ce73d5d77298bc

Constraints are a way of automatically controlling the location, rotation,
and scale of an [Object](../../glossary/index.md#^rst-26fee881d92e3727) or [Bone](../../glossary/index.md#^rst-736466c83ee47015). For example, they can
[attach](relationship/child_of.md)
a sword to a knight's hand, or make a tennis player's eyes
[point towards](tracking/damped_track.md) the ball.

**See also**
[Bone Constraints](../armatures/posing/bone_constraints/introduction.md)
Each object or bone can have a *stack* of constraints that's evaluated from top to bottom.
In addition, each constraint has an [Influence](interface/common.md#^rst-e330c41721f9e171) factor
for weakening it or mixing it with other constraints. What's more, this Influence can be
keyframed, which makes it possible to turn constraints on and off over the course of an animation.

**Table — structured rows**
Table option: :widths: 1 1 5
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_constraints_introduction_tab-object.png).
Object

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_constraints_introduction_tab-bone.png).
Bone

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_constraints_interface_stack_example.png).
> Figure option: :align: center
Constraint Stack

## Adding & Removing Constraints

Section anchor. ^rst-6874a25e0364f2df

To add a constraint, click on *Add Object/Bone Constraint* in the [Properties Editor](../../editors/properties_editor.md)
and choose a constraint type.

To remove a constraint, click its [icon omitted: x] button.

To move a constraint to a different position in the stack, drag its handle [icon omitted: grip].

The [Constraints](../../scene_layout/object/editing/constraints.md) menu in the 3D Viewport offers further options
such as copying constraints and deleting all constraints in one go.
The [Track](../../scene_layout/object/editing/track.md) menu allows quickly adding a "track" (point at)
constraint.

Reference anchor: `constraint-visual-transform`. ^rst-9fa75e07651b9a89

## Visual Transform

Section anchor. ^rst-ccadf51759ee67d8

Constraints give their owning object or bone a new location, rotation, and/or scale which together
are called the *visual transform*. This transform is separate from the "base" transform found
in the *Transform* panel of the Properties Editor,
and as its name implies, it determines where the owner *really* appears in the world.

For example, even when an object's *Transform* panel still shows the original *Location* of (0, 0, 0),
a constraint could have placed it somewhere else entirely. What's more, attempting to move or even
animate that object won't work: its *Location* numbers will change, but visually,
it will remain stuck in place. The only way to "free" the object is to disable or delete the constraint,
or to set its [bpy.types.constraint.influence](interface/common.md#^rst-e330c41721f9e171) to zero.

Of course, transform properties that are not constrained can still be changed as usual.

While the visual transform is not shown in the UI, it can be copied to the base transform:

- By running [Apply Visual Transform](../../scene_layout/object/editing/apply.md#^rst-d685e675c4204bd2).
- By [applying](interface/header.md#^rst-a03cd68e22fe276c) the constraint. This also deletes the constraint.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/introduction.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/constraints/introduction.html)
