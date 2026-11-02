---
title: "Selecting Curve Elements"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/curves_new/selecting.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/curves_new/selecting.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/curves_new/selecting.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Selecting Curve Elements

Section anchor. ^rst-f3a820dc8d4eb823

Hair curves, while similar to regular curves are a bit different and have their own selection tools.
Many of these match their regular curve tools but are implemented differently
All hair curve selection operators are documented below for completeness.

These selection operators work in both Sculpt and Edit modes.

Reference anchor: `bpy.ops.curves.set_selection_domain`. ^rst-9649c9da83f572ad

## Selection Modes

Section anchor. ^rst-1c93273274c04d2b

**UI reference**
:Mode:      Edit Mode
:Menu:      **3D Viewport Header → Select Mode**
:Shortcut:  **1**, **2**
Note, this is only supported for "Hair Curves".

Selection modes limits selection operators to certain curve domains.
This feature makes it easy to select whole segments at once, or to give more granular control over editing.

**:Control Points:**
Allows selection of individual control points.
**:Curve:**
Limits selection to whole curve segments.

Reference anchor: `bpy.ops.curves.select_all`. ^rst-c87966eab16ee22d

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

Reference anchor: `bpy.ops.curves.select_random`. ^rst-d900297bf93df0eb

## Select Random

Section anchor. ^rst-d7801e3785eb64a3

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → Select Random**
Select Random control points.

**Seed**
[Seed](../../glossary/index.md#^rst-02891a3c4b9eeaf5) used by the pseudo-random number generator.
**Probability**
Selects the defined percentage of control points.

Reference anchor: `bpy.ops.curves.select_more`. ^rst-80b7cb75ba54e7d6

Reference anchor: `bpy.ops.curves.select_less`. ^rst-a65af03bc0ecf4ad

## Select More/Less

Section anchor. ^rst-ae75dbabf2ddf162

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

Reference anchor: `bpy.ops.curves.select_linked`. ^rst-7fcf8aa327c6c69e

## Select Linked

Section anchor. ^rst-c46d35105fc80205

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → Select Linked**
:Shortcut:  **Ctrl-L**
Selects all control points connected to the active control point.

This operator makes it easier to select or deselect entire segments of a curve, especially in
dense or complex curves, where manually selecting each point would be time-consuming.

Reference anchor: `bpy.ops.curves.select_linked_pick`. ^rst-753a82831b68cf6a

### Select Linked Pick

Section anchor. ^rst-0d05ba19e71cb9a3

**UI reference**
:Mode:      Edit Mode
:Hotkeys:  **L**, **Shift-L**
Selects (**L**) or deselects (**Shift-L**) control points
connected to the control point nearest the mouse cursor.

**Note**
For Bézier curves with a handle selected,
this selection operator will select the whole control point **and** all the linked ones.

## Select Endpoints

Section anchor. ^rst-39cedc4983c4eb5a

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → Select Endpoints**
Select endpoints of curves.

*Only supported in the Control Point selection mode.*

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/curves_new/selecting.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/curves_new/selecting.html)
