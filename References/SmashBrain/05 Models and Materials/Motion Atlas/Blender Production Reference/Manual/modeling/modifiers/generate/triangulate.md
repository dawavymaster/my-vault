---
title: "Triangulate Modifier"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/modifiers/generate/triangulate.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/generate/triangulate.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/generate/triangulate.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Modeling Modifiers; Triangulate Modifier
Reference anchor: `bpy.types.TriangulateModifier`. ^rst-0eb7ec926db7db94

# Triangulate Modifier

Section anchor. ^rst-6e9748a1883bde14

The *Triangulate* modifier converts all faces in a mesh (quads and n-gons) to triangular faces.
It fulfills the exact same function as the [Triangulate](../../meshes/editing/face/triangulate_faces.md#^rst-8b9bfa80374ab98b) tool in Edit Mode.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_generate_triangulate_before.png).
> Figure option: :width: 320px
Mesh before Triangulate modifier.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_generate_triangulate_after.png).
> Figure option: :width: 320px
Mesh after Triangulate modifier.

## Options

Section anchor. ^rst-37dbefecc55f34b2

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_generate_triangulate_panel.png).
> Figure option: :align: right
> Figure option: :width: 300px
The Triangulate modifier.

**Quad Method**
**Beauty**
Split the quads in nice triangles, slower method.
**Fixed**
Split the quads on their 1st and 3rd vertices.
**Fixed Alternate**
Split the quads on their 2nd and 4th vertices.
**Shortest Diagonal**
Split the quads along their shortest diagonal.
**Longest Diagonal**
Split the quads along their longest diagonal. This is the preferred mode for cloth simulations.

**N-gon Method**
**Beauty**
Arrange the new triangles nicely, slower method.
**Clip**
Splits n-gons using an ear-clipping algorithm
(the same method of tessellation used for viewport display).

**Minimum Vertices**
Minimum number of vertices a face must have to be triangulated.
For example, setting this value to 5, will prevent triangulation of [Quads](../../../glossary/index.md#^rst-37c7933af22f0949)
and only triangulate [N-gons](../../../glossary/index.md#^rst-c760deee63cd5803).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/generate/triangulate.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/modifiers/generate/triangulate.html)
