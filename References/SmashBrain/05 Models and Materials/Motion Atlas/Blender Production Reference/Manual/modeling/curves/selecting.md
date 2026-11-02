---
title: "Selecting Curve Elements"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/curves/selecting.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/curves/selecting.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/curves/selecting.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Selecting Curve Elements

Section anchor. ^rst-f3a820dc8d4eb823

This page discusses specific selecting tools for curve objects in Edit Mode.
The Curve Edit more also uses the general select tools used which are described
in the [interface section](../../interface/selecting.md).

Curve selection in *Edit Mode* has fewer options than with meshes.
Mainly this is, because there is only one selectable element type, the control points
(no select mode needed here...). These points are a bit more complex than simple vertices,
however, especially for Bézier curves, as there is the central vertex, and its two handles...

The basic tools are the same as with [meshes](../meshes/selecting/index.md),
so you can select a simple control point with the **LMB**,
add to current selection with **Shift-LMB**, Box Select **B**, and so on.

One word about the Bézier control points: when you select the main central vertex,
the two handles are automatically selected too, so you can move it as a whole,
without creating an angle in the curve. However, when you select a handle,
only this vertex is selected, allowing you to modify this control vector...

Note that, unlike mesh edges, you cannot directly select a segment. Instead,
select all of the control points that make up the segment you want to edit.

## Select Menu

Section anchor. ^rst-6ffcaed7ce881acf

With curves, all "advanced" selection options are grouped
in the *Select* menu of the 3D Viewport header.

Reference anchor: `bpy.ops.curve.select_all`. ^rst-fe558148aff19058

## All

Section anchor. ^rst-f781832c8099298d

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → All**
:Shortcut:  **A**
Select all selectable elements.

## None

Section anchor. ^rst-53c9d7c192144f02

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → None**
:Shortcut:  **Alt-A**
Deselect all elements, but the active element stays the same.

## Invert

Section anchor. ^rst-a077f8b3d3250211

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → Invert**
:Shortcut:  **Ctrl-I**
Selects all the geometry that are not selected, and deselect currently selected components.

## Box Select

