---
title: "Introduction"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: sculpt_paint/curves_sculpting/introduction.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/curves_sculpting/introduction.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/curves_sculpting/introduction.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Introduction

Section anchor. ^rst-f9f3ac60d58e51b9

*Curves Sculpt Mode* allows working with curves using various brushes.
It is commonly used for hair grooming, but can be used with all kinds of curves.

The curves' surface object plays an important role in many curves sculpting brushes.
Most brushes such as [Add Curves](brushes/add_curves.md)
require the surface to be set already.

**Note**
Curves Sculpt tools only use the original mesh of the surface object and don't take its modifiers into account.

## Curves Menu

Section anchor. ^rst-d89da59e27c9ccb1

Reference anchor: `bpy.ops.curves.snap_curves_to_surface`. ^rst-8b59fdaebcd3524c

**Snap to Deformed Surface**
Re-attach curves to a deformed surface using the existing attachment information.
This only works when the topology of the surface mesh has not changed.

**Snap to Nearest Surface**
Find the closest point on the surface for the root point of every curve and move the root there.
This needs to be run after the surface mesh topology changed

Reference anchor: `bpy.ops.curves.convert_to_particle_system`. ^rst-ab96d7791d3e1d89

**Convert to Particle System**
Add a new hair particle system, or update an system on the surface object.
The operator is used for backwards compatibility with the old
[hair type particle system](../../physics/particles/hair/introduction.md).

## Selection Modes

Section anchor. ^rst-95789a26bf86a4d2

**UI reference**
:Mode:      Sculpt Mode
:Menu:      **3D Viewport Header → Select Mode**
:Shortcut:  **1**, **2**
Selection modes limits selection operators to certain curve domains.
This feature is makes it easy to select whole segments at once, or to give more granular control over editing.

**:Control Points:**
Allows selection of individual control points.
**:Curve:**
Limits selection to whole curve segments.

## Select Menu

Section anchor. ^rst-5e49d1ab7356272b

**All**
Select all control points or curves.

**None**
Deselect all control points or curves.

**Invert**
Invert the selection.

Reference anchor: `bpy.ops.sculpt_curves.select_random`. ^rst-4d1df21eca495a59

**Random**
Randomizes inside the existing selection or create new random selection if nothing is selected already.

Reference anchor: `bpy.ops.curves.select_ends`. ^rst-e7d55435939ac435

**Endpoints**
Select endpoints of curves.
Only supported in the Control Point selection mode.

**Amount Start, End**
Number of points to select from the front or back of the curve.

Reference anchor: `bpy.ops.sculpt_curves.select_grow`. ^rst-a5116444c72231ed

**Grow**
Select points or curves which are close to already selected elements.

## Controls

Section anchor. ^rst-1f204a746cff89c7

Sculpt mode provides several properties that give advanced control of the tool's behavior.
These options can be found in the right-hand side of the 3D Viewport's Header.

Reference anchor: `bpy.types.Curves.use_mirror_z`. ^rst-4054f0d7e2405097

**Mirror**
Allows tools to affect curves symmetrically according to the chosen axis.

Reference anchor: `bpy.types.Curves.use_sculpt_collision`. ^rst-74f6d304c07d0edd

**Use Sculpt Collision**
Prevents the curve segments from passing through the [Surface Object](../../modeling/curves_new/properties.md#^rst-1ab116d99a8b91d5).

## Display

Section anchor. ^rst-f8bea6ea939b3b02

### Overlays

Section anchor. ^rst-3699fe83d424bf23

Reference anchor: `bpy.types.View3DOverlay.show_sculpt_curves_cage`. ^rst-06bbf272cd69ff30

Reference anchor: `bpy.types.View3DOverlay.sculpt_curves_cage_opacity`. ^rst-12edec00e815b698

**Cage Opacity**
Shows the original curves that are currently being edited
which is useful with when procedural deformations or child curves are used.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/curves_sculpting/introduction.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/sculpt_paint/curves_sculpting/introduction.html)
