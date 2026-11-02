---
title: "Blend from Shape"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/editing/vertex/blend_shape.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/vertex/blend_shape.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/vertex/blend_shape.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.mesh.blend_from_shape`. ^rst-e8d176113c876bc8

# Blend from Shape

Section anchor. ^rst-f03834e500d3923a

**UI reference**
:Mode:      Edit Mode
:Menu:      **Vertex → Blend from Shape**
Moves the selected vertices towards their position as stored in a specific
[Shape Key](../../../../animation/shape_keys/introduction.md).
This can be useful for correcting or refining geometry by borrowing deformations
from such a shape key.

## Options

Section anchor. ^rst-d1f53f98dfb7a676

**Shape**
The shape key to use.

**Blend**
How strongly to apply the shape key (similar to the shape key's own *Value*).
0 means no change, 1 means that the vertices will exactly match the shape key.

**Add**
If disabled, each vertex is interpolated between its current position and its
absolute shape key position.

If enabled, Blender first calculates the difference between the positions in the
chosen shape key and its *Relative To* shape key, then adds that difference
(multiplied by *Blend*) to the vertex.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/editing/vertex/blend_shape.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/editing/vertex/blend_shape.html)
