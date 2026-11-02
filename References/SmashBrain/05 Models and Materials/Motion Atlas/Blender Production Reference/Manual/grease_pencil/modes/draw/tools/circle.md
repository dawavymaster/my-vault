---
title: "Circle Tool"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/modes/draw/tools/circle.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/draw/tools/circle.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/draw/tools/circle.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `tool-grease-pencil-draw-circle`. ^rst-ad8a9782c8585020

# Circle Tool

Section anchor. ^rst-c4d33c99a6e32f88

**UI reference**
:Mode:      Draw Mode
:Tool:      **Toolbar → Circle**
The Circle tool creates oval shapes using any of the *Draw* type brushes.

## Tool Settings

Section anchor. ^rst-c629453816c1ead8

You can configure the brush main settings exposed on the Tool Settings for convenience.
For the draw brushes configuration and settings see:
[Draw Brush](../brushes/draw.md).

**Subdivisions**
The number of stroke points between each stroke edge.

**Thickness Profile**
Use a [curve widget](../../../../interface/controls/templates/curve.md) to define the stroke thickness
from the start (left) to end (right) of the stroke.

**Use Curve**
When enabled, the stroke use a curve profile to control the thickness along the line.

### Brush Asset

Section anchor. ^rst-bad36f7c69bab6d5

Picks the brush asset used by the tool.

See [Brush Asset](../tool_settings/brushes.md) for more information.

See [Draw Brushes](../brushes/draw.md) for a detailed list of all draw brushes and their options.

### Brush Settings

Section anchor. ^rst-61fde79d1fe35e10

Parameters to control to look of the stroke.

See [Draw Brushes](../brushes/draw.md) for details.

### Color

Section anchor. ^rst-a9b0272992795bb1

Settings to determine the color of strokes.

See [Color](../tool_settings/color.md)

## Usage

Section anchor. ^rst-93603d7862dbe03a

### Selecting a Brush and Material

Section anchor. ^rst-7330bd344e63b422

In the Tool Settings select the brush, material and color type to use with the tool.
The Circle tool uses *Draw Brush* types.
See [grease-pencil-draw-common-options](../brushes/draw.md#^rst-1305a35d4fff29ef) for more information.

### Creating Circles

Section anchor. ^rst-d7c06e8422e9c395

1. Click (**LMB** or the **Pen** tip) and drag the start point.
1. Release on the desired end point.
1. After releasing you can move the start and end point by clicking and dragging on the yellow manipulators.
1. Then confirm (**Return**/**MMB**) or cancel (**Esc**/**RMB**).

While dragging you can use **Shift** to make a perfect circle
or use **Alt** to create the circle from a center point.

**NumpadPlus** and **NumpadMinus** or using the mouse **Wheel**
will increase or decrease the amount of points in the final circle.

**F** will adjust the line thickness and **Shift-F** will adjust the opacity of the strokes.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_draw_tools_circle_example-01.png).
> Figure option: :width: 200px
Click and dragging the start point.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_draw_tools_circle_example-02.png).
> Figure option: :width: 200px
Moving start and end points with manipulators.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_draw_tools_circle_example-03.png).
> Figure option: :width: 200px
The circle after confirming.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/draw/tools/circle.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/modes/draw/tools/circle.html)
