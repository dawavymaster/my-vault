---
title: "Selecting Bones"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/armatures/posing/selecting.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/posing/selecting.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/posing/selecting.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Selecting Bones

Section anchor. ^rst-3a24e22f39640be8

Selection in *Pose Mode* is very similar to the one in [Edit Mode](../bones/selecting.md),
with a few deviations:
You can only select *whole bones* in *Pose Mode*, not roots/tips...

Reference anchor: `bpy.ops.pose.select_all`. ^rst-1a53b8427a939788

## All

Section anchor. ^rst-122cdf5153cd7daa

**UI reference**
:Mode:      Pose Mode
:Menu:      **Select → All**
:Shortcut:  **A**
Select all selectable bones.

## None

Section anchor. ^rst-9d6c3297becdf30d

**UI reference**
:Mode:      Pose Mode
:Menu:      **Select → None**
:Shortcut:  **Alt-A**
Deselect all bones, but the active bone stays the same.

## Invert

Section anchor. ^rst-95e007369e75a39e

**UI reference**
:Mode:      Pose Mode
:Menu:      **Select → Invert**
:Shortcut:  **Ctrl-I**
Toggle the selection state of all visible bones.

## Box Select

Section anchor. ^rst-dc13bc2cbdbc4a03

**UI reference**
:Mode:      Pose Mode
:Menu:      **Select → Box Select**
:Shortcut:  **B**
Interactive [box selection](../../../interface/selecting.md#^rst-f42d4cf6d347da01).

## Circle Select

Section anchor. ^rst-5ba950e0957aa558

**UI reference**
:Mode:      Pose Mode
:Menu:      **Select → Circle Select**
:Shortcut:  **C**
Interactive [circle selection](../../../interface/selecting.md#^rst-d9e1d5be3d69e6f7).

## Lasso Select

Section anchor. ^rst-2b6f8ef931391bc8

**UI reference**
:Mode:      Pose Mode
:Menu:      **Select → Lasso Select**
:Shortcut:  **Ctrl-Alt-LMB**
See [tool-select-lasso](../../../interface/selecting.md#^rst-068bcebe14fcaa6f).

Reference anchor: `bpy.ops.pose.select_mirror`. ^rst-49de6404eb0152bd

## Select Mirror

Section anchor. ^rst-8f47d60f14f27589

**UI reference**
:Mode:      Pose Mode
:Menu:      **Select → Select Mirror**
:Shortcut:  **Shift-Ctrl-M**
Flip the selection from one side to another.

Reference anchor: `bpy.ops.pose.select_hierarchy`. ^rst-1e0f3ff144d0ead0

## Select More/Less

Section anchor. ^rst-b7fe7d36e71b65d5

**UI reference**
:Mode:      Pose Mode
:Menu:      **Select → More/Less**
**Parent **[**, Child **]****
You can deselect the active bone and select its immediate parent or one of its children.
**Extend Parent **Shift-[**, Extend Child **Shift-]****
Similar to *Parent*/*Child* but it keeps the active bone in the selection.

Reference anchor: `bpy.ops.pose.select_grouped`. ^rst-fb16f7f944c49ac1

## Select Grouped

Section anchor. ^rst-d7534e60db0ca134

**UI reference**
:Mode:      Pose Mode
:Menu:      **Select → Select Grouped**
:Shortcut:  **Shift-G**
You can select bones, based on various properties, through the *Select Grouped* pop-up menu **Shift-G**:

**Collection**
Selects all bones that share at least one bone collection with the active bone.
**Color**
Selects all bones that have the same color as the active bone.
**Keying Set**
All bones affected by active [Keying Set](../../keyframes/keying_sets.md)
**Children**
Select all children of currently selected bones.
**Immediate Children**
Select direct children of currently selected bones.
**Parents**
Select the parents of currently selected bones.
**Siblings**
Select all bones that have the same parent as currently selected bones.

Reference anchor: `bpy.ops.pose.select_linked`. ^rst-872461bb94f79234

## Select Linked

Section anchor. ^rst-d77e21345e9f9a3c

**UI reference**
:Mode:      Pose Mode
:Menu:      **Select → Select Linked**
:Shortcut:  **Ctrl-L**
Selects all the bones in the chain which the active (last selected) bone belongs to.

**All Forks**
Selects all bones connected to the active bone even if the branch off from the current bone.

**Table: Linked bones selection. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_bones_selecting_single-bone.png).
> Figure option: :width: 320px
A single selected bone.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_bones_selecting_whole-chain.png).
> Figure option: :width: 320px
Its whole chain selected with Linked.

## Select Pattern

Section anchor. ^rst-cc637a0402e03e56

**UI reference**
:Mode:      Pose Mode
:Menu:      **Select → Select Pattern...**
Selects all bones whose name matches a given pattern.
Supported wild-cards: \* matches everything, ? matches any single character,
[abc] matches characters in "abc", and [!abc] match any character not in "abc".
As an example \*house\* matches any name that contains "house",
while floor\* matches any name starting with "floor".

**Case Sensitive**
The matching can be chosen to be case sensitive or not.
**Extend**
When *Extend* checkbox is checked the selection is extended instead of generating a new one.

Reference anchor: `bpy.ops.pose.select_constraint_target`. ^rst-081670b6b4fb5821

## Constraint Target

Section anchor. ^rst-9bf02679cb66852e

**UI reference**
:Mode:      Pose Mode
:Menu:      **Select → Constraint Target**
Select bones used as targets for the currently selected bones

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/posing/selecting.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/armatures/posing/selecting.html)
