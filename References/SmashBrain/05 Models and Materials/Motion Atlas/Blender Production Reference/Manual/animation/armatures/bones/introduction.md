---
title: "Introduction"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/armatures/bones/introduction.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/bones/introduction.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/bones/introduction.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Introduction

Section anchor. ^rst-f9f3ac60d58e51b9

Much like in real-life skeletons, Bones are the building blocks of Armatures.
Each bone has a resting position, orientation, and length -- and all of these
can be changed while posing or animating.

You can change the way bones are displayed in the armature's
[Viewport Display](../properties/display.md) settings.

## Classification

Section anchor. ^rst-a6558f19ca2e0e6f

Bones can be classified into two types depending on their
[Deform](properties/deform.md) setting:

### Deforming Bones

Section anchor. ^rst-528ceb69c1003262

Bones that have the *Deform* setting enabled will drag vertices along with them.
For example, you could have a bone in a character's upper arm and another in
the lower arm, and then rotate and flex the arm by transforming these bones.

### Control Bones

Section anchor. ^rst-2147f7c783efd3cb

Bones that have the *Deform* setting disabled do not drag any vertices along.
Instead, they're typically used to control other bones.

A common use case is
[inverse kinematics](../posing/bone_constraints/inverse_kinematics/introduction.md):
rotating the above two arm bones manually is a bit of a pain, so instead,
you can add a control bone and configure the arm bones to automatically orient
themselves towards it. This way, you can simply position the control bone
where the character's hand should be, which is much easier.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/bones/introduction.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/armatures/bones/introduction.html)
