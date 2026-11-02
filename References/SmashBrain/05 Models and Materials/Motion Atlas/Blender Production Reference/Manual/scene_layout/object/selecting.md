---
title: "Selecting Objects"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: scene_layout/object/selecting.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/selecting.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/selecting.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Selecting Objects

Section anchor. ^rst-3c93f9e2dc4a9ad1

Selection determines which elements will be the target of our actions.
Selections work on the current scene visible objects.
Blender has advanced selection methods. Both in *Object Mode* and in *Edit Mode*.

Reference anchor: `object-active`. ^rst-962a2335bc64a6e2

## Selections and the Active Object

Section anchor. ^rst-029ac7e07182ba33

Blender distinguishes between two different states of selection:

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/scene-layout_object_selecting_color.png).
Active object in yellow, selected object in orange, and unselected object in black.

In *Object Mode* the last (de)selected item is called the "Active Object"
and is outlined in yellow (the others are orange).
There is at most one active object at any time.

Many actions in Blender use the active object as a reference (for example linking operations).
If you already have a selection and need to make a different object the active one,
simply reselect it with **Shift-LMB**.

All other selected objects are just selected. You can select any number of objects.
In order to change a property or to perform an operation on all selected objects (bones, and sequencer strips)
hold **Alt**, while confirming.

Reference anchor: `object-select-menu`. ^rst-deebdb3ef97d5d10

## Select Menu

Section anchor. ^rst-2a47fd94eb6b3be2

Reference anchor: `bpy.ops.object.select_all`. ^rst-06b1f861db180a34

### All

Section anchor. ^rst-3391fc5294da5f96

**UI reference**
:Mode:      All Modes
:Menu:      **Select → All**
:Shortcut:  **A**
Select all selectable objects.

### None

Section anchor. ^rst-564713028c043b87

**UI reference**
:Mode:      All Modes
:Menu:      **Select → None**
:Shortcut:  **Alt-A**
Deselect all objects, but the active object stays the same.

### Invert

Section anchor. ^rst-8be56a8a71011dae

**UI reference**
:Mode:      All Modes
:Menu:      **Select → Invert**
:Shortcut:  **Ctrl-I**
Toggle the selection state of all visible objects.

### Box Select

Section anchor. ^rst-5af0abe0fc649991

