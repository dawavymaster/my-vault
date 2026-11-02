---
title: "Sculpting Brushes"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/modes/sculpting/brushes.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/sculpting/brushes.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/sculpting/brushes.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Sculpting Brushes

Section anchor. ^rst-6f690dc6f233863c

Brushes for Grease Pencil *Sculpt* mode bundled in the *Essentials* library.
See [Brush](tool_settings/brush.md) for more information.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_sculpting_tools_brushes.png).
> Figure option: :align: center
**Smooth Stroke**
Eliminates irregularities in the area of the drawing
within the brush's influence by smoothing the positions of the points.

**Thickness Stroke**
Increase or decrease the points thickness in the area of the drawing
within the brush's influence.

**Strength Stroke**
Increase or decrease the points transparency (alpha) in the area of the drawing
within the brush's influence.

**Randomize Stroke**
Add noise to the strokes in the area of the drawing
within the brush's influence by moving points location in a random way.

**Grab Stroke**
Used to drag a group of points around. Unlike the other brushes,
Grab does not modify different points as the brush is dragged across the model.
Instead, Grab selects a group of points on mouse-down, and pulls them to follow the mouse.
The effect is similar to moving a group of points in Edit Mode with Proportional Editing enabled.

**Pull Stroke**
Moves points in the direction of the brush stroke.

**Twist Stroke**
Twist the points in counter-clockwise (CCW) or Clockwise (CW) rotation.

**Pinch Stroke**
Pulls points towards the center of the brush.
The inverse setting is Inflate, in which points are pushed away from the center of the brush.

**Clone Stroke**
Adds copies of the strokes in the clipboard in the center of the brush.
You have to copy the selected strokes you want into the clipboard with **Ctrl-C** before using the tool.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/sculpting/brushes.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/modes/sculpting/brushes.html)
