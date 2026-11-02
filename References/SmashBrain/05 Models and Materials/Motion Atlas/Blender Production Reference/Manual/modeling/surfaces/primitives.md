---
title: "Surface Primitives"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/surfaces/primitives.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/surfaces/primitives.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/surfaces/primitives.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

Reference anchor: `bpy.ops.surface.primitive*add`. ^rst-343be8d8a8adcbe0

# Surface Primitives

Section anchor. ^rst-1c5bb86bf127b5de

**UI reference**
:Mode:      Object Mode and Edit Mode
:Menu:      **Add → Surface**
:Shortcut:  **Shift-A**
**See also**
After adding a primitive, you can change [options](../../scene_layout/object/types.md#^rst-8dbaad80df5c1a4c)
such as its radius.

The *Add Surface* menu offers the following primitives:

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_surfaces_primitives_curve.png).
NURBS curve primitives.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_surfaces_primitives_surface.png).
NURBS surface primitives.

**NURBS Curve**
Adds a simple curve of four control points forming an arc.

**NURBS Circle**
Adds a closed loop of control points forming a circle.

**NURBS Surface**
Adds a simple surface patch consisting of a 4×4 grid with the center points slightly raised.

**NURBS Cylinder**
Adds an open cylinder, consisting of an extruded *NURBS Circle*.

**NURBS Sphere**
Adds a generic sphere constructed from control points arranged in a cube.

**NURBS Torus**
Adds a doughnut-shaped primitive created by rotating a circle around an axis.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/surfaces/primitives.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/surfaces/primitives.html)
