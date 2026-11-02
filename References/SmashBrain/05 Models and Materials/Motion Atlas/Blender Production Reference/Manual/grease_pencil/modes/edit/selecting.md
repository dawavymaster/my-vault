---
title: "Selecting Grease Pencil Elements"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/modes/edit/selecting.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/edit/selecting.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/edit/selecting.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Selecting Grease Pencil Elements

Section anchor. ^rst-5e1cfe02defbf461

Reference anchor: `bpy.ops.grease_pencil.set_selection_mode`. ^rst-a72724a08fb05d55

Reference anchor: `bpy.types.ToolSettings.gpencil_selectmode_edit`. ^rst-d5a86841fdad5738

## Select Mode

Section anchor. ^rst-61c673f95dbca3af

**UI reference**
:Mode:      Edit Mode
:Menu:      **3D Viewport Header → Select Mode**
:Shortcut:  **1**, **2**, **3**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_selecting_mode-buttons.png).
> Figure option: :align: right
Edit Mode selection buttons.

In Edit Mode there are three different selection modes.
You can enter the different modes by selecting one of the three buttons in the header.

- :Points: To select individual points.
- :Strokes: To select an entire stroke.
- :Segments: To select all points that are between other strokes.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_selecting_example.png).
Points, stroke and in between stroke selection sample.

Reference anchor: `bpy.ops.grease_pencil.select_all`. ^rst-18f321087a3bb306

## Select All/None/Invert

Section anchor. ^rst-1241b25ea7a521e8

All these options have the same meaning and behavior as in
[Object Mode](../../../scene_layout/object/selecting.md).

Reference anchor: `bpy.ops.grease_pencil.select_random`. ^rst-959f7547a20b1777

## Select Random

Section anchor. ^rst-f6cf250a1f81bae5

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → Select Random**
Randomly selects unselected points or strokes.

**Ratio**
The likelihood of an unselected elements being selected.
Note that, this is not the percentage amount of elements that will be selected.
**Random Seed**
[Seed](../../../glossary/index.md#^rst-02891a3c4b9eeaf5) used by the pseudo-random number generator.
**Action**
Selection or deselection of elements.

Reference anchor: `bpy.ops.grease_pencil.select_alternate`. ^rst-4d3090d4c2d029b9

## Select Alternated

Section anchor. ^rst-9369d87ac06780be

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → Select Alternated**
Selects alternate points in the selected strokes.

Reference anchor: `bpy.ops.grease_pencil.select_more`. ^rst-e772e13a2c210858

Reference anchor: `bpy.ops.grease_pencil.select_less`. ^rst-6094a2700fe5b8cc

## Select More/Less

Section anchor. ^rst-357947b5354060dd

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → More/Less**
:Shortcut:  **Ctrl-NumpadPlus**, **Ctrl-NumpadMinus**
The purpose of these operators is to reduce or enlarge the current selection within a stroke
(i.e. they will never "go outside" of a stroke or "jump" to another stroke in the same object).

**More**
For each selected point, select *all* its linked points (i.e. one or two...).
**Less**
For each selected point, if *all* points linked to this point are selected, keep this one selected.
Otherwise, deselect it.

**Hint**
When *all* points of a stroke are selected, nothing will happen
(as for *Less*, all linked points are always selected, and of course, *More* cannot add any).
Conversely, the same goes when no points are selected.

Reference anchor: `bpy.ops.grease_pencil.select_by_stroke_type`. ^rst-fd18acc1cdbf5313

## By Stroke Type

Section anchor. ^rst-bb0c9b3344a5742a

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → By Stroke Type**
Selects curves based on whether they are strokes or fills.

**Type**
- :Stroke: Select all stroke curves (outlines).
- :Fill: Select all fill curves (enclosed filled shapes).

**Deselect**
If enabled, matching curves are deselected instead of selected.

Reference anchor: `bpy.ops.grease_pencil.select_similar`. ^rst-d5c3a59f6c71953e

## Select Similar

Section anchor. ^rst-f5be6896bc9c80c3

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → Select Similar**
:Shortcut:  **Shift-G**
Select all strokes with similar characteristics.

**Mode**
The characteristics to compare.

- :Layer: Selects all the points/strokes with a similar layer index.
- :Material: Selects all the points/strokes with a similar material index.
- :Vertex Color: Selects all the points/strokes with a similar vertex color.
- :Radius: Selects all the points/strokes with a similar stroke radius.
- :Opacity: Selects all the points/strokes with a similar layer opacity

**Threshold**
How similar the selection must be.

Reference anchor: `bpy.ops.grease_pencil.select_fill`. ^rst-93999028b7271e0f

## Select Fill

Section anchor. ^rst-e67f1be9b9aa893d

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → Select Fill**
:Shortcut:  **Ctrl-L**
Selects all curves that belong to the same fill region as the active curve.

Grease Pencil fills can be composed of multiple boundary curves.
This operator expands the current selection to include all curves
that define the same enclosed fill area.

This is useful when editing or transforming an entire filled shape,
ensuring that all boundary strokes are selected together.

Reference anchor: `bpy.ops.grease_pencil.select_linked`. ^rst-ec61253a63273c9a

## Select Linked

Section anchor. ^rst-e0d9ba17546b5504

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → Select Linked**
:Shortcut:  **L**
Selects the stroke under the cursor along with all connected points belonging to the same stroke.

This is useful for quickly selecting an entire stroke for editing, transforming,
moving between layers, or applying material changes.

**Deselect Linked**
Removes the linked stroke under the cursor from the selection.

Shortcut: **Shift-L**

Reference anchor: `bpy.ops.grease_pencil.select_ends`. ^rst-ad6a3a4b09b926bf

## Select First/Last

Section anchor. ^rst-e652e6fad1e62dbf

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → First/Last**
These operators will toggle the selection of the first or last point(s) of the stroke(s) in the object.
This is useful to quickly find the start of a stroke.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/edit/selecting.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/modes/edit/selecting.html)
