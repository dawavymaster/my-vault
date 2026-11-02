---
title: "Guiding Lines"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/freestyle/view_layer/line_style/modifiers/geometry/guiding_lines.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/freestyle/view_layer/line_style/modifiers/geometry/guiding_lines.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/freestyle/view_layer/line_style/modifiers/geometry/guiding_lines.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../../../README.md) and [full license](../../../../../../../LICENSE.txt).

Reference anchor: `bpy.types.LineStyleGeometryModifier_GuidingLines`. ^rst-ea6e9cca541d233d

# Guiding Lines

Section anchor. ^rst-a2b36daffb2601eb

The *Guiding Lines* modifier replaces a stroke by a straight line connecting both of its ends.

**Offset**
Offset the start and end points along the original stroke, before generating the new straight one.

This modifier will produce reasonable results when strokes are short enough,
because shorter strokes are more likely to be well approximated by straight lines.
Therefore, it is recommended to use this modifier together with one of the splitting options
(by 2D angle or by 2D length) from the *Strokes* panel.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_freestyle_parameter-editor_line-style_modifiers_geometry_guiding-lines_example.png).
> Figure option: :width: 50%
> Figure option: :align: center
Guiding Lines modifier Demo by T.K.
([blend-file ](https://archive.blender.org/wiki/2015/index.php/File:Toycar_Guiding_Line.zip)).

---

[Reference library index](../../../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/freestyle/view_layer/line_style/modifiers/geometry/guiding_lines.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/freestyle/view_layer/line_style/modifiers/geometry/guiding_lines.html)
