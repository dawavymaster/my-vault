---
title: "Introduction"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/armatures/bones/editing/introduction.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/bones/editing/introduction.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/bones/editing/introduction.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

# Introduction

Section anchor. ^rst-f9f3ac60d58e51b9

As with any other object, you edit your armature in *Edit Mode* **Tab**.

The set of bone editing tools is quite similar to the one for
[mesh](../../../../modeling/meshes/editing/introduction.md) editing.

**Important**
One important thing to understand about armature editing is that you
edit the *rest position* of your armature, i.e. its "default state".
An armature in its *rest position* has all bones with *no* rotation and scaled to 1.0 in their own local space.

The different [poses](../../posing/index.md)
you might create afterwards are based on this rest position.
So if you modify it in *Edit Mode*, all the poses already existing will also be modified.
Thus you should in general be sure that your armature is definitive before starting to
[skin](../../skinning/index.md) and [pose](../../posing/index.md) it!

**Note**
Please note that some tools work on bones' joints, while others work on bones themselves.
Be careful not to get confused.

## Add Menu

Section anchor. ^rst-f57c50ff6c598852

**UI reference**
:Mode:      Edit Mode
:Menu:      **Add**
:Shortcut:  **Shift-A**
In the 3D Viewport, Shift-A to add a new bone to your armature.
More information about adding bones can be found [here](../add_bones.md).

Reference anchor: `animation_armatures_bones_locking`. ^rst-67329790286cf0e1

## Locking Bones

Section anchor. ^rst-86f94657caaeadd1

You can prevent a bone from being transformed in *Edit Mode* in several ways:

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/bones/editing/introduction.rst#L48).

- All bones can be locked clicking on the *Lock* checkbox
of their Transform panel in the *Bones* tab;
- Press **Shift-W** **Toggle Bone Options → Locked**
- Select **Armature → Bone Settings → Toggle a Setting**.

*If the root of a locked bone is connected to the tip of an unlocked bone, it will not be locked*,
i.e. you will be able to move it to your liking.
This means that in a chain of connected bones, when you lock one bone,
you only really lock its tip. With unconnected bones, the locking is effective on both joints of the bone.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/bones/editing/introduction.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/armatures/bones/editing/introduction.html)
