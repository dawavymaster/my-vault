---
title: "Weighted Normal Modifier"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/modifiers/normals/weighted_normal.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/normals/weighted_normal.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/normals/weighted_normal.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Modeling Modifiers; Weighted Normal Modifier
Reference anchor: `bpy.types.WeightedNormalModifier`. ^rst-6a7ced431772442d

# Weighted Normal Modifier

Section anchor. ^rst-a1a59d4b851e635b

This modifier changes the [custom normals](../../meshes/structure.md#^rst-16b24155fe7ed35b)
of a mesh, using various selectable methods.
This can be useful to make some faces appear very flat during shading, among other effects.
See [Normals](../../meshes/editing/mesh/normals.md) for a description of normals and custom normals.

## Options

Section anchor. ^rst-3704ad8064961456

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_modify_weighted-normal_panel.png).
> Figure option: :align: right
> Figure option: :width: 300px
**Weighting Mode**
The normals around a vertex will be combined to create a custom (per face corner) normal
using various weights for each. The *Weighting Mode* defines how to compute the weights.

**Face Area**
Weight according to the area of the face that the normal originates.
A larger area means that the normal from that face will get a higher weight in final result.

**Corner Angle**
Weight according to the angle each face forms at the vertex.
This is the method Blender uses by default when combining face normals to compute a vertex one.

**Face Area and Angle**
Weights are obtained by multiplying the face area and corner angle ones.

**Weight**
Determines how strongly the weights are biased according to the face areas and/or corner angles,
a bit like a contrast setting for a picture.

A value of 50 means all faces are weighted uniformly.
More than 50 means faces with higher area or angles are given even more weight (more "contrast").
Less than 50 means faces with higher area or angles are given lesser weights (less "contrast").

**Threshold**
A weight-rounding threshold which means that, if two angles or areas differ by less than that threshold,
they will get equal weights.

**Keep Sharp**
Preserve [Sharp edges](../../meshes/editing/edge/edge_data.md#^rst-c489de310315e868),
though smoothing will still happen if there are multiple faces between any two Sharp edges.

**Face Influence**
Use face weights (weak, medium, or strong) as assigned by
the [Set Strength](../../meshes/editing/mesh/normals.md) tool or
by the *Set Strength* mode of a [Bevel](../generate/bevel.md) modifier.

For example, if three faces meet at a vertex and have the face weights weak, medium, and strong,
then only the normal associated with the strong face will be used to set the final result.

**Vertex Group**
If a vertex group is specified, the modifier will only affect those vertices.
The "arrow" button to its right will invert the selection (only affect the vertices *not* in the vertex group).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/normals/weighted_normal.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/modifiers/normals/weighted_normal.html)
