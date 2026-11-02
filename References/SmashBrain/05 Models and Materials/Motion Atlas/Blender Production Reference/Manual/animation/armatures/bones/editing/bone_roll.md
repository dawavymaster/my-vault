---
title: "Bone Roll"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/armatures/bones/editing/bone_roll.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/bones/editing/bone_roll.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/bones/editing/bone_roll.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `armature-bone-roll`. ^rst-1a891509be0775e3

# Bone Roll

Section anchor. ^rst-13ddde3f5bff0ad7

The bone roll is a part of a bone's [Rest Pose](../../../../glossary/index.md#^rst-7cfd04788bc89c15) defining its default rotation around the bone's length.
You can control the bone roll in *Edit Mode*.

Reference anchor: `bpy.ops.armature.calculate_roll`. ^rst-ac2b8d0d37125996

## Recalculate Roll

Section anchor. ^rst-19e07a8e4316c560

**UI reference**
:Mode:      Edit Mode
:Menu:      **Armature → Bone Roll → Recalculate Roll**
:Shortcut:  **Shift-N**
Automatically align the roll of all selected bones to various points of reference.

**Axis Orientation**
**Local (X, Z, -X, -Z) Tangent**
Align the roll of the selected bones relative to the axis defined by the bones and their parent.
If a bone has no parent, use the first child as a point of reference instead,
even if that child is not connected and another one is.
For bones with no parent and no children, this option does nothing.

**Global (X, Y, Z, -X, -Y, -Z) Axis**
Align the roll of the selected bones such that their Z axis points towards the chosen global axis.
**Active Bone**
Align the roll of the selected bones such that their Z axis points where the active bone's Z axis is currently
pointing.
**View Axis**
Align the roll of the selected bones such that their Z axis points at the viewport's forward/backward axis,
basically the user's eyes.
**Cursor**
Align the roll of the selected bones such that their Z axis points at the 3D cursor.
**Flip Axis**
Change the result by 180°.
**Shortest Rotation**
Change the result by 180° when needed in order to force the absolute roll value below 90°.
For example, for an initial result of 160°, this option will instead flip that to -20°.

Reference anchor: `tool-bone-roll`. ^rst-81606f19d5f2b549

## Set Roll

Section anchor. ^rst-e8da6a161d043ea4

**UI reference**
:Mode:      Edit Mode
:Menu:      **Armature → Bone Roll → Set Roll**
:Shortcut:  **Ctrl-R**
Tweak the roll of all selected bones.

Reference anchor: `bpy.ops.armature.roll_clear`. ^rst-7d061312c182a212

## Clear Roll

Section anchor. ^rst-bc5798388965b00e

**UI reference**
:Mode:      Edit Mode
:Menu:      **Armature → Bone Roll → Clear Roll**
:Shortcut:  **Alt-R**
Set the roll of all selected bones to 0°.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/bones/editing/bone_roll.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/armatures/bones/editing/bone_roll.html)
