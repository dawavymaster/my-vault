---
title: "Introduction"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/armatures/properties/introduction.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/properties/introduction.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/properties/introduction.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Introduction

Section anchor. ^rst-f9f3ac60d58e51b9

The *Armature* tab in Properties contains various panels gathering the armature settings.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_properties_introduction_properties-editor.png).
The Armature tab in the Properties.

## Pose

Section anchor. ^rst-b44e1bd5f8cab953

**UI reference**
:Mode:      All Modes
:Panel:     **Armature → Pose**
Reference anchor: `bpy.types.Armature.pose_position`. ^rst-166b1faa90791dba

**Pose Position**
A radio button to switch between Pose Position and Rest Position.

In *Edit Mode*, you always see armatures in their rest position,
in *Object Mode* and *Pose Mode*, by default, you see them in *Pose Position*
(i.e. as it was transformed in the *Pose Mode*).
If you want to see it in the rest position in all modes, select *Rest Position*.

## Bone Collections

Section anchor. ^rst-40dfac6519a6264e

See [Bone Collections](bone_collections.md).

## Motion Paths

Section anchor. ^rst-84965e0ad35d4f08

**UI reference**
:Mode:      All Modes
:Panel:     **Armature → Motion Paths**
In the [Motion Paths](../../motion_paths.md) panel you can enable visualization
of the motion path your skeleton leaves when animated.

## Inverse Kinematics

Section anchor. ^rst-fddcc81670c42f96

**UI reference**
:Mode:      All Modes
:Panel:     **Armature → Inverse Kinematics**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_posing_bone-constraints_inverse-kinematics_introduction_panel.png).
The Inverse Kinematics panel.

Defines the type of [IK solver](../posing/bone_constraints/inverse_kinematics/introduction.md)
used in your animation.

## Custom Properties

Section anchor. ^rst-cb05f5e84e2264d8

**UI reference**
:Mode:      All Modes
:Panel:     **Armature → Custom Properties**
See the [Custom Properties](../../../files/custom_properties.md#^rst-180c031bb6ccd1fb) page for more information.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/properties/introduction.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/armatures/properties/introduction.html)
