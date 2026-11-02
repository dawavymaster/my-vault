---
title: "Smooth Vertices"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/editing/vertex/smooth_vertices.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/vertex/smooth_vertices.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/vertex/smooth_vertices.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.mesh.vertices_smooth`. ^rst-f0c276594f7e4800

Reference anchor: `tool-mesh-smooth`. ^rst-03b99a09396edd64

# Smooth Vertices

Section anchor. ^rst-662c745b3e567465

**UI reference**
:Mode:      Edit Mode
:Menu:      **Vertex → Smooth Vertices**,
**Context Menu → Smooth Vertices**

Moves the selected vertices so that the surface around them becomes more smooth and rounded.

The following options are available in the [bpy.ops.screen.redo_last](../../../../interface/undo_redo.md#^rst-aef268894086f8e8) panel:

**Smoothing**
Smoothing factor.
**Repeat**
The number of smoothing iterations.
**Axes**
Limit the effect to certain axes.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_smooth_mesh-before.png).
> Figure option: :width: 200px
Mesh before smoothing.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_smooth_mesh-one-iteration.png).
> Figure option: :width: 200px
Mesh after one smoothing iteration.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_smooth_mesh-ten-iterations.png).
> Figure option: :width: 200px
Mesh after ten smoothing iterations.

**Tip**
If the mesh has insufficient geometry density and would still look blocky after smoothing,
you can [subdivide](../edge/subdivide.md) it first.

Alternatively, use the [Subdivision Surface Modifier](../../../modifiers/generate/subdivision_surface.md) to subdivide
and smooth the mesh in one go. This uses a more complex smoothing algorithm, however,
so the result won't be quite the same.

**See also**
The [Smooth Modifier](../../../modifiers/deform/smooth.md) performs this operation non-destructively.

**Note**
The [Smooth Faces](../mesh/shading.md#^rst-74b892870cd61c22) operator sounds similar to this one
but is unrelated. It's called *Shade Smooth* in other parts of the UI and merely changes the vertex normals
to make the mesh *appear* more smooth. It doesn't smooth out vertex positions like *Smooth Vertices* does.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/vertex/smooth_vertices.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/editing/vertex/smooth_vertices.html)