Section anchor. ^rst-187498db884ceb01

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → Box Select**
:Shortcut:  **B**
Interactive [box selection](../../interface/selecting.md#^rst-f42d4cf6d347da01).

## Circle Select

Section anchor. ^rst-3e2f00268f900818

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → Circle Select**
:Shortcut:  **C**
Interactive [circle selection](../../interface/selecting.md#^rst-d9e1d5be3d69e6f7).

## Lasso Select

Section anchor. ^rst-d8495547142b553f

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → Lasso Select**
:Shortcut:  **Ctrl-Alt-LMB**
See [tool-select-lasso](../../interface/selecting.md#^rst-068bcebe14fcaa6f).

Reference anchor: `bpy.ops.curve.select_random`. ^rst-52aa2bb1d6e30282

## Select Random

Section anchor. ^rst-a424c3b22df6d8f8

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → Select Random**
Select Random control points.

**Percent**
Selects the defined percentage of control points.
**Random Seed**
[Seed](../../glossary/index.md#^rst-02891a3c4b9eeaf5) used by the pseudo-random number generator.
**Action**
Controls whether the operator *Selects* or *Deselects* control points.

Reference anchor: `bpy.ops.curve.select_nth`. ^rst-3958658710b507fe

## Checker Deselect

Section anchor. ^rst-13a47ddba933bb71

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → Checker Deselect**
This tool applies an alternating selected/deselected checker pattern.
This only works if you already have more than one control point selected.

It works by changing the current selection so that only every Nth
control points will remain selected, starting from the active one.

**Deselected**
The number of deselected elements in each pattern repetition.
**Selected**
The number of selected elements in each pattern repetition.
**Offset**
Offset from the starting point.

Reference anchor: `bpy.ops.curve.select_more`. ^rst-5e16652420b8b18a

Reference anchor: `bpy.ops.curve.select_less`. ^rst-8f9061ba7a66a536

## Select More/Less

Section anchor. ^rst-30557e0c1e4af0fe

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → More/Less**
:Shortcut:  **Ctrl-NumpadPlus**, **Ctrl-NumpadMinus**
Their purpose, based on the currently selected control points, is to reduce or enlarge this selection.

**More**
For each selected control point, select *all* its linked points (i.e. one or two...).
**Less**
For each selected control point, if *all* points linked to this point are selected, keep this one selected.
Otherwise, deselect it.

This implies two points:

1. When *all* control points of a curve are selected, nothing will happen
    (as for *Less*, all linked points are always selected, and of course, *More* cannot add any).
    Conversely, the same goes when no control points are selected.
1. Second, these tools will never "go outside" of a curve
    (they will never "jump" to another curve in the same object).

Reference anchor: `bpy.ops.curve.select_linked`. ^rst-feb104c1d1a357b5

## Select Linked

Section anchor. ^rst-d97a7f979412fb10

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → Select Linked**
:Shortcut:  **Ctrl-L**
Selects all control points connected to the active control point.

This operator makes it easier to select or deselect entire segments of a curve, especially in
dense or complex curves, where manually selecting each point would be time-consuming.

Reference anchor: `bpy.ops.curve.select_linked_pick`. ^rst-2c35684530a77d58

### Select Linked Pick

Section anchor. ^rst-730824ec3eba2db2

**UI reference**
:Mode:      Edit Mode
:Hotkeys:  **L**, **Shift-L**
Selects (**L**) or deselects (**Shift-L**) control points
connected to the control point nearest the mouse cursor.

**Note**
For Bézier curves with a handle selected,
this selection operator will select the whole control point **and** all the linked ones.

Reference anchor: `bpy.ops.curve.select_similar`. ^rst-7555838c2397e13c

## Select Similar

Section anchor. ^rst-e95d29a304cded1d

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → Select Similar**
:Shortcut:  **Shift-G**
Selects control points that have certain similar properties to the active one.
The [bpy.ops.screen.redo_last](../../interface/undo_redo.md#^rst-aef268894086f8e8) panel provides several selection options:

**Type**
**Type**
Selects splines that have the same spline Type i.e. Bézier, NURBS or Poly.
**Radius**
Selects control points that have a similar Radius value.
**Weight**
Selects all points that have a similar Weight value.
**Direction**
Selects control points that have a similar handles direction.

**Compare**
For quantitative properties, this property selects the type of comparison to between the two numerical values.

- :Equal: Select items with the same value as the active item's chosen property.
- :Greater: Select items with a larger value as the active item's chosen property.
- :Less: Select items with a smaller value as the active item's chosen property.
**Threshold**
For quantitative properties, this property controls how
close the property's values have to be in the comparison.

Reference anchor: `bpy.ops.curve.de_select_first`. ^rst-1632912bb7e41371

Reference anchor: `bpy.ops.curve.de_select_last`. ^rst-7da5bfee0dfdc6d6

## (De)select First/Last

Section anchor. ^rst-1766f66fb6ecf58b

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → (De)select First**,
**Select → (De)select Last**

These operators will toggle the selection of the first or last control point(s) of the curve(s)
in the object. This is useful to quickly find the start of a curve
(e.g. when using it as path...).

Reference anchor: `bpy.ops.curve.select_next`. ^rst-0e615dcf936989bc

Reference anchor: `bpy.ops.curve.select_previous`. ^rst-3adce89772e38156

## Select Next/Previous

Section anchor. ^rst-e95655e66b32b90e

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → Select Next**, **Select → Select Previous**
These operators will select the next or previous control point(s),
based on the current selection
(i.e. the control points following or preceding the selected ones along the curve).
In case of a cyclic curve, the first and last points are not considered as neighbors.

## Pick Shortest Path

Section anchor. ^rst-c3c786469221d6ea

**UI reference**
:Mode:      Edit Mode
:Menu:      **Menu Search → Pick Shortest Path**
:Shortcut:  **Ctrl-LMB**
Selects the curve segments between two control points: the active and the one under the cursor.
In the case of a closed curve, the shortest path will be selected.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/curves/selecting.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/curves/selecting.html)