**UI reference**
:Mode:      All Modes
:Menu:      **Select → Box Select**
:Shortcut:  **B**
Interactive [box selection](../../interface/selecting.md#^rst-f42d4cf6d347da01).

### Circle Select

Section anchor. ^rst-ebd480b0eea7705a

**UI reference**
:Mode:      All Modes
:Menu:      **Select → Circle Select**
:Shortcut:  **C**
Interactive [circle selection](../../interface/selecting.md#^rst-d9e1d5be3d69e6f7).

### Lasso Select

Section anchor. ^rst-83c8e7ae0d206ad8

**UI reference**
:Mode:      All modes
:Menu:      **Select → Lasso Select**
:Shortcut:  **Ctrl-Alt-LMB**
See [tool-select-lasso](../../interface/selecting.md#^rst-068bcebe14fcaa6f).

Reference anchor: `bpy.ops.object.select_camera`. ^rst-8e2faf1924b3edc0

### Select Active Camera

Section anchor. ^rst-659e5254b7a3019f

**UI reference**
:Mode:      Object Mode
:Menu:      **Select → Select Active Camera**
Selects the active camera, this is especially handy in complex scene.

Reference anchor: `bpy.ops.object.select_mirror`. ^rst-28a1a9c4ac0423ad

### Select Mirror

Section anchor. ^rst-b7fec906954d535b

**UI reference**
:Mode:      All Modes
:Menu:      **Select → Select Mirror**
Select the Mirror objects of the selected object,
based on their names, e.g. "sword.L" and "sword.R".

Reference anchor: `bpy.ops.object.select_random`. ^rst-5b35f2ef9d5b2004

### Select Random

Section anchor. ^rst-ed5078415acc14b2

**UI reference**
:Mode:      Object Mode
:Menu:      **Select → Select Random**
Randomly selects unselected objects based on percentage probability.
The percentage can be modified in the *Adjust Last Operation* panel.
It is important to note that the percentage is the likelihood of
an unselected object being selected and not the percentage amount of objects
that will be selected.

Reference anchor: `bpy.ops.object.select_more`. ^rst-0ae578134eff1055

Reference anchor: `bpy.ops.object.select_less`. ^rst-a1acaac44789c0d1

Reference anchor: `bpy.ops.object.select_hierarchy`. ^rst-5d4a89dcf1e08e33

### Select More/Less

Section anchor. ^rst-e5a4c5fa52020780

**UI reference**
:Mode:      Object Mode
:Menu:      **Select → More/Less**
:Shortcut:  **Ctrl-NumpadPlus**, **Ctrl-NumpadMinus**
Their purpose, based on the hierarchical.

**More**
Expand the selection to the immediate parent and children of the selected objects.
**Less**
Contrast the selection, deselect objects at the boundaries of parent/child relationships.
**Parent**
Deselects the currently selected objects and selects their immediate parents.
**Child**
Deselects the currently selected objects and selects their immediate children.
**Extend Parent**
Extends the selection to the immediate parents of the currently selected objects.
**Extend Child**
Extends the selection to the immediate children of the currently selected objects.

Reference anchor: `bpy.ops.object.select_by_type`. ^rst-a3c95185febb8fb5

### Select All by Type

Section anchor. ^rst-8ee7d2645814bb66

**UI reference**
:Mode:      Object Mode
:Menu:      **Select → Select All by Type**
With this tool, it becomes possible to select objects of a certain type in one go.
For a description of all object types see [Object Types](types.md).

Reference anchor: `bpy.ops.object.select_grouped`. ^rst-112c35d17b858989

### Select Grouped

Section anchor. ^rst-af9d46b10c9bd304

**UI reference**
:Mode:      Object Mode
:Menu:      **Select → Select Grouped**
:Shortcut:  **Shift-G**
There are two ways to organize the objects in relation to one another.
The first one is *parenting*, and the second is simple *grouping*.
These relationships to an artist's advantage by selecting members of respective families or groups.
*Select Grouped* uses the active object as a basis to select all others.

**Children**
Selects all hierarchical descendants of the active object.
**Immediate Children**
Selects all direct children of the active object.
**Parent**
Selects the parent of this object if it has one.
**Siblings**
Select objects that have the same parent as the active object.
This can also be used to select all root level objects (objects with no parents).
**Type**
Select objects that are the same type as the active one.
**Collection**
Select all objects that are in the same collection as the active one.
If the active object belongs to more than one collection,
a list will pop up so that you can choose which collection to select.
**Object Hooks**
Every hook that belongs to the active object.
**Pass**
Select objects assigned to the same [Render Pass](../../render/layers/passes.md).
**Color**
Select objects with same [Object Color](properties/display.md#^rst-d0c6d9585248bf93).
**Keying Set**
Select objects included in the active [Keying Set](../../animation/keyframes/keying_sets.md).
**Light Type**
Select matching light types.

Reference anchor: `bpy.ops.object.select_linked`. ^rst-77804b7d2832b91a

### Select Linked

Section anchor. ^rst-7b3c3eaab9c5f232

**UI reference**
:Mode:      Object Mode
:Menu:      **Select → Select Linked**
:Shortcut:  **Shift-L**
Selects all objects which share a common data-block with the active object.
*Select Linked* uses the active object as a basis to select all others.

**Object Data**
Selects every object that is linked to the same Object Data, i.e.
the data-block that specifies the type (mesh, curve, etc.) and the build
(constitutive elements like vertices, control vertices, and where they are in space) of the object.
**Material**
Selects every object that is linked to the same material data-block.
**Instanced Collection**
Select every object that is linked to the instanced collection.
**Texture**
Selects every object that is linked to the same texture data-block.
**Particle System**
Selects all objects that use the same *Particle System*.
**Library**
Selects all objects that are in the same [Library](../../files/linked_libraries/index.md).
**Library (Object Data)**
Selects all objects that are in the same [Library](../../files/linked_libraries/index.md)
and limited to *Object Data*.

Reference anchor: `bpy.ops.object.select_pattern`. ^rst-9574660067716ec4

### Select Pattern

Section anchor. ^rst-3608d979acd23c01

**UI reference**
:Mode:      Object Mode
:Menu:      **Select → Select Pattern...**
Selects all elements whose name matches a given pattern.
Supported wild-cards: `*` matches everything, `?` matches any single character,
[inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/selecting.rst) matches characters in `abc`, and [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/selecting.rst) match any character not in `abc`.
As an example `*house*` matches any name that contains `house`,
while `floor*` matches any name starting with `floor`.

**Case Sensitive**
The matching can be chosen to be case sensitive or not.
**Extend**
When *Extend* checkbox is checked the selection is extended instead of generating a new one.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/selecting.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/scene_layout/object/selecting.html)
