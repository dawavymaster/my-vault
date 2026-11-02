---
title: "By Attribute"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/selecting/by_attribute.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/selecting/by_attribute.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/selecting/by_attribute.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.ops.mesh.select_by_attribute`. ^rst-624a783aa4eb7488

# By Attribute

Section anchor. ^rst-3c3c9297792815b6

**UI reference**
:Mode:      Edit Mode
:Menu:      **Select → By Attribute**
Selects the vertices, edges, or faces for which the currently active
[attribute](../../geometry_nodes/attributes_reference.md) has a value of True.

The active attribute is the one which is currently selected in the
[Attributes list](../properties/object_data.md#^rst-c2d4c5ba65a80ee6) of the [Properties Editor](../../../editors/properties_editor.md).

**Note**
The attribute must have a [domain](../../geometry_nodes/attributes_reference.md#^rst-61216617675fb2cb) of Vertex, Edge, or Face,
and a [type](../../geometry_nodes/attributes_reference.md#^rst-633b14f2afe27db7) of Boolean.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/selecting/by_attribute.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/selecting/by_attribute.html)
