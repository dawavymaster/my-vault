---
title: "Shape"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/surfaces/properties/shape.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/surfaces/properties/shape.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/surfaces/properties/shape.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Shape

Section anchor. ^rst-abf1505ec3ceef9b

**UI reference**
:Editor:    Properties
:Mode:      Object Mode, Edit Mode
:Panel:     **Object Data → Shape**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_surfaces_properties_shape_resolution-panel.png).
> Figure option: :align: center
Shape panel.

Reference anchor: `bpy.types.Curve.resolution_v`. ^rst-a79163d16f5f6c29

**Resolution Preview U/V**
The density of the generated surface mesh in the 3D Viewport. The higher this number, the more vertices
there will be and the smoother the surface will look.
**Render U/V**
The density of the generated surface mesh in the render. If a number is 0, the corresponding number
from *Resolution Preview* will be used instead.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_surfaces_properties_shape_resolution-1x1-wire.png).
Resolution 1×1.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_surfaces_properties_shape_resolution-3x3-wire.png).
Resolution 3×3.

**See also**
The preview resolution can also be configured for each individual surface within a Surface object.
See the [Active Spline](active_spline.md) panel in the Sidebar.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/surfaces/properties/shape.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/surfaces/properties/shape.html)
