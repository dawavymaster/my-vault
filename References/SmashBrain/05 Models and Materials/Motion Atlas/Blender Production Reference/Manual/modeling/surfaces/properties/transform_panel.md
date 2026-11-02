---
title: "Transform Panel"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/surfaces/properties/transform_panel.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/surfaces/properties/transform_panel.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/surfaces/properties/transform_panel.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Transform Panel

Section anchor. ^rst-159d50b3fdd6afd7

**UI reference**
:Editor:    3D Viewport
:Mode:      Edit Mode
:Panel:     **Sidebar → Item → Transform**
This panel contains the properties of the selected control points.
If multiple points are selected, it shows the averages of the values,
and allows changing those values for all the points in one go.

**Control Point**
**X, Y, Z**
The coordinates of the control point.
**W**
The [weight](../structure.md#^rst-6d3c7fa38ba40227) of the control point.
The higher the weight, the more the control point pulls the surface towards itself.
**Space**
Whether the coordinates are in object space (Local) or in world space (Global).

Reference anchor: `surface-goal-weight`. ^rst-691da24f3e7d0422

**Weight**
The "goal weight" when using [Soft Body](../../../physics/soft_body/index.md) physics.
Higher values make the surface "stiffer" at that control point (as in, the control
point will stay close to its original location, preventing deformation).
**Radius**
Not applicable for Surface objects.
**Tilt**
Not applicable for Surface objects.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/surfaces/properties/transform_panel.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/surfaces/properties/transform_panel.html)
