---
title: "Color Attribute Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/input/vertex_color.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/input/vertex_color.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/input/vertex_color.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ShaderNodeVertexColor`. ^rst-898a573d30180372

# Color Attribute Node

Section anchor. ^rst-a710b826d734573c

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeVertexColor.webp).
> Figure option: :align: right
> Figure option: :alt: Color Attribute node.
The *Color Attribute* node provides access to Color Attributes as well as their alpha value.

## Inputs

Section anchor. ^rst-17811d4e6e40dd4f

This node has no inputs.

## Properties

Section anchor. ^rst-c32992d1d0b667b0

**Color Attribute**
The target Color Attribute.
The listed Color Attributes are those of the mesh of the active object.
If the active object has no mesh, a warning will be displayed.
If the property is marked in red, it means the Color Attribute is not available in
the mesh of the active object, but it may be available in other meshes of
objects that share this material!

## Outputs

Section anchor. ^rst-9327edf4fa2dc434

**Color**
Standard color output.
**Alpha**
Alpha value.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/input/vertex_color.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/input/vertex_color.html)
