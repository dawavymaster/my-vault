---
title: "Symmetrize"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/armatures/bones/editing/symmetrize.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/bones/editing/symmetrize.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/bones/editing/symmetrize.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.armature.symmetrize`. ^rst-9035bd6ec58c9502

# Symmetrize

Section anchor. ^rst-9ac0a51cc8869f2d

**UI reference**
:Mode:      Edit Mode
:Menu:      **Armature → Symmetrize**
The Symmetrize operator mirrors selected bones along the X axis using Blender's bone
[naming convention](naming.md#^rst-42b7e2b2dcd06d0c) for symmetrical armatures.
Bones can be mirrored from left to right or right to left, depending on the selection.

- If matching bones are selected on both sides, mirroring happens from right to left.
- Bones with opposite names that don't exist are created, and existing ones are overwritten.
- Bones that cannot be determined as left or right are ignored.

Symmetrized bone and constraint properties are adjusted to mirror their behaviors.
For bones with [Action Constraints](../../../constraints/relationship/action.md),
keyframes are added to the target Action, ensuring symmetrical motion when the Action is activated.

**Note**
Bone or constraint drivers are not created or affected during symmetrization.

### Bone Collections
Bone collection assignments are also symmetrized. Collections that follow the
[naming convention](naming.md#^rst-42b7e2b2dcd06d0c) are mirrored.
If a collection does not exist, it is created and parented to the same collection as the original.

**Note**
Blender does not prevent left bones from being assigned to right collections.
During symmetrization, the resulting right bone will be assigned to the left collection.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/bones/editing/symmetrize.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/armatures/bones/editing/symmetrize.html)
