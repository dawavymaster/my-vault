---
title: "Measure"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/3dview/toolbar/measure.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/toolbar/measure.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/toolbar/measure.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.ops.view3d.ruler`. ^rst-dc73f33e30da250b

Reference anchor: `tool-measure`. ^rst-aeb3b88ca8246a7a

# Measure

Section anchor. ^rst-10a9f7f9ccd57e3b

**UI reference**
:Mode:      All Modes
:Tool:      **Toolbar → Measure**
The *Measure* tool is an interactive tool where you can drag lines in the scene to measure distances or angles.
Snapping to geometry could be activated for better accuracy or to measure wall thickness.
The *Measure* tool can be accessed from the Toolbar.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_toolbar_measure_ruler-example.png).
Examples of the Measure tool.

## Usage

Section anchor. ^rst-3c2f900fffa60877

Here are some common steps for using the *Measure* tool:

1. Activate the *Measure* tool from the Toolbar.
1. Click and drag in the viewport to define the initial start and end point for the ruler.
    You can add multiple rulers in the viewport.
1. Drag either end of the ruler to move it.

    - Holding **Ctrl** while moving enables snapping to edges and vertices.
    - Holding **Shift** while moving lets you measure the distance between faces.
    This only works well with parallel faces, e.g. walls.

    You can always navigate (pan, zoom, ...)
    or change the view (orthogonal, perspective) in the viewport to have better access to the ruler.

1. Click on the midpoint of a created ruler to convert it to a protractor.
    The midpoint can then be dragged just like the endpoints.
1. A selected ruler can be deleted with **Delete** or **X**.
    To delete all measurements, delete the "RulerData3D" layer in
    the **Sidebar → View → Annotations** panel (see image above).

All measurements are hidden when another tool is selected.
They are shown when the *Measure* tool is selected again.
However, you can do editing operations while the ruler is active.
For example, you can edit the rotation or scale of the selected object in the Sidebar.

Measurements do not appear in the Render output.

Unit settings and scale from the scene are used for displaying dimensions.
Changing the unit system (metric, imperial), or the units of length (cm, m, ...)
or angle (degrees, radians) will update the measurements.

**Tip**
In Edit Mode only, there is also a *Measurement* group in the
[Viewport Overlays](../display/overlays.md) popover.
Using the settings in this group, you can have the viewport automatically
display measurements for selected edges and faces, without the need to
manually create a ruler.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/toolbar/measure.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/3dview/toolbar/measure.html)
