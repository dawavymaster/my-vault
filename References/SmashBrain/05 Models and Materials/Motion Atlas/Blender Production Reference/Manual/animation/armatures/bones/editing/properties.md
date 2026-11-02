---
title: "Properties"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/armatures/bones/editing/properties.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/bones/editing/properties.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/bones/editing/properties.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `armature-bone-properties`. ^rst-7ff252b8d12e8064

# Properties

Section anchor. ^rst-5ffb6950900c4023

**UI reference**
:Mode:      Edit Mode
:Menu:      **Armature → Bone Settings → ...**
:Shortcut:  **Shift-W**, **Shift-Ctrl-W**, **Alt-W**
Most bones' properties (except the transform ones) are regrouped in each bone's panels,
in the *Bones* tab in *Edit Mode*. Let us detail them.

Note that some of them are also available in the 3D Viewport,
through the three pop-up menus within the same entry:

- *Toggle Setting*: **Shift-W** or **Armature → Bone Settings → Toggle a Setting**
- *Enable Setting*: **Shift-Ctrl-W** or **Armature → Bone Settings → Enable a Setting**
- *Disable Setting*: **Alt-W** or **Armature → Bone Settings → Disable a Setting**

**Display Wire**
Always display the bone as wireframe.
**Deform**
(also **Shift-W** **→ (Deform, ...)**).
**Multiply Vertex Group by Envelope**
(also **Shift-W** **→ (Multiply Vertex Group by Envelope, ...)**).

These settings control how the bone influences its geometry, along with the bones' joints radius.
This will be detailed in the [skinning part](../../skinning/index.md).
**Inherit Rotation**
The bone automatically rotates together with its parent in *Pose Mode*. For more details,
see the [relations page](../properties/relations.md#^rst-f1f2d5aecd7dac47).
**Lock**
(also **Shift-W** **→ (Locked, ...)**)
This will prevent all editing of the bone in *Edit Mode*;
see [bone locking](introduction.md#^rst-67329790286cf0e1).

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/bones/editing/properties.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/armatures/bones/editing/properties.html)
