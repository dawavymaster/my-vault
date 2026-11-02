---
title: "Box Tool"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/modes/draw/tools/box.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/draw/tools/box.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/draw/tools/box.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `tool-grease-pencil-draw-box`. ^rst-2bec8a147e31f89c

# Box Tool

Section anchor. ^rst-753a4352b6e31320

**UI reference**
:Mode:      Draw Mode
:Tool:      **Toolbar → Box**
The Box tool creates rectangular shapes.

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

## Usage

Section anchor. ^rst-1c480889bbca7bf8

### Selecting a Brush and Material

Section anchor. ^rst-60d5ea379008c95a

In the Tool Settings select the brush, material and color type to use with the tool.
The Box tool uses *Draw Brush* types.
See [grease-pencil-draw-common-options](../brushes/draw.md#^rst-1305a35d4fff29ef) for more information.

### Creating Boxes

Section anchor. ^rst-aab04ef473903822

1. Click (**LMB** or the **Pen** tip) and drag the start point.
1. Release on the desired end point.
1. After releasing you can move the start and end point by clicking and dragging on the yellow manipulators.
1. Then confirm (**Return**/**MMB**) or cancel (**Esc**/**RMB**).

While dragging you can use **Shift** to make a perfect square
or use **Alt** to create the box from a center point.

**NumpadPlus** and **NumpadMinus** or using the mouse **Wheel**
will increase or decrease the amount of points in the final box.

**F** will adjust the line thickness and **Shift-F** will adjust the opacity of the strokes.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_draw_tools_box_example-01.png).
> Figure option: :width: 200px
click and dragging the start point.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_draw_tools_box_example-02.png).
> Figure option: :width: 200px
Moving start and end points with manipulators.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_draw_tools_box_example-03.png).
> Figure option: :width: 200px
The box after confirming.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/draw/tools/box.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/modes/draw/tools/box.html)
