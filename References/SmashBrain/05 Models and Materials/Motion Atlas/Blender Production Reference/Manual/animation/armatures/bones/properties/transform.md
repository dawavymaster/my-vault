---
title: "Transform"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/armatures/bones/properties/transform.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/bones/properties/transform.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/bones/properties/transform.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

# Transform

Section anchor. ^rst-aae90450a892c336

**UI reference**
:Mode:      Edit Mode and Pose Mode
:Panel:     **Bone → Transform**
**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_bones_properties_transform_panel-edit.png).
The Transform panel (Edit Mode).

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_bones_properties_transform_panel-pose.png).
The Transform panel (Pose Mode).

When in *Edit Mode* you can use this panel to control position and roll of individual bones.
Whereas in *Pose Mode* you can only set location for the main bone, and you can now set rotation and scale.

In addition, in *Pose Mode* it is possible to restrict changes in position,
rotation and scale by axis on each bone in the armature.

Reference anchor: `bpy.types.EditBone.head`. ^rst-7c6e5e5ea71468f5

**Head X, Y, Z**
Location of head end of the bone.

Reference anchor: `bpy.types.EditBone.tail`. ^rst-a854cc6231972480

**Tail X, Y, Z**
Location of tail end of the bone.

Reference anchor: `bpy.types.EditBone.roll`. ^rst-c4533e590b1db60c

**Roll**
Bone rotation around head-tail axis.

Reference anchor: `bpy.types.EditBone.length`. ^rst-f087d44671a09172

**Length**
The distance from the bone's head to its tail. Changing the length moves the tail end.

Reference anchor: `bpy.types.EditBone.lock`. ^rst-525fd85d49204c3a

**Lock**
Bone is not able to be transformed when in Edit Mode.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/bones/properties/transform.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/armatures/bones/properties/transform.html)
