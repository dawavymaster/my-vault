---
title: "Curve Display"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/curves/curve_display.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/curves/curve_display.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/curves/curve_display.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Curve Display

Section anchor. ^rst-8515682475d775c0

**UI reference**
:Mode:      Edit Mode
:Panel:     **3D Viewport → Header → Curve Edit Mode Overlays**
When in Edit Mode, curves have special [overlays](../../editors/3dview/display/overlays.md)
to control how curves are displayed in the 3D Viewport.

**Handles**
Controls the visibility of Bézier curve handles in edit mode.

- :None: Hides all Bézier curve handles, providing an unobstructed view of the curve.
- :Selected: Displays the handles only for selected control points.
- :All: Displays the handles for all control points in the curve.

Reference anchor: `bpy.types.View3DOverlay.show_curve_normals`. ^rst-e028aeaac468cdf7

**Normals**
Toggles the display of the curve normals.

**Normal Size**
Length of the axis that points the direction of the normal.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/curves/curve_display.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/curves/curve_display.html)
