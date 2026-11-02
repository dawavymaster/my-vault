---
title: "Transform Panel"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/curves/editing/transform_panel.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/curves/editing/transform_panel.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/curves/editing/transform_panel.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `modeling-curves-transform-panel`. ^rst-25310a15d2e8b8f0

# Transform Panel

Section anchor. ^rst-eb636b9320f0ab1a

**UI reference**
:Mode:      Edit Mode
:Panel:     **Sidebar → Transform**
When nothing is selected, the panel is empty.
When more than one vertex is selected, the median values are edited
and "Median" is added in front of the labels.

**Control Point, Vertex**
The first controls (X, Y, Z) show the coordinates of the selected point or handle (vertex).
In case of a NURBS curve, there is a fourth component available (W),
which defines the [weight](../structure.md#^rst-9e8b3a18506a642a)
of the selected control point or the median weight.
**Space**
The Space radio buttons let you choose if those coordinates are relative
to the object origin (local) or the global origin (global).

Global, Local

Reference anchor: `curves-weight`. ^rst-8f499898afebb8af

**Weight**
Controls the "goal weight" of selected control points,
which is used when a curve has [Soft Body](../../../physics/soft_body/index.md) physics,
forcing the curve to "stick" to their original positions, based on the weight.
**Radius**
Controls the width of the extrusion/bevel along the "spinal" curve.
The radius will be interpolated from point to point (you can check it with the normals).
**Tilt**
Controls how the normals (visualized as arrows)
twist around each control point -- so it is only relevant with 3D curves!
The tilt will be interpolated from point to point (you can check it with the normals).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/curves/editing/transform_panel.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/curves/editing/transform_panel.html)
