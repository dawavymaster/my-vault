---
title: "Brush Settings"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/modes/sculpting/tool_settings/brush.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/sculpting/tool_settings/brush.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/sculpting/tool_settings/brush.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

# Brush Settings

Section anchor. ^rst-bc5d3084c5da20c8

**UI reference**
:Mode:      Sculpt Mode
:Panel:     **Sidebar → Tool → Brush Settings**
**Size**
This option controls the diameter of the brush, measured in pixels.
**F** allows you to change the brush size interactively by
dragging the mouse and then **LMB** (the texture of the brush should be visible inside the circle).
Typing a number then enter while using **F** allows you to enter the size numerically.

**[icon omitted: stylus_pressure] (Size Pressure)**
Adjusts the brush size based on the stylus pressure when using a [Graphics Tablet](../../../../getting_started/configuration/hardware.md#^rst-a2c3c080c225cce7).

**Strength**
Controls how much each application of the brush affects the model.
For example, higher values cause the *Randomize* brush to add noise to the strokes more quickly,
and cause the *Smooth* brush to soften the strokes more quickly.

You can change the brush strength interactively by pressing **Shift-F**
in the 3D Viewport and then moving the brush and then **LMB**.
You can enter the size numerically also while in **Shift-F** sizing.

**[icon omitted: stylus_pressure] (Strength Pressure)**
Adjusts the strength based on the stylus pressure when using a [Graphics Tablet](../../../../getting_started/configuration/hardware.md#^rst-a2c3c080c225cce7).

**Use Falloff**
When enabled, use Strength falloff for the brush.
Brush Strength decays with the distance from the center of the brush.

**Sculpt Strokes**
Filters the effect of the brush over the strokes.
Applies to *Smooth* and *Randomize* brushes only.

**Note**
If there is no filter selected *Affect Position* is the default behavior.

**Affect Position**
Toggles the brush effect on the position of the stroke points.

**Affect Strength**
Toggles the brush effect on the strength (alpha) of the stroke points.

**Affect Thickness**
Toggles the brush effect on the thickness of the stroke points.

**Affect UV**
Toggles the brush effect on the UV rotation of the stroke points.

**Direction**
The influence direction of the brush. This can be Add or Subtract.

## Cursor

Section anchor. ^rst-425296395ee123b7

The cursor can be disabled by toggling the checkbox in the *Cursor* header.

**Color**
Set the color of the brush ring. Depending on the current mode there will
be options to set a single Color or a Color for Adding/Subtracting.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/sculpting/tool_settings/brush.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/modes/sculpting/tool_settings/brush.html)
