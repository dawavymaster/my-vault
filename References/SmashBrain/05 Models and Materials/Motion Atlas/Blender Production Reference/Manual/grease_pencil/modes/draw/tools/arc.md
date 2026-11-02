---
title: "Arc Tool"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/modes/draw/tools/arc.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/draw/tools/arc.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/draw/tools/arc.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `tool-grease-pencil-draw-arc`. ^rst-c529027c176d1ff8

# Arc Tool

Section anchor. ^rst-420d170098c42661

**UI reference**
:Mode:      Draw Mode
:Tool:      **Toolbar → Arc**
The Arc tool creates simple arcs using any of the *Draw* type brushes.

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
When enabled, the stroke use a curve profile to control the thickness along the arc.

**Table: Different thickness profile samples. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_draw_tools_arc_thickness-profile-01.png).
> Figure option: :width: 200px
**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_draw_tools_arc_thickness-profile-02.png).
> Figure option: :width: 200px
**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_draw_tools_arc_thickness-profile-03.png).
> Figure option: :width: 200px
### Brush Asset

Section anchor. ^rst-4e693c470d220a78

Picks the brush asset used by the tool.

See [Brush Asset](../tool_settings/brushes.md) for more information.

See [Draw Brushes](../brushes/draw.md) for a detailed list of all draw brushes and their options.

### Brush Settings

Section anchor. ^rst-d05afea25fcfa8aa

Parameters to control to look of the stroke.

See [Draw Brushes](../brushes/draw.md) for details.

### Color

Section anchor. ^rst-d2d55308a2221022

Settings to determine the color of strokes.

See [Color](../tool_settings/color.md)

## Usage

Section anchor. ^rst-ea839a8346277879

### Selecting a Brush and Material

Section anchor. ^rst-a4d2e25f9013ab16

In the Tool Settings select the brush, material and color type to use with the tool.
The Arc tool uses *Draw Brush* types.
See [grease-pencil-draw-common-options](../brushes/draw.md#^rst-1305a35d4fff29ef) for more information.

### Creating Arcs

Section anchor. ^rst-191f1890a1336dce

1. Click (**LMB** or the **Pen** tip) and drag the start point.
1. Release on the desired end point.
1. After releasing you can tweak the arc using a single cyan manipulator (hand icon).
1. Then confirm (**Return**/**MMB**) or cancel (**Esc**/**RMB**).

While dragging you can use **Shift** to make a perfect arc,
use **Alt** to create the arc from a center point or **M** to flip.

**NumpadPlus** and **NumpadMinus** or using the mouse **Wheel**
will increase or decrease the amount of points in the final arc.

**F** will adjust the line thickness and **Shift-F** will adjust the opacity of the strokes.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_draw_tools_arc_example-01.png).
> Figure option: :width: 200px
click and dragging the start point.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_draw_tools_arc_example-02.png).
> Figure option: :width: 200px
Tweaking arc with the manipulator.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_draw_tools_arc_example-03.png).
> Figure option: :width: 200px
The arc after confirming.

### Extruding

Section anchor. ^rst-b4130608deba7396

Before confirming you can use **E** to extrude the end point of the arc
to generate multiple connected arcs.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_draw_tools_arc_extrude-01.png).
> Figure option: :width: 200px
End point extruding.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_draw_tools_arc_extrude-02.png).
> Figure option: :width: 200px
Tweaking the last arc with the manipulator.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_draw_tools_arc_extrude-03.png).
> Figure option: :width: 200px
The connected arcs after confirming.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/draw/tools/arc.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/modes/draw/tools/arc.html)
