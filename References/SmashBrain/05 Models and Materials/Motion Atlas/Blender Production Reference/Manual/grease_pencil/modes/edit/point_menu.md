---
title: "Point Menu"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/modes/edit/point_menu.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/edit/point_menu.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/edit/point_menu.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Point Menu

Section anchor. ^rst-57f6c1c94fbf1e46

Reference anchor: `bpy.ops.grease_pencil.extrude_move`. ^rst-260f530d1feb6e48

## Extrude

Section anchor. ^rst-6072348874218718

**UI reference**
:Mode:      Edit Mode
:Menu:      **Point → Extrude**
:Tool:      **Toolbar → Extrude**
:Shortcut:  **E**
Extrudes points by duplicating the selected points, which then can be moved.
The new points stay connected with the original points of the edit line.

**Note**
Since Grease Pencil strokes can only have one start an end point,
a new stroke will be created when extrude intermediate points in the strokes.

Reference anchor: `bpy.ops.grease_pencil.stroke_smooth`. ^rst-32bcd2e4dee40fae

## Smooth

Section anchor. ^rst-27db665bd137c267

**UI reference**
:Mode:      Edit Mode
:Menu:      **Point → Smooth**
Softens strokes by reducing the differences in the locations of the points along the line,
while trying to maintain similar values that make the line fluid and smoother.

**Iterations**
The number of times to repeat the procedure.
**Factor**
The amount of the smoothness to apply.
**Smooth Endpoints**
Smooths the stroke's endpoints.
**Keep Shape**
Preserves the strokes shape.
**Position**
When enabled, the operator affect the points location.
**Radius**
When enabled, the operator affect the points thickness.
**Opacity**
When enabled, the operator affect the points strength (alpha).

## Vertex Groups

Section anchor. ^rst-6752d55271e617fe

Operators for working with vertex groups.

Reference anchor: `bpy.ops.grease_pencil.set_handle_type`. ^rst-24fd9282d34ef2ba

## Set Handle Type

Section anchor. ^rst-a40981414443e0f6

**UI reference**
:Mode:      Edit Mode
:Menu:      **Point → Set Handle Type**
:Shortcut:  **V**
Sets the handle type for the points on the Bézier curve that are in the selection.

**Type**
The handle type to switch to.

**:Auto:**
This handle has a completely automatic length and direction
which is set by Blender to ensure the smoothest result.
These handles convert to *Align* handles when moved.
**:Vector:**
Both parts of a handle always point to the previous handle or the next handle which allows
you to create curves or sections thereof made of straight lines or with sharp corners.
Vector handles convert to *Free* handles when moved.
**:Align:**
These handles always lie in a straight line,
and give a continuous curve without sharp angles.
**:Free:**
The handles are independent of each other.
**:Toggle Free/Align:**
Replaces Free handles with Align, and all Align with Free handles.

Reference anchor: `bpy.ops.grease_pencil.set_corner_type`. ^rst-08daaaa731f0ca29

## Set Corner Type

Section anchor. ^rst-a3d1f87424017cd6

**UI reference**
:Mode:      Edit Mode
:Menu:      **Point → Set Corner Type**
Sets how corners between strokes or segments are shaped when using stroke
thickness or fills. This affects how the stroke geometry joins at sharp angles.

**Corner Type**
Defines the style of the corner for the selected points.

- :Round: Smoothly rounds the corner, creating a curved transition between segments.
- :Flat: Cuts the corner flat, creating a beveled join.
- :Sharp: Keeps the corner pointed, preserving the original angle between segments.

**Miter Cut Angle**
Specifies the angle threshold (in degrees) for flattening sharp corners.
Any corner sharper than this angle will be cut flat when *Corner Type* is set to *Flat* or *Round*.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/edit/point_menu.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/modes/edit/point_menu.html)
