---
title: "Edge Split Modifier"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/modifiers/generate/edge_split.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/generate/edge_split.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/generate/edge_split.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Modeling Modifiers; Edge Split Modifier
Reference anchor: `bpy.types.EdgeSplitModifier`. ^rst-05be4a302abeba75

# Edge Split Modifier

Section anchor. ^rst-e51bcbc3013ed245

The *Edge Split* modifier splits, duplicates edges within a mesh,
breaking 'links' between faces around those split edges.

The edges to split can be determined from the edge angle (i.e. angle between faces forming that edge),
and/or edges marked as [Sharp](../../meshes/editing/edge/edge_data.md#^rst-c489de310315e868).

Splitting an edge affects vertex normal generation at that edge, making the edge appear sharp.
It can also be used for manual control of the smoothing process,
where the user defines which edges should appear smooth or sharp
(see [Mesh Smoothing](../../meshes/editing/mesh/shading.md#^rst-74b892870cd61c22) for other ways to do this).
If desired, both modes can be active at once.

**Note**
This modifier is kept mostly for historical/compatibility reasons.
Everything it can do in shading, and much more,
can now be achieved using [custom normals](../../meshes/structure.md#^rst-16b24155fe7ed35b).

Unless you really need the topology changes it generates, it is not advised to use it in new projects.

**Note**
Splitting edges can also be [performed manually](../../meshes/editing/mesh/split.md#^rst-5dcb848373da8e30) in Edit Mode.

## Options

Section anchor. ^rst-811271f58222e9f6

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_generate_edge-split_panel.png).
> Figure option: :align: right
> Figure option: :width: 300px
The Edge Split modifier.

**Edge Angle**
When enabled, an edge will be split if the angle between its
two adjacent faces is greater than the *Split Angle*.

**Split Angle**
On 0: all edges are split. On 180: no edges are split.

**Sharp Edges**
When enabled, edges will be split if they were [marked as sharp](../../meshes/editing/edge/edge_data.md#^rst-c489de310315e868).

**Note**
[Non-manifold](../../../glossary/index.md#^rst-7e4ad345ea173bd9) edges will always be split.
## Examples

Section anchor. ^rst-a539036e586b7038

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_generate_edge-split_example-1.png).
Flat shading.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_generate_edge-split_example-2.png).
Smooth shading.

**Row 2**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_generate_edge-split_example-3.png).
Smooth shading with Edge Split.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_generate_edge-split_example-4.png).
Smooth shading with Edge Split and Subdivision Surface.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/generate/edge_split.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/modifiers/generate/edge_split.html)
