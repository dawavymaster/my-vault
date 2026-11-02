---
title: "Keying Sets"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/keyframes/keying_sets.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/keyframes/keying_sets.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/keyframes/keying_sets.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Keying Sets

Section anchor. ^rst-bcea3500dc9d548f

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_timeline_keying-sets.png).
> Figure option: :align: right
The Active Keying Sets data ID in the Timeline.

Keying Sets are a collection of animated properties that are used to animate
and keyframe multiple properties at the same time.
For example, pressing **K** in the 3D Viewport will bring up the available Keying Sets.
Blender will then add keyframes for whichever Keying Set is chosen.
There are some built-in Keying Sets and also custom Keying Sets called "Absolute Keying Sets".

Reference anchor: `bpy.types.KeyingSets`. ^rst-b4da3188cb83d44c

## Keying Set Panel

Section anchor. ^rst-74740526e009a9ed

**UI reference**
:Editor:    Properties
:Panel:     **Scene → Keying Set**
This panel is used to add, select, manage "Absolute Keying Sets".

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_keyframes_keying-sets_scene-keying-set-panel.png).
The Keying Set panel.

Reference anchor: `bpy.types.KeyingSets.active_index`. ^rst-94545a4f1e38a3ba

**Active Keying Set**
A [List View](../../interface/controls/templates/list_view.md#^rst-30b0b2b861105e66) of Keying Sets in the active scene.
Selecting a keying set makes it active

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/keyframes/keying_sets.rst#L40).

**[icon omitted: add] Add Empty Keying Set**
Adds an empty Keying Set.

Reference anchor: `bpy.ops.anim.keying_set_remove`. ^rst-0d4c9f22efd0290e

**[icon omitted: remove] Remove Active Keying Set**
Removes the active keying set.

Reference anchor: `bpy.types.KeyingSet.bl_description`. ^rst-64286f4e1d72fa4c

**Description**
A short description of the Keying Set.

Reference anchor: `bpy.ops.anim.keying_set_export`. ^rst-1b30542929e85c54

**Export to File**
Export Keying Set to a Python script `File.py`.
To re-add the Keying Set from the `File.py`, open then run the `File.py` from the Text Editor.

Reference anchor: `bpy.types.KeyingSetPath`. ^rst-a26ef6a5914f783d

### Active Keying Set Panel

Section anchor. ^rst-6f92019171972209

**UI reference**
:Editor:    Properties
:Panel:     **Scene → Active Keying Set**
This panel is used to add properties to the active Keying Set.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_keyframes_keying-sets_scene-active-keying-set-panel.png).
The Active Keying Set panel.

Reference anchor: `bpy.types.KeyingSetPaths.active_index`. ^rst-cf74548720bfa04a

**Paths**
A collection of paths in a [List View](../../interface/controls/templates/list_view.md#^rst-30b0b2b861105e66) each with a *Data Path* to a property
to add to the active Keying Set.

Reference anchor: `bpy.ops.anim.keying_set_path_add`. ^rst-1375e2bf3cdf54b8

**[icon omitted: add] Add Empty Keying Set Path**
Adds an empty path.

Reference anchor: `bpy.ops.anim.keying_set_path_remove`. ^rst-71fc5092eeecad26

**[icon omitted: remove] Remove Active Keying Set Path**
Removes the selected path.

Reference anchor: `bpy.types.KeyingSetPath.id_type`. ^rst-a8a1c3ca956443e5

Reference anchor: `bpy.types.KeyingSetPath.id`. ^rst-d38a77c16653ec90

**Target ID-Block**
Set the ID Type and the *Object IDs* data path for the property.

Reference anchor: `bpy.types.KeyingSetPath.data_path`. ^rst-dac8278f17af25c8

**Data Path**
Set the rest of the Data Path for the property.

Reference anchor: `bpy.types.KeyingSetPath.use_entire_array`. ^rst-915eaa5b7cb84e7a

**Array All Items**
Use *All Items* from the Data Path or select the array index for a specific property.

Reference anchor: `bpy.types.KeyingSetPath.group_method`. ^rst-e60c0f7083219ac6

**F-Curve Grouping**
This controls what group to add the channels to.

Keying Set Name, None, Named Group

### Keyframing Settings

Section anchor. ^rst-2c9ff23f5626ff18

**General Override**
These options control all properties in the Keying Set.
Note that the same settings in *Preferences* override these settings if enabled.

**Active Set Override**
These options control individual properties in the Keying Set.

Reference anchor: `bpy.types.KeyingSet.use_insertkey_override_needed`. ^rst-e75d5a801524a3ac

Reference anchor: `bpy.types.KeyingSet.use_insertkey_override_visual`. ^rst-5ed2c6fe529beaac

Reference anchor: `bpy.types.KeyingSetPath.use_insertkey_override_needed`. ^rst-64237a1e38214449

Reference anchor: `bpy.types.KeyingSetPath.use_insertkey_override_visual`. ^rst-1acb8292a22262e3

**Common Settings**
**Needed**
Only insert keyframes where they are needed in the relevant F-Curves.
**Visual**
Insert keyframes based on the visual transformation.

Reference anchor: `bpy.ops.anim.keyingset_button_add`. ^rst-dc8aa405f38da27c

## Adding Properties to a Keying Set

Section anchor. ^rst-baf21eee41e390bd

**UI reference**
:Menu:      **Context menu → Add All/Single to Keying Set**
:Shortcut:  **K**
Some ways to add properties to Keying Sets.

**RMB** the property in the *User Interface*, then select *Add Single to Keying Set* or *Add All to Keying Set*.
This will add the properties to the active Keying Set, or to a new Keying Set if none exist.

Hover the mouse over the properties, then press **K**, to add *Add All to Keying Set*.

Reference anchor: `bpy.ops.anim.keying_set_active_set`. ^rst-f45422370a8167ad

## Set Active Keying Set

Section anchor. ^rst-cda0531230be4a93

**UI reference**
:Shortcut:  **Shift-K**
There are several ways to designate the active keying set:

- Press **Shift-K** in the 3D Viewport.
- Select a keying set in the [Keying Set](keying_sets.md#^rst-b4da3188cb83d44c) panel.
- Select a keying set in the [Keyframing popover](../animation_editors.md#^rst-3458d9f1f5a23bdc) in the Timeline header,

Reference anchor: `whole-character-keying-set`. ^rst-e6b33a9df9ea4892

## Whole Character Keying Set

Section anchor. ^rst-09e87f48ec2938f4

The built-in *Whole Character* Keying Set is made to keyframe all properties
that are likely to get animated in a character rig.

This keying set ignores bones whose name starts with one of the following prefixes,
as it assumes these are technical bones that are not meant to be animated directly.
The built-in Rigify addon generates such bones, for example.

- COR (Corrective)
- DEF (Deformation)
- GEO (Geometry)
- MCH (Mechanism)
- ORG (Original from meta rig)
- VIS (Visualization)

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/keyframes/keying_sets.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/keyframes/keying_sets.html)
