---
title: "Selecting Bones"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/armatures/bones/selecting.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/bones/selecting.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/bones/selecting.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Selecting Bones

Section anchor. ^rst-3a24e22f39640be8

You can select and edit bones of armatures in *Edit Mode* and in *Pose Mode*.
Here, we will see how to select bones in *Edit Mode*.
Selecting bones in *Pose Mode* is similar to selecting in *Edit Mode*
with a few specific differences that will be detailed in
the [posing part](../posing/selecting.md).

Similar to [vertex/edge selection](../../../modeling/meshes/selecting/introduction.md) in meshes,
there are two ways to select whole bones in *Edit Mode*:

1. Directly, by selecting the bone's body.
1. Selecting both of its joints (root and tip).

This is an important point to understand,
because selecting bones' joints only might lead to non-obvious behavior,
with respect to which bone you actually select.

Note that unlike the mesh display type, the armature display type has no effect on selection behavior.
In other words, you can select a bone's joint or body the same way regardless of
the bone visualization chosen.

Reference anchor: `bpy.ops.armature.select_all`. ^rst-1d87e05730478583

## Selecting Bone Joints

Section anchor. ^rst-668eef9e10852864

To select bones' joints you have the [standard selection](../../../scene_layout/object/selecting.md) methods.

### Inverse Selection

Section anchor. ^rst-74acfbd7fdc974d8

As stated above, you have to remember that these selection tools are for bones' joints only,
not the bones' bodies.

For example, the *Inverse* selection option **Ctrl-I**
inverts the selection of bones' joints, not of bones (see *Inverse selection*).

Remember that a bone is selected only if both its joints are selected. So,
when the selection status of bones' joints is inverted, a new set of bones is selected.

**Table: Inverse selection. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_bones_selecting_two-bones.png).
> Figure option: :width: 320px
Two bones selected.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_bones_selecting_three-ends.png).
> Figure option: :width: 320px
The result of the inverse selection **Ctrl-I**:
The bones joints selection has been inverted, and not the bones selection.

### Selecting Connected Bone Joints

Section anchor. ^rst-42aa68406c4ab768

Another example is: when you select the root of a bone connected to its parent,
you also implicitly select the tip of its parent (and vice versa).

**Note**
Remember that when selecting bones' joints,
the tip of the parent bone is the "same thing" as the root of its children bones.

## Selecting Bones

Section anchor. ^rst-d75aafa8cf34dd91

By clicking on a bone's body, you will select it
(and hence you will implicitly select its root and tip).

Using **Shift**-click, you can add to/remove from the selection.

You also have some *advanced selection* options, based on their relations.

**Pick Shortest Path **Ctrl**-click**
Selects the path from the active bone to the bone under the mouse.

### Deselecting Connected Bones

Section anchor. ^rst-6c10351d4dae730d

There is a subtlety regarding connected bones.

When you have several connected bones selected, if you deselect one bone,
its tip will be deselected, but not its root, if it is also the tip of another selected bone.

To understand this, look at Fig. [fig-rig-bone-select-deselect](selecting.md#^rst-3a8e51f64c436bc3).

Reference anchor: `fig-rig-bone-select-deselect`. ^rst-3a8e51f64c436bc3

**Table: Bone deselection in a selected chain. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_bones_selecting_whole-chain.png).
> Figure option: :width: 320px
A selected chain.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_bones_selecting_two-bones.png).
> Figure option: :width: 320px
Two selected bones.

After **Shift**-clicking "Bone.003":

- "Bone.003" 's tip (which is same as "Bone.004" 's root) is deselected.
- "Bone" is "Bone.003" 's parent. Therefore, "Bone.003" 's root is the same as the tip of "Bone".
Since "Bone" is still selected, its tip is selected. Thus the root of "Bone.003" remains selected.

Reference anchor: `bpy.ops.armature.select_mirror`. ^rst-6d0dc7c6a7ce2105

## Select Mirror

Section anchor. ^rst-8d3233cb6f0ae51b

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → Select Mirror**
:Shortcut:  **Shift-Ctrl-M**
Flip the selection from one side to another.

Reference anchor: `bpy.ops.armature.select_more`. ^rst-1d6c0aee35d6e2e9

Reference anchor: `bpy.ops.armature.select_less`. ^rst-d61c088e72633702

## More/Less

Section anchor. ^rst-9e21dc88da740b1f

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → More/Less**
**More **Ctrl-NumpadPlus****
Expand the current selection to the connected bones.
**Less **Ctrl-NumpadMinus****
Contrast the selection, deselect bones at the boundaries of each selection region.

Reference anchor: `bpy.ops.armature.select_linked`. ^rst-00a28d562984f331

## Select Linked

Section anchor. ^rst-88ed4118b2f152d8

**UI reference**
:Mode:      Edit Mode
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

Reference anchor: `bpy.ops.armature.select_similar`. ^rst-5c916630af90a474

## Select Similar

Section anchor. ^rst-b93c0638b946766e

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → Select Similar**
:Shortcut:  **Shift-G**
**Children**
Extends the selection to all hierarchical descendant bones.
**Immediate Children**
Extends the selection to all direct child bones.
**Siblings**
Selects bones that have the same parent as the active bone.
**Length**
Selects bones with a similar [bone length](properties/transform.md#^rst-f087d44671a09172) under the specified *Threshold*.
**Direction (Y axis)**
Select bones aligned on the Y axis (along the bone's length).
**Prefix**
Select bones with matching name prefix (separated by `.`).
**Suffix**
Select bones with matching name suffix (separated by `.`).
**Bone Collection**
Select bones that share one or more bone collections with the active bone.
**Color**
Select bones that have the same color as the active bone.
**Shape**
Select bones using the same shape object (in Pose Mode).

## Select Pattern

Section anchor. ^rst-96d16ce7a115c612

**UI reference**
:Mode:      Pose & Armature Edit Modes
:Menu:      **Select → Select Pattern...**
Select bones by names, see [Object Select Pattern](../../../scene_layout/object/selecting.md#^rst-9574660067716ec4) for details.

Reference anchor: `bpy.ops.armature.select_hierarchy`. ^rst-62de2430e2de03d0

## Parent/Child

Section anchor. ^rst-9b639d02d78285bf

**Parent **[**, Child **]****
Starting at the currently selected bones select their immediate parents or all of their children.
The active bone is moved with the selection. When selecting children, the first connected
child is chosen as the active. In case there are no connected bones, the first child will be active.

## Extend Parent/Child

Section anchor. ^rst-d7240c290fd20ff7

**Extend Parent **Shift-[**, Extend Child **Shift-]****
Similar to *Parent*/*Child* but it keeps the current selection. The active bone is still moved.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/bones/selecting.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/armatures/bones/selecting.html)
