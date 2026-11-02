---
title: "Clear Transform"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/armatures/posing/editing/clear.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/posing/editing/clear.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/posing/editing/clear.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

# Clear Transform

Section anchor. ^rst-9a932d170cab2a48

**UI reference**
:Mode:      Pose Mode
:Menu:      **Pose → Clear Transform**
Once you have transformed some bones, if you want to return to their rest position,
just clear their transformations.

Reference anchor: `bpy.ops.pose.transforms_clear`. ^rst-f831c9ba4e83dbcc

**All**
Resets location, rotation, and scaling of selected bones to their default values.

Reference anchor: `bpy.ops.pose.loc_clear`. ^rst-048e90838e814976

Reference anchor: `bpy.ops.pose.rot_clear`. ^rst-aa93f7e009abb7a1

Reference anchor: `bpy.ops.pose.scale_clear`. ^rst-51dd313bd25a9d0b

**Location, Rotation, Scale **Alt-G**, **Alt-R**, **Alt-S****
Clears individual transforms.

Note that in *Envelope* visualization, **Alt-S** does not clear the scale,
but rather scales the *Distance* influence area of the selected bones.
(This is also available through the **Pose → Scale Envelope Distance** menu entry,
which is only effective in *Envelope* visualization, even though it is always available...)

Reference anchor: `bpy.ops.pose.user_transforms_clear`. ^rst-eabc99bd20aaab32

**Reset Unkeyed**
Clears the transforms to their keyframe state.

**Only Selected**
Operate on just the selected or all bones.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/posing/editing/clear.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/armatures/posing/editing/clear.html)
