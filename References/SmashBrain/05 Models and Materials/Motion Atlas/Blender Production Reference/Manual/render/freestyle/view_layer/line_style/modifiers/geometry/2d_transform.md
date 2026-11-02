---
title: "2D Transform"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/freestyle/view_layer/line_style/modifiers/geometry/2d_transform.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/freestyle/view_layer/line_style/modifiers/geometry/2d_transform.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/freestyle/view_layer/line_style/modifiers/geometry/2d_transform.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../../../README.md) and [full license](../../../../../../../LICENSE.txt).

Reference anchor: `bpy.types.LineStyleGeometryModifier_2DTransform`. ^rst-18c0a65883e84f1c

# 2D Transform

Section anchor. ^rst-b07598e3002a6201

The *2D Transform* modifier applies two-dimensional scaling and/or rotation to
the stroke backbone geometry. Scale is applied before rotation.

**Pivot**
The center (pivot point) of these 2D transformations can be:

- :Stroke Center: The median point of the stroke.
- :Stroke Start: The beginning point of the stroke.
- :Stroke End: The end point of the stroke.
**:Stroke Point Parameter:**
The *Stroke Point Parameter* factor controls where along the stroke the pivot point is
(start point if set to 0.0; end point if set to 1.0).
**:Absolute 2D Point:**
The *Pivot X* and *Y* values define the position of the pivot point in the final render
(from the bottom left corner).

**Important**
Currently, you have to take into account the *real* render size,
i.e. resolution **and** resolution percentage.

**Scale X, Y**
The scaling factors, in their respective axes.

**Rotation Angle**
The rotation angle.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_freestyle_parameter-editor_line-style_modifiers_geometry_2d-transform_example.png).
> Figure option: :width: 50%
> Figure option: :align: center
2D Transform modifier
([blend-file ](https://archive.blender.org/wiki/2015/index.php/File:Toycar_Three_Contours.zip)).

---

[Reference library index](../../../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/freestyle/view_layer/line_style/modifiers/geometry/2d_transform.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/freestyle/view_layer/line_style/modifiers/geometry/2d_transform.html)
